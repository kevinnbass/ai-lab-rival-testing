#!/bin/bash
# the scores of the comprehensive maps, in this order: merge the blind scorers, corrections (METHOD.md 2.5 to 2.9), the sweep scored blind (2.12), corrections after its check (2.14), then the two rules that only raise: app stores (2.2), rivals named in filings (2.9)
cd "$(dirname "$0")/.." && python3 -I scripts/wave7.py --joint && python3 -I scripts/merge_all.py && python3 -I scripts/corrections.py && python3 -I scripts/wave7.py && python3 -I scripts/corrections.py all_corrections2.tsv && python3 -I scripts/app_stores.py && python3 -I scripts/rivals.py
