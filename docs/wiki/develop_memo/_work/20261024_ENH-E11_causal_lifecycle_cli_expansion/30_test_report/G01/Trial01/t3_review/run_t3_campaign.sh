#!/usr/bin/env bash
set -euo pipefail

review=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
repo=$(git -C "$review" rev-parse --show-toplevel)
work="$repo/_tmp_work/20261123_ENH_E11_working"
candidate="$repo/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate"
out="$work/G01_Trial01_T3_v1_formal"
python="$repo/.venv/bin/python"
grant="$review/owner_t3_execution_authorization_20261130.md"

# One launch for this registration, with a durable record even if startup fails.
mkdir -- "$out.launch"
git -C "$review" rev-parse HEAD > "$out.launch/evidence_commit"
sha256sum "$review/t3_registration.json" "$grant" "$review/t3_independent_audit.py" > "$out.launch/launch_sha256"

status=0
systemd-run --user --wait --collect --quiet --unit=enh-e11-g01-trial01-t3-worker \
  --property=Type=exec --property=Restart=no \
  --property=MemoryMax=1073741824 --property=MemorySwapMax=0 \
  /usr/bin/env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  "$python" "$review/t3_runner.py" formal --candidate "$candidate" --out "$out" --owner-approval "$grant" \
  || status=$?
printf '%s\n' "$status" > "$out.launch/runner_exit"
if test -f "$out.launch/launch_sha256" && ! sha256sum --check --status "$out.launch/launch_sha256"; then
  printf '%s\n' 'Campaign identity changed during execution. Review the retained ledger.' >&2
  exit 2
fi
exec /usr/bin/env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 \
  "$python" "$review/t3_independent_audit.py" "$out" "$status" "$grant" --publish
