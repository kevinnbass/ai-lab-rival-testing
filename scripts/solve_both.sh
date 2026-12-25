#!/bin/bash
# both comprehensive maps one after the other on a worker, then the three leaders; stops at the first error. Output data/tests/solve_{west,full}8.txt, leaders8.txt, done marker data/tests/solve8.done
cd "$(dirname "$0")/.." || exit 1
sha256sum --quiet -c data/tests/all_inputs_v215.sha256 || exit 2
for m in west full; do WRUN_QUEUE=60 wrun --remote -- bash scripts/run_comprehensive.sh data/all $m > data/tests/solve_${m}8.txt 2>&1 || { echo "$m failed" > data/tests/solve8.failed; exit 3; }; date -u +"$m done %FT%TZ" >> data/tests/solve8.log; done
WRUN_QUEUE=60 wrun --remote -- nice -n 19 .venv/bin/python -I scripts/leaders.py data/all > data/tests/leaders8.txt 2>&1 || { echo "leaders failed" > data/tests/solve8.failed; exit 4; }
sha256sum --quiet -c data/tests/all_inputs_v215.sha256 || exit 5
date -u +%FT%TZ > data/tests/solve8.done
