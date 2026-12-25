#!/bin/bash
# run_comprehensive.sh DIR west|full [RUNS] [STRESS_RUNS] : one comprehensive map (METHOD.md 2.0) and its eight stress tests, at nice 19 and at most 16 busy processes (four jobs of four). Every job writes its own files; DIR/log/<mode><tag>.txt ends with one line of json.
cd "$(dirname "$0")/.." || exit 1; D=$1; m=$2; N=${3:-4000}; M=${4:-1600}; mkdir -p $D/log; PY=.venv/bin/python; [ -x $PY ] || PY=python3
export D PY OMP_NUM_THREADS=1
one(){ m=$1 t=${2#-} r=$3; shift 3; mv -f $D/log/$m$t.txt $D/log/$m$t.txt.old 2>/dev/null; nice -n 19 $PY -I scripts/wide.py --mode $m --data $D --near data/assignment.tsv --runs $r --tag "$t" --jobs 4 "$@" > $D/log/$m$t.txt 2>&1 || echo "FAILED $m$t"; }; export -f one
{ echo "$m - $N"; [ $m = full ] && echo "tested - $N"  # - = no tag
  echo "$m _seed7 $M --seed 7"; echo "$m _flat $M --flat"; echo "$m _anth_up $M --shift Anthropic:+1"; echo "$m _anth_down $M --shift Anthropic:-1"; echo "$m _home $M --home"
  for b in b7 b8 b9; do [ -f $D/scores_$b.tsv ] && echo "$m _$b $M --scores scores_$b.tsv"; done; } | xargs -P 4 -I{} bash -c 'one {}'
for f in $D/log/*.txt; do echo "== $(basename $f .txt) $(tail -n1 $f | cut -c1-900)"; done; date -u +%FT%TZ > $D/log/$m.done
