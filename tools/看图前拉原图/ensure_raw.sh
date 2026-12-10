#!/bin/bash
# 看图类检查（seg check、seg hardgate、cellstrip／pinstrip 裁图、cache warm、events route 入库）之前先跑：
#   ensure_raw.sh <工作区> <册> [页,页,...]
# 先拉原图，再逐页核 data_full/<册>/<页>.png 在不在；缺一页就退出码 1。
# 原因：云会话的干净工作区没有原图时，看图步骤不报错、静默跳过（2026-12-10 T29/T30；12-09 route 979 格「缓存里没有字块」）。
set -u
WS=$1; VOL=$2; PAGES=${3:-}
HERE=$(cd "$(dirname "$0")" && pwd)
[ -n "${GUJI_DATA_TOKEN:-${GUJI_DATA_TOKEN_READ:-}}" ] || { echo "缺读令牌（GUJI_DATA_TOKEN 或 GUJI_DATA_TOKEN_READ）"; exit 2; }
export GUJI_DATA_TOKEN=${GUJI_DATA_TOKEN:-$GUJI_DATA_TOKEN_READ}
cd "$WS" || exit 2
if [ -z "$PAGES" ]; then guji source pull "$VOL" -w . | tail -1
else GUJI_WORKSPACE=$PWD python3 "$HERE/pull_pages.py" "$VOL" "$PAGES"; fi
if [ -z "$PAGES" ]; then
  PAGES=$(python3 -c "import json;print(','.join(sorted(json.load(open('data_full/$VOL/_pages.json'))['pages'], key=int)))" 2>/dev/null)
fi
miss=0
for p in ${PAGES//,/ }; do [ -s "data_full/$VOL/$p.png" ] || { echo "缺原图 data_full/$VOL/$p.png"; miss=$((miss+1)); }; done
n=$(echo "$PAGES" | tr ',' '\n' | grep -c .)
echo "册 $VOL：要 $n 页，缺 $miss 页"
[ $miss -eq 0 ]
