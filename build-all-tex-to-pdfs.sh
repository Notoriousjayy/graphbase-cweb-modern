#!/usr/bin/env bash
set -euo pipefail
root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$root"
cmake --preset dev
cmake --build --preset dev --target cweave
exec python3 scripts/build_docs.py --cweave "$root/build/dev/cweave" --output "${1:-$root/build/documentation}"
