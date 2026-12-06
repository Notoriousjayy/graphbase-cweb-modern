"""Verify protected source blobs against the reviewed repository baseline."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
lock = json.loads((ROOT / "docs/provenance/source-lock.json").read_text())
errors = []
for entry in lock["sources"]:
    path = ROOT / entry["path"]
    if not path.is_file() or path.is_symlink():
        errors.append(f"missing or invalid: {entry['path']}")
        continue
    data = path.read_bytes()
    blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if blob != entry["blob"]:
        errors.append(f"changed: {entry['path']}")
if errors:
    raise SystemExit("\n".join(errors))
print(f"Verified {len(lock['sources'])} protected baseline blobs")
