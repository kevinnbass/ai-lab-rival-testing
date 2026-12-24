#!/bin/bash
# run_comprehensive.sh DIR west|full [RUNS] [STRESS_RUNS] : one comprehensive map (METHOD.md 2.0) and its eight stress tests, side by side; run the two maps as two jobs. Every job writes its own files; DIR/log/<mode><tag>.txt ends with one line of json.
cd "$(dirname "$0")/.." || exit 1; D=$1; m=$2; N=${3:-4000}; M=${4:-1600}; mkdir -p $D/log; PY=.venv/bin/python; [ -x $PY ] || PY=python3
go(){ local m=$1 t=$2 r=$3; shift 3; $PY -I scripts/wide.py --mode $m --data $D --near data/assignment.tsv --runs $r --tag "$t" --jobs ${J:-4} "$@" > $D/log/$m$t.txt 2>&1 || echo "FAILED $m$t"; }
  J=16 go $m "" $N & go $m _seed7 $M --seed 7 & go $m _flat $M --flat & go $m _anth_up $M --shift Anthropic:+1 & go $m _anth_down $M --shift Anthropic:-1 & go $m _home $M --home &
  [ $m = full ] && J=8 go tested "" $N &   # China's labs tested, not testing: the page shows it, without stress tests
  for b in b7 b8 b9; do [ -f $D/scores_$b.tsv ] && go $m _$b $M --scores scores_$b.tsv & done; wait
for f in $D/log/*.txt; do echo "== $(basename $f .txt) $(tail -n1 $f | cut -c1-900)"; done; date -u +%FT%TZ > $D/log/$m.done
