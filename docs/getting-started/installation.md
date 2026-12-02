# Native Installation from Source

This guide covers running TradeTally without Docker, for local development or a custom server.

!!! note "Recommended for most self-hosted users"
    If you are self-hosting TradeTally for normal use, start with [Docker Deployment](../deployment/docker.md). It is the primary and better-supported installation path.

## Prerequisites

- Node.js 24.21.0 or newer (the version pinned in `.nvmrc`)
- `pnpm` 10.34.5
- PostgreSQL 16 (15 or newer works)
- Git

## 1. Clone the Repository

```bash
git clone https://github.com/GeneBO98/tradetally.git
cd tradetally
```

If you use nvm, select the pinned Node.js version from the repository root:

```bash
nvm install
nvm use
```

## 2. Install pnpm and Workspace Dependencies

The repository is a pnpm workspace containing `frontend` and `backend`. Install dependencies once from the repository root:

```bash
npm install -g pnpm@10.34.5
pnpm install
```

## 3. Create the Database

Connect as the PostgreSQL superuser (for example `sudo -u postgres psql`) and create a user and a database owned by it:

```sql
CREATE USER tradetally_user WITH PASSWORD 'your_secure_password';
CREATE DATABASE tradetally_db OWNER tradetally_user;
```

Making the user the database owner matters. On PostgreSQL 15 and newer, `GRANT ALL PRIVILEGES ON DATABASE` alone does not allow creating tables in the `public` schema, and the migrations fail.

## 4. Configure the Backend

```bash
cp backend/.env.example backend/.env
```

At minimum, update these values in `backend/.env`:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=tradetally_db
DB_USER=tradetally_user
DB_PASSWORD=your_secure_password
FRONTEND_URL=http://localhost:5173
CORS_ORIGINS=http://localhost:5173
JWT_SECRET=change_this_to_a_long_random_value
BROKER_ENCRYPTION_KEY=output_of_openssl_rand_hex_32
```

- `JWT_SECRET` must be at least 16 characters or the backend will not start. Generate one with `openssl rand -hex 32`.
- `FRONTEND_URL` must exactly match the address you open in the browser (scheme, host, port, no trailing slash). Requests from any other origin are rejected with `Origin is not allowed`. Add other addresses, such as `http://127.0.0.1:5173`, to `CORS_ORIGINS`.
- In-app backups go to `backend/src/data/backups` unless you set `BACKUP_DIR` (see [Backup & Restore](../deployment/backup.md#backup-directory)).

The backend reads `backend/.env` from the `backend` directory. The other settings are described in [Docker Deployment](../deployment/docker.md#configuration) and [API Configuration](api-keys.md); they work the same way on native installs.

## 5. Start the Backend

```bash
pnpm --dir backend run dev
```

The API runs on `http://localhost:3000`. Database migrations run automatically when the backend starts (unless `RUN_MIGRATIONS=false`). To run them by hand:

```bash
pnpm --dir backend run migrate
```

## 6. Start the Frontend

In a second terminal:

```bash
pnpm --dir frontend run dev
```

The frontend runs on port 5173 and forwards `/api` requests to the backend on port 3000. Open `http://localhost:5173` and register: the first account becomes the administrator (see [Administration](../deployment/admin.md)).

## Optional: AI CLI Providers

Native installs can use the **OpenAI Codex CLI** or **Claude CLI** as an AI provider. These are not available in the Docker image. See [AI Provider Configuration](api-keys.md#ai-provider-configuration) for the required `CODEX_CLI_PATH`, `CLAUDE_CLI_PATH`, and `AI_CLI_TIMEOUT_MS` settings.

## Running in Production Without Docker

The repository includes what you need to run TradeTally natively on a Linux server. In outline:

1. **Database and configuration:** create the database as in step 3 and configure `backend/.env` with `NODE_ENV=production`, your public `https://` URL in `FRONTEND_URL`, `INSTANCE_URL`, and `CORS_ORIGINS`, and `TRUST_PROXY=1` (one web server in front of the backend).
2. **Build the frontend:** `pnpm --dir frontend run build` writes the static site to `frontend/dist`.
3. **Run the backend with PM2:** `pm2 start scripts/ecosystem.config.js` starts the backend as `tradetally-backend-native` on port 3000, then `pm2 save` and `pm2 startup` keep it running across reboots.
4. **Serve with Nginx:** serve `frontend/dist` as the site root (with a fallback to `index.html`) and proxy `/api` to `http://localhost:3000`. Pass the `Host`, `X-Forwarded-For`, and `X-Forwarded-Proto` headers, set `proxy_read_timeout 900s` for long AI requests, and set `client_max_body_size` high enough for imports and backup restores.
5. **Update:** `scripts/update-native.sh` fast-forwards the current branch from its upstream, reinstalls dependencies, rebuilds the frontend, runs migrations, restarts the PM2 process, and reloads Nginx. It stashes any local changes first.

The step-by-step guide, including an example Nginx server block and a systemd alternative to PM2, is in [`documentation/MIGRATION_TO_NATIVE.md`](https://github.com/GeneBO98/tradetally/blob/main/documentation/MIGRATION_TO_NATIVE.md) in the repository.

## Next Steps

- [API Configuration](api-keys.md)
- [Importing Trades](../usage/importing-trades.md)
- [Backup & Restore](../deployment/backup.md)
- [Docker Deployment](../deployment/docker.md) if you want to move to the recommended self-hosted path later

## Troubleshooting

### Database Connection Errors

```bash
psql -h localhost -U tradetally_user -d tradetally_db -c "SELECT 1;"
```

### "permission denied for schema public" During Migrations

The database user does not own the database. As the PostgreSQL superuser, run:

```sql
ALTER DATABASE tradetally_db OWNER TO tradetally_user;
```

If tables were already created by another user, recreate the database with `OWNER tradetally_user` instead.

### Port Already in Use

```bash
lsof -i :3000
lsof -i :5173
```
