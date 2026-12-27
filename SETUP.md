# Setup

Steps to run the project from a fresh clone. Commands are for Windows PowerShell, run from the project root.

Tested on 2026-12-27 with Python 3.13 and a local PostgreSQL 18: install into a new virtual environment, migrate and seed an empty database, list the routes.

## 1. Virtual environment and packages

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## 2. `server/.env`

Create the file with your own values. It is ignored by git; never commit it.

```
SECRET_KEY=<long random string>
JWT_SECRET_KEY=<another long random string>
DATABASE_URL=postgresql://<user>:<password>@localhost:5432/<database>
DEBUG=false
ADMIN_EMAIL=<admin email>
ADMIN_PASSWORD=<admin password>
ADMIN_NAME=<admin name>
```

A random string: `python -c "import secrets; print(secrets.token_hex(32))"`

## 3. Database

Use an existing PostgreSQL server and create an empty database:

```powershell
& "C:\Program Files\PostgreSQL\18\bin\createdb.exe" -U <user> -h localhost <database>
```

Or use Docker (not part of the 2026-12-27 test). Also add `POSTGRES_PASSWORD` to `server/.env`, matching the password in `DATABASE_URL`, with user `postgres` and database `civicPing`:

```powershell
docker-compose --env-file server/.env up -d postgres redis
```

## 4. Tables and seed data

```powershell
python -m alembic upgrade head
python -m server.database.seed
```

The seed creates the `SUPER_ADMIN` role and one admin user. Running it again is safe.

## 5. Run

```powershell
flask --app server routes
flask --app server run
```

The only endpoint so far is `POST /userMST/signup`. It validates the request and does not save anything yet.

```powershell
$body = @{ name = "Test"; email = "test@example.com"; password = "abc12345"; confirm_password = "abc12345" } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:5000/userMST/signup -ContentType "application/json" -Body $body
```

## Changing the models

```powershell
python -m alembic revision --autogenerate -m "describe the change"
# read and correct the new file in migrations/versions/ before applying it
python -m alembic upgrade head
python -m alembic check
```

- Autogenerate records only the difference between the models and the database. Do not create tables with `create_all`.
- A foreign key with `use_alter=True` written inside `create_table` is skipped without an error. Add it with `op.create_foreign_key` after both tables exist.

## How migrations were first set up (already done, do not repeat)

```powershell
python -m pip install alembic
python -m alembic init migrations
# edit migrations/env.py: target_metadata = Base.metadata, and set sqlalchemy.url from settings
python -m alembic revision --autogenerate -m "create user and role tables"
```
