#!/bin/bash
# all solves side by side: base (4,000 shaken runs) and seven stress tests (1,500 each)
cd "$(dirname "$0")/.." || exit 1; S="python3 -I scripts/solve.py --runs 1500"
python3 -I scripts/solve.py --runs 4000 > data/tests/base.txt 2>&1 &
$S --oldrule4 --tag _oldrule4 > data/tests/oldrule4.txt 2>&1 & $S --shift Anthropic:+1 --tag _anth_up > data/tests/anth_up.txt 2>&1 & $S --shift Anthropic:-1 --tag _anth_down > data/tests/anth_down.txt 2>&1 &
$S --flat --tag _flat > data/tests/flat.txt 2>&1 & $S --seed 7 --tag _seed7 > data/tests/seed7.txt 2>&1 & $S --scores scores_first.tsv --tag _first > data/tests/first.txt 2>&1 & $S --data data/tests/metaopen > data/tests/metaopen.txt 2>&1 &
wait; cat data/tests/base.txt; for t in oldrule4 anth_up anth_down flat seed7 first metaopen; do echo "== $t"; head -10 data/tests/$t.txt | tail -8 | cut -f2-4 | paste -sd';'; done
