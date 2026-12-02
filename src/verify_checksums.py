
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

records = [
    json.loads(line)
    for line in (RAW / "REQUESTS.jsonl")
    .read_text(encoding="utf-8").splitlines()
    if line.strip()
]

records = [
    r for r in records
    if r.get("file", "").startswith(
        ("daymet_algonquin", "eccc_algonquin")
    )
]

assert len(records) == 23

for record in records:

    path = RAW / record["file"]

    actual = hashlib.sha256(
        path.read_bytes()
    ).hexdigest()

    if actual != record["sha256"]:
        raise ValueError(
            f"Checksum mismatch: {path.name}"
        )

    print("PASS:", path.name)

print(f"\nAll {len(records)} checksums passed.")
