#!/bin/bash
# render.sh NAME WIDTH HEIGHT : figure/NAME.html -> figure/NAME.png at twice the size
cd "$(dirname "$0")" && timeout 50 google-chrome --headless=new --disable-gpu --no-first-run --user-data-dir="$(mktemp -d)" --hide-scrollbars --force-device-scale-factor=2 --window-size=$2,$3 --virtual-time-budget=2500 --screenshot="$PWD/$1.png" "file://$PWD/$1.html" >/dev/null 2>&1; ls -la $1.png
