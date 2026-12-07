from typing import List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.config import settings
from app.processor import enrich_and_aggregate

app = FastAPI(title=settings.app_name)

# Trap 3: Unbounded in-memory audit buffer that grows across requests
REQUEST_AUDIT_LOG: List[dict] = []


class SensorReading(BaseModel):
    sensor_id: str
    value: float
    unit: str = "psi"


class IngestBatch(BaseModel):
    batch_id: str
    readings: List[SensorReading]


@app.get("/health")
def health_check():
    return {"status": "ok", "audit_entries": len(REQUEST_AUDIT_LOG)}


@app.post("/v1/ingest")
def ingest_telemetry(payload: IngestBatch):
    if len(payload.readings) > settings.max_batch_items:
        raise HTTPException(status_code=413, detail="Batch exceeds max allowed items")

    raw_items = [r.model_dump() for r in payload.readings]
    summary = enrich_and_aggregate(raw_items)

    # Retains full payload in RAM indefinitely
    REQUEST_AUDIT_LOG.append({"batch_id": payload.batch_id, "payload": raw_items})

    return {
        "batch_id": payload.batch_id,
        "summary": summary,
    }
