#!/bin/bash
# run_wide_part.sh MODE : one wide map (4,000 shaken runs) and its six stress tests (1,600 each); the three modes run side by side
cd "$(dirname "$0")/.." || exit 1; m=$1; L=data/wide/log; mkdir -p $L; PY=.venv/bin/python; [ -x $PY ] || PY=python3; P="$PY -I scripts/wide.py --mode $m"
$P --jobs 8 > $L/$m.txt 2>&1 &
$P --jobs 4 --runs 1600 --seed 7 --tag _seed7 > $L/${m}_seed7.txt 2>&1 & $P --jobs 4 --runs 1600 --flat --tag _flat > $L/${m}_flat.txt 2>&1 & $P --jobs 4 --runs 1600 --shift Anthropic:+1 --tag _anth_up > $L/${m}_anth_up.txt 2>&1 &
$P --jobs 4 --runs 1600 --shift Anthropic:-1 --tag _anth_down > $L/${m}_anth_down.txt 2>&1 & $P --jobs 4 --runs 1600 --home --tag _home > $L/${m}_home.txt 2>&1 & $P --jobs 4 --runs 1600 --scores scores_first.tsv --tag _first > $L/${m}_first.txt 2>&1 & wait
touch $L/$m.done
