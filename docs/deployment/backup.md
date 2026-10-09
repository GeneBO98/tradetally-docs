# Backup & Restore

TradeTally offers two backup methods:

- **Backup scripts** (`scripts/backup.sh` and `scripts/restore.sh`) that capture the database, uploaded files, runtime data, and sanitized configuration from the host.
- **In-app backups** under **Admin** > **Backups** (the **Backup Management** page) that export all database tables to a JSON file, on demand or on a schedule.

Use the scripts for full server backups. In-app backups do not include uploaded images.

## Backup Scripts

### What Gets Backed Up

| Component | Description | Location |
|-----------|-------------|----------|
| **Database** | All PostgreSQL tables | PostgreSQL dump |
| **Uploads** | Trade images, diary attachments, avatars | `/app/backend/uploads/` |
| **Runtime Data** | In-app backup files and other persisted app data | `/app/backend/src/data/` |
| **Configuration** | Sanitized environment and compose config | `.env`, `docker-compose.yaml` |

### Create a Backup

```bash
cd /path/to/tradetally
./scripts/backup.sh
```

The script auto-detects Docker (`tradetally-db` / `tradetally-app` containers) or a native install and writes `backups/tradetally_backup_<timestamp>.tar.gz` plus a `.sha256` checksum. Options:

- `--docker` or `--local` to force a mode
- `--output DIR` to choose the output directory (default `./backups`)

### Restore a Backup

```bash
./scripts/restore.sh backups/tradetally_backup_20250124_120000.tar.gz
```

Use `--db-only` to restore only the database, or `--files-only` to restore only uploads and data files.

!!! warning "Data overwrite"
    Restore replaces existing data. Create a fresh backup before restoring.

## In-App Backups

Administrators can manage backups from **Admin** > **Backups** (the **Backup Management** page).

- **Automatic Backups** - Enable scheduled backups (Hourly, Daily at 2 AM, Weekly on Sunday at 2 AM, or Monthly on the 1st at 2 AM)
- **Retention Period** - Backups older than the configured number of days (1 to 365) are deleted automatically, or on demand with the cleanup action
- **Manual Backup** - Create a backup immediately and download it
- **Restore from Backup** - Upload a backup JSON file and restore it

In-app backups are JSON exports of the database tables, saved as `tradetally-backup-<timestamp>.json` in `BACKUP_DIR` (default `/app/backend/src/data/backups`). They do not include uploaded images, so keep a copy of the uploads directory or use the backup scripts as well.

### Restore Options

- **Full snapshot restore** - Clears all existing data first and returns the server to the exact state in the backup.
- **Without snapshot restore** - Adds records from the backup and skips existing records with the same ID. Check **Overwrite matching users data** to update existing users with the backup's values.

Restore uploads are limited to `MAX_FILE_SIZE` (default 50 MB). Large restores can take several minutes.

After a restore, TradeTally advances database ID sequences past the restored rows so new records do not collide with restored ones.

### Scheduler Setting

The schedule runs only while the backup scheduler is enabled. Set `ENABLE_BACKUP_SCHEDULER=false` to turn it off.

## Docker Notes

The official Docker deployment persists data outside the containers, so uploads and backup files survive container rebuilds by default:

- `postgres_data` named volume - PostgreSQL data
- `./backend/uploads` bind mount - uploaded images and attachments
- `./backend/src/data` bind mount - in-app backup files and other runtime data
- `./backend/src/logs` bind mount - application logs

The bind-mount paths are relative to the directory that contains `docker-compose.yaml`. Copy those directories along with a database dump when you move a deployment.

If you are migrating from an older deployment that did not persist uploads, copy them out before switching:

```bash
docker cp tradetally-app:/app/backend/uploads/. ./backend/uploads/
docker compose down
docker compose up -d
```

## Useful Commands

### Manual Database Backup in Docker

```bash
docker exec tradetally-db pg_dump -U trader tradetally > backup.sql
```

### Manual Database Restore in Docker

```bash
docker exec -i tradetally-db psql -U trader tradetally < backup.sql
```

### Start Containers if Needed

```bash
docker compose up -d
```

## Verifying a Backup

```bash
tar -tzf tradetally_backup_20250124_120000.tar.gz
tar -xzf tradetally_backup_20250124_120000.tar.gz -O ./manifest.json
```

## Troubleshooting

### "Database container is not running"

```bash
docker ps | grep tradetally
```

### Permission Denied

```bash
chmod +x scripts/backup.sh scripts/restore.sh
```

### Large Backups

Large backups usually come from:

- many uploaded images
- accumulated runtime data, including old in-app backup JSON files
- large log files

Lower the in-app **Retention Period** to keep fewer JSON backups in the data directory.
