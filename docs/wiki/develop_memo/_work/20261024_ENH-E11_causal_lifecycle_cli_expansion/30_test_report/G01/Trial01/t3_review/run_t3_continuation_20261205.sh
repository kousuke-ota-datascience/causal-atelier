#!/usr/bin/env bash
set -euo pipefail

review=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
repo=$(git -C "$review" rev-parse --show-toplevel)
candidate="$repo/_tmp_work/ENH-E11-G01-Trial01-assembly-repaired-candidate"
out="$repo/_tmp_work/20261123_ENH_E11_working/G01_Trial01_T3_v1_formal"
python="$repo/.venv/bin/python"
launch="$out.continuation"

mkdir -- "$launch"
sha256sum "$review/t3_resume_20261205.py" "$review/t3_independent_audit.py" \
  "$review/t3_registration.json" "$review/owner_t3_continuation_20261205.md" > "$launch/launch_sha256"
status=0
systemd-run --user --wait --collect --quiet --unit=enh-e11-g01-trial01-t3-resume-worker \
  --property=Type=exec --property=Restart=no \
  --property=MemoryMax=1073741824 --property=MemorySwapMax=0 \
  /usr/bin/env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  "$python" "$review/t3_resume_20261205.py" "$candidate" "$out" || status=$?
printf '%s\n' "$status" > "$launch/runner_exit"
sha256sum --check --status "$launch/launch_sha256"
exec /usr/bin/env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 \
  "$python" "$review/t3_resume_20261205.py" "$candidate" "$out" --audit "$status"
