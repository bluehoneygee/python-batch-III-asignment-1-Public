# assignment-python

Simple FastAPI + SQLModel project with Alembic migrations.

## Quick start

```sh
make dev
```

## Endpoints

- `GET /users`
- `POST /users`

## Migrations

```sh
uv run alembic revision --autogenerate -m "Your message"
uv run alembic upgrade head
```
