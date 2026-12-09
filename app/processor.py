from collections.abc import Iterable


def enrich_and_aggregate(readings: Iterable[dict]) -> dict:
    """Calculate a batch summary without retaining every enriched reading."""
    count = 0
    total_value = 0.0
    sample_zone = None

    for reading in readings:
        count += 1
        total_value += float(reading["value"])

        sensor_id = reading["sensor_id"]
        if sample_zone is None:
            try:
                sensor_number = int(sensor_id.rsplit("_", 1)[-1])
                sample_zone = f"zone_alpha_sector_{sensor_number % 64}"
            except ValueError:
                sample_zone = "unknown_zone"

    return {
        "processed_count": count,
        "average_value": round(total_value / count, 4) if count else 0.0,
        "sample_zone": sample_zone,
    }
