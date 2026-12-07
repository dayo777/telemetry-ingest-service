import time
from typing import Dict, List

# Trap 1: Eagerly allocated module-level lookup table (~140MB per worker process)
# When multiplied across 4 Gunicorn workers, this pushes memory high during load.
HEAVY_GEO_LOOKUP_TABLE: Dict[str, str] = {
    f"sensor_{i:06d}": f"zone_alpha_sector_{i % 64}_metadata_payload_" + ("X" * 180)
    for i in range(450_000)
}


def enrich_and_aggregate(readings: List[dict]) -> dict:
    # Trap 2: Materializes full duplicated copies in memory instead of streaming
    enriched_records = []
    for item in readings:
        sensor_id = item.get("sensor_id", "sensor_000000")
        zone_info = HEAVY_GEO_LOOKUP_TABLE.get(sensor_id, "unknown_zone")
        enriched_records.append(
            {
                "sensor_id": sensor_id,
                "value": float(item.get("value", 0.0)),
                "zone": zone_info,
                "raw_copy": dict(item),
                "processed_at": time.time(),
            }
        )

    total_value = sum(r["value"] for r in enriched_records)
    count = len(enriched_records)
    return {
        "processed_count": count,
        "average_value": round(total_value / count, 4) if count else 0.0,
        "sample_zone": enriched_records[0]["zone"][:32] if enriched_records else None,
    }
