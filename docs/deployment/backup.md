# Backup & Restore

TradeTally offers two backup methods:

- **Backup scripts** (`scripts/backup.sh` and `scripts/restore.sh`) that capture the database, uploaded files, runtime data, and a sanitized copy of your configuration from the host.
- **In-app backups** under **Admin** > **Backups** (the **Backup Management** page) that export the database tables to a JSON file, on demand or on a schedule.

Use the scripts for full server backups. In-app backups do not include uploaded images.

## Keep Your Secrets Separately

Neither method gives you a usable copy of your secrets. The scripts mask them in the configuration they archive, and in-app backups contain no configuration at all. Store these values somewhere safe off the server, such as a password manager:

| Setting | Why you need the original value |
|---------|---------------------------------|
| `BROKER_ENCRYPTION_KEY` | Broker credentials, Plaid tokens, and saved AI API keys in the database are encrypted with it. With a different key, every broker connection must be reconnected and AI keys re-entered. |
| `JWT_SECRET` | A new value signs everyone out. |
| `DB_PASSWORD` | On Docker, the existing database volume keeps the password it was created with. |

Keep a copy of your whole `.env` file with them.

## Backup Scripts

### Getting the Scripts

The scripts live in the `scripts/` directory of the [TradeTally repository](https://github.com/GeneBO98/tradetally). If you deployed with `quick-deploy.sh` or by downloading the compose file, your deployment directory does not contain them. Clone the repository anywhere, or download the two files:

```bash
curl -fsSLO https://raw.githubusercontent.com/GeneBO98/tradetally/main/scripts/backup.sh
curl -fsSLO https://raw.githubusercontent.com/GeneBO98/tradetally/main/scripts/restore.sh
chmod +x backup.sh restore.sh
```

**Run the scripts from the directory that contains your `.env`** (for Docker, the directory with `docker-compose.yaml`; for native installs, the repository root). They read the database settings from `.env` (or `backend/.env`) in the current directory, and they use the `backend/uploads` and `backend/src/data` paths relative to it.


### What Gets Backed Up

| Component | Description | Source |
|-----------|-------------|--------|
| **Database** | All PostgreSQL tables | `pg_dump` |
| **Uploads** | Trade images, diary attachments, avatars | `/app/backend/uploads/` (Docker) or `backend/uploads/` |
| **Runtime data** | In-app backup files and other persisted app data | `/app/backend/src/data/` (Docker) or `backend/src/data/` |
| **Configuration** | `.env` (sanitized), `.env.example`, `docker-compose.yaml` | Current directory |

In the archived `.env`, the value of any setting whose name contains `PASS`, `SECRET`, `KEY`, `TOKEN`, `PRIVATE`, `CREDENTIAL`, `DSN`, or `DATABASE_URL` is replaced with `***MASKED***` (file paths such as `APNS_KEY_PATH` are kept). Treat the archive as sensitive anyway.

### Create a Backup

```bash
./backup.sh
```

The script detects Docker (the `tradetally-db` and `tradetally-app` containers) or a native install and writes `backups/tradetally_backup_<timestamp>.tar.gz` plus a `.sha256` checksum. Options:

- `--docker` or `--local` to force a mode
- `--output DIR` to choose the output directory (default `./backups`)

The app can keep running while you back up.

### Restore a Backup

Restore drops and recreates the database, so **the app must be stopped first**. While the app is connected, the database cannot be dropped and the restore fails.

!!! warning "Data overwrite"
    Restore replaces the existing database and overwrites files with the same names. Create a fresh backup before restoring.

**Docker:**

```bash
cd /path/to/your/deployment      # the directory with docker-compose.yaml and .env
docker compose stop app          # keep the database container running
./restore.sh backups/tradetally_backup_20260124_120000.tar.gz
docker compose start app
```

The script asks you to type `yes` to confirm. With the app container stopped, it restores uploads and data files into `./backend/uploads` and `./backend/src/data`, which are the directories the app container mounts.

**Native:**

Stop the backend (for example `pm2 stop tradetally-backend-native`), run `restore.sh` from the repository root, then start the backend again.

Options:

- `--db-only` restores only the database
- `--files-only` restores only uploads and data files

The script does not restore `.env` or `docker-compose.yaml`. Use your own copy of `.env` with the original secrets (see [Keep Your Secrets Separately](#keep-your-secrets-separately)).

### Verifying a Backup

```bash
tar -tzf tradetally_backup_20260124_120000.tar.gz
tar -xzf tradetally_backup_20260124_120000.tar.gz -O ./manifest.json
```

`restore.sh` also checks the `.sha256` file when it is next to the archive.

## In-App Backups

Administrators manage backups from **Admin** > **Backups** (the **Backup Management** page).

- **Automatic Backups**: scheduled backups (Hourly, Daily at 2 AM, Weekly on Sunday at 2 AM, or Monthly on the 1st at 2 AM)
- **Retention Period (days)**: backups older than this (1 to 365 days) are deleted automatically, or on demand with **Run Cleanup**
- **Create Backup Now**: makes a backup immediately so you can download it
- **Restore from Backup**: upload a backup `.json` file and restore it

In-app backups are JSON exports of the database tables, saved as `tradetally-backup-<timestamp>.json` in the backup directory. They do not include uploaded images, so also back up the uploads directory or use the backup scripts.

The schedule runs only while the backup scheduler is enabled. Setting `ENABLE_BACKUP_SCHEDULER=false` (or `DISABLE_BACKGROUND_JOBS=true`) turns it off.

### Backup Directory

`BACKUP_DIR` sets where in-app backups are written.

- **Docker:** leave it blank. Backups go to `/app/backend/src/data/backups`, which is the `./backend/src/data` bind mount on the host.
- **Native:** leave it unset to use `backend/src/data/backups` in the repository, or set it to an absolute path the backend user can write to.

### Restore Options

When you restore, choose how existing data is handled:

- **Full snapshot restore**: clears all existing data first and returns the server to the exact state in the backup.
- Without snapshot restore: adds records from the backup and skips existing records with the same ID. Check **Overwrite matching users data** to update existing users with the backup's values.

After a restore, TradeTally advances database ID sequences past the restored rows so new records do not collide with restored ones. Large restores can take several minutes.

### Restore Upload Size

A restore upload must pass three limits:

| Limit | Default | How to raise it |
|-------|---------|-----------------|
| Backend upload limit | 50 MB | Set `BACKUP_MAX_FILE_SIZE` in bytes (falls back to `MAX_FILE_SIZE`). |
| Nginx inside the Docker image | 150 MB | Fixed. For larger files, restore with the backup scripts. |
| Your external reverse proxy | Nginx default 1 MB | Raise `client_max_body_size` (or your proxy's equivalent). |

## Manual Database Backup and Restore (Docker)

These commands use the default database user `trader` and database `tradetally`. Substitute your `DB_USER` and `DB_NAME` if you changed them.

### Backup

```bash
docker exec tradetally-db pg_dump -U trader tradetally > backup.sql
```

### Restore

Stop the app, recreate the empty database, load the dump, then start the app:

```bash
docker compose stop app
docker exec tradetally-db dropdb -U trader tradetally
docker exec tradetally-db createdb -U trader tradetally
docker exec -i tradetally-db psql -U trader tradetally < backup.sql
docker compose start app
```

Loading a dump into a database that already has tables produces errors and leaves mixed data, so always drop and recreate it first.

## Docker Data Locations

The official Docker deployment keeps data outside the containers, so it survives container rebuilds:

- `postgres_data` named volume: PostgreSQL data
- `./backend/uploads` bind mount: uploaded images and attachments
- `./backend/src/data` bind mount: in-app backup files and other runtime data
- `./backend/src/logs` bind mount: application logs

The bind-mount paths are relative to the directory that contains `docker-compose.yaml`. Copy those directories along with a database dump when you move a deployment. See [Docker Deployment](docker.md#data-persistence).

If you are migrating from an older deployment that did not persist uploads, copy them out of the container before switching:

```bash
docker cp tradetally-app:/app/backend/uploads/. ./backend/uploads/
docker compose down
docker compose up -d
```

## Troubleshooting

### "Database container is not running"

The scripts look for a running `tradetally-db` container. Check with:

```bash
docker ps | grep tradetally
```

### Restore Stops at "Dropping existing database"

The app is still connected to the database. Stop it with `docker compose stop app` (or stop the native backend) and run the restore again.

### Permission Denied

```bash
chmod +x backup.sh restore.sh
```

### Large Backups

Large backups usually come from:

- many uploaded images
- accumulated runtime data, including old in-app backup JSON files
- large log files

Lower the in-app **Retention Period** to keep fewer JSON backups in the data directory.
