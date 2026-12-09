from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

from app.config import settings
from app.processor import enrich_and_aggregate

app = FastAPI(title=settings.app_name)


class SensorReading(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False)

    sensor_id: str = Field(min_length=1)
    value: float
    unit: str = "psi"


class IngestBatch(BaseModel):
    model_config = ConfigDict(extra="forbid")

    batch_id: str = Field(min_length=1)
    readings: list[SensorReading] = Field(max_length=settings.max_batch_items)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/v1/ingest")
def ingest_telemetry(payload: IngestBatch):
    if len(payload.readings) > settings.max_batch_items:
        raise HTTPException(status_code=413, detail="Batch exceeds max allowed items")

    readings = (reading.model_dump() for reading in payload.readings)
    summary = enrich_and_aggregate(readings)

    return {"batch_id": payload.batch_id, "summary": summary}
