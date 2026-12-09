# Telemetry Ingest Service

A small FastAPI service that accepts batches of sensor readings and returns aggregate statistics.

## Run with Docker

```bash
cd deploy
docker compose up --build
```

The API is available at `http://localhost:8000`.

## Endpoints

- `GET /health` — service health check
- `POST /v1/ingest` — process a telemetry batch
- `GET /docs` — interactive API documentation

Example:

```bash
curl -X POST http://localhost:8000/v1/ingest \
  -H 'Content-Type: application/json' \
  -d '{"batch_id":"batch_1","readings":[{"sensor_id":"sensor_000001","value":10}]}'
```

## Run tests

```bash
python -m pytest
```
