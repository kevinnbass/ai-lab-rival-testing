#!/bin/bash
# the scores of the comprehensive maps, in this order: merge the blind scorers, app stores (METHOD.md 2.2), corrections (2.5)
cd "$(dirname "$0")/.." && python3 -I scripts/merge_all.py && python3 -I scripts/app_stores.py && python3 -I scripts/corrections.py
