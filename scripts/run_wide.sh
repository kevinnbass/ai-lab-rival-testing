#!/bin/bash
# all three wide maps with their stress tests, side by side
cd "$(dirname "$0")" || exit 1; for m in full west tested; do bash run_wide_part.sh $m & done; wait; for f in ../data/wide/log/*.txt; do echo "== $(basename $f .txt)"; tail -1 $f; done
