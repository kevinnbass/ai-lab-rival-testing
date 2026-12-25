#!/bin/bash
# the parts of the 33-lab map that were stopped at 12:38 AM CST on Dec. 25: four stress tests, the leaders, the close calls. Two workers side by side, at most 12 busy processes on each, nice 19. Skips a part that is done. Done marker data/tests/solve9.done
cd "$(dirname "$0")/.." || exit 1; T=data/tests; PY=.venv/bin/python
while [ "$(date +%s)" -lt "$(date -d '2026-12-25 07:31:00 UTC' +%s)" ]; do sleep 20; done
sha256sum --quiet -c $T/all_inputs_v215.sha256 || { echo "inputs changed" > $T/solve9.failed; exit 2; }
one(){ local h=$1 t=$2; shift 2; [ -e $T/rest_$t.ok ] && return 0; mv -f data/all/log/full$t.txt data/all/log/full$t.txt.old 2>/dev/null
  wrun --host $h -- env OMP_NUM_THREADS=1 nice -n 19 $PY -I scripts/wide.py --mode full --data data/all --near data/assignment.tsv --runs 1600 --tag $t --jobs 4 "$@" > data/all/log/full$t.txt 2> $T/rest_$t.err && date -u +%FT%TZ > $T/rest_$t.ok || echo "full$t failed" >> $T/solve9.failed; }
one worker1 _home --home & one worker1 _b7 --scores scores_b7.tsv & one worker2 _b8 --scores scores_b8.tsv & one worker2 _b9 --scores scores_b9.tsv &
wrun --host worker1 -- env OMP_NUM_THREADS=1 nice -n 19 $PY -I scripts/close_calls.py data/all > $T/close_calls.txt 2>&1 || echo "close calls failed" >> $T/solve9.failed &
wait; [ -e $T/solve9.failed ] && exit 3
wrun --host worker2 -- env OMP_NUM_THREADS=1 nice -n 19 $PY -I scripts/leaders.py data/all > $T/leaders9.txt 2>&1 || { echo "leaders failed" >> $T/solve9.failed; exit 4; }
sha256sum --quiet -c $T/all_inputs_v215.sha256 && date -u +%FT%TZ > $T/solve9.done
