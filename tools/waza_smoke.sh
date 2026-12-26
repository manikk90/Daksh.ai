#!/usr/bin/env bash
# Validate the harness and a negative control; never invoke an AI provider.
set -euo pipefail
root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
bin="$root/.waza-bin/waza"
test -x "$bin" || { echo "Run bash tools/install_waza.sh first." >&2; exit 2; }
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cp -R "$root/evals/daksh-waza/." "$work/"
cd "$work"
"$bin" --no-telemetry --no-update-check preflight eval.yaml
"$bin" --no-telemetry --no-update-check run eval.yaml --engine mock --output positive.json
python3 - <<'PY'
from pathlib import Path
p = Path("eval.yaml")
s = p.read_text()
old = "^Mock response for:"
assert s.count(old) == 1
p.write_text(s.replace(old, "^IMPOSSIBLE_DAKSH_WAZA_SENTINEL$"))
PY
set +e
"$bin" --no-telemetry --no-update-check run eval.yaml --engine mock --output negative.json
rc=$?
set -e
[[ "$rc" == 1 ]] && test -s negative.json || { echo "Negative control did not produce expected grading failure." >&2; exit 1; }
python3 - <<'PY'
import json
from pathlib import Path
r = json.loads(Path("negative.json").read_text())
assert "IMPOSSIBLE_DAKSH_WAZA_SENTINEL" in json.dumps(r), "Missing negative-control evidence"
print("Offline Waza smoke: positive wiring passed; impossible predicate rejected. No live agent tested.")
PY
