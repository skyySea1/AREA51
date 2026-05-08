# AREA51 FastAPI Backend

This is the backend for AREA51. It serves AI experiment APIs now and will later power the frontend.

## Start locally

Install deps first:

```python
uv add --requirements requirements.txt
```

Then start the app:

```bash
uv run uvicorn main:app --host 0.0.0.0 --port 8000 --log-level debug --reload
```

or

```bash
make start
```

## Docker single

Build and run it directly:

```bash
docker build -f Dockerfile.web -t fastapi-api .
docker run --rm -v ./:/app -p 8000:8000 fastapi-api
```

or

```bash
make docker-single-build
make docker-single-start
```

Use a different database URL when needed:

```bash
docker run --rm -v ./:/app -p 8000:8000 -e DATABASE_URL="sqlite+aiosqlite:///./other.db" fastapi-api
```

## Lifespan

Startup and shutdown hooks are wired in the app entrypoint.

## Docker Compose

Build and start app plus database:

```bash
docker compose build
docker compose up -d
```

or

```bash
make docker-compose-build
make docker-compose-start
```

Stop it with:

```bash
docker compose down
```

or

```bash
make docker-compose-stop
```

## Tests

Run the test suite with:

```bash
python3 -m pytest
```

or

```bash
make test
```

Run tests with coverage:

```bash
python3 -m pytest --cov=. --maxfail=1 tests/
```

or

```bash
make test-cov
```

## Database

Sample model shape:

```sql
CREATE TABLE my_model (
    id SERIAL PRIMARY KEY,
    field1 VARCHAR(255) NOT NULL,
    field2 BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT NOW()
);
```
- Auto-incrementing primary key (`id`)
- String field with maximum length of 255 characters (`field1`)
- Boolean field with default value (`field2`)
- Automatic timestamp for record creation (`created_at`)
- Automatic timestamp for record updates (`updated_at`)

