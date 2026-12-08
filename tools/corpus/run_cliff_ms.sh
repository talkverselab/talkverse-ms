#!/bin/bash
# 말레이어 절벽구간 한 번에(2026-12-08): 공개 자막 말뭉치 ms raw → 어근+접사 빈도·구간.
# 말뭉치·결과 표는 저장소 밖 ~/corpus/ms (공개 저장소 — 말뭉치 이름·작품 이름을 남기지 않는다).
# 받기: ~/corpus/README_local.txt 의 JA_SUB_URL 에서 ja → ms 로 바꾼 주소를 ~/corpus/ms/ms_raw.zip 으로.
set -e
PY=~/.venvs/id-corpus/bin/python   # pip install Sastrawi (인도네시아어앱과 같은 환경)
D=~/corpus/ms; OUT=$D/full
mkdir -p "$OUT"
[ -s "$D/ms_raw.zip" ] || { echo "말뭉치 없음 — $D/ms_raw.zip"; exit 1; }
$PY "$(dirname "$0")/cliff_ms.py" "$D/ms_raw.zip" "$OUT" --label ms
echo CLIFF_DONE
