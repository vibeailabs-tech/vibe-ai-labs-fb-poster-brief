#!/bin/zsh
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p xuat

chrome=""
for candidate in \
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  "/Applications/Chromium.app/Contents/MacOS/Chromium" \
  "/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary"
do
  if [[ -x "$candidate" ]]; then
    chrome="$candidate"
    break
  fi
done

if [[ -z "$chrome" ]]; then
  echo "Không thấy Chrome. Mở tin.html hoặc tin-so.html rồi chụp khung 1080×1080." >&2
  exit 1
fi

for name in tin tin-so; do
  "$chrome" \
    --headless \
    --disable-gpu \
    --hide-scrollbars \
    --force-device-scale-factor=2 \
    --window-size=1080,1080 \
    --virtual-time-budget=4000 \
    --screenshot="xuat/${name}.png" \
    "file://${PWD}/${name}.html"
done

sips -g pixelWidth -g pixelHeight xuat/tin.png xuat/tin-so.png
