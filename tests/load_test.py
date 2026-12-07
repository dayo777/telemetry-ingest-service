import concurrent.futures
import json
import urllib.request

URL = "http://localhost:8000/v1/ingest"


def send_batch(batch_num: int):
    payload = {
        "batch_id": f"batch_{batch_num}",
        "readings": [
            {"sensor_id": f"sensor_{i % 10000:06d}", "value": float(i) * 0.25}
            for i in range(15_000)
        ],
    }
    req = urllib.request.Request(
        URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.status, resp.read().decode("utf-8")


if __name__ == "__main__":
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        futures = [pool.submit(send_batch, i) for i in range(25)]
        for fut in concurrent.futures.as_completed(futures):
            try:
                status, body = fut.result()
                print(f"OK [{status}]: {body[:100]}")
            except Exception as exc:
                print(f"FAILED: {exc}")
