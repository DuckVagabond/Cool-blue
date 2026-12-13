#!/bin/bash
# usage: shared/ezbuild.sh <video_dir>   tts (once) -> parallel render -> audio -> mux (+loudnorm if LOUDNORM=1) -> cover -> qa
set -e; V=$(cd "$1" && pwd); H=$(cd "$(dirname "$0")" && pwd); NAME=$(basename $V); cd $V; export VIDEO_DIR=$V
[ -f vo.json ] || python3 -I $H/tts.py >/dev/null
rm -f still_*.png; N=9; rm -rf scenes; mkdir -p scenes
python3 -I render.py still hook:0.1 >/dev/null; rm -f still_*.png
for k in 0 1 2; do python3 -I render.py run $(seq $k 3 $((N-1))) >/dev/null & done; wait
python3 -I $H/audio_hq.py
for f in scenes/[0-9][0-9].mp4; do echo "file '$PWD/$f'"; done > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy silent.mp4
AF=""; [ "${LOUDNORM:-1}" = "1" ] && AF="-af loudnorm=I=-14:TP=-1.5:LRA=11"
ffmpeg -v error -y -i silent.mp4 -i mix.wav -c:v copy $AF -c:a aac -b:a 192k -shortest $NAME.mp4; rm -f list.txt silent.mp4
python3 -I render.py cover >/dev/null 2>&1 || true
python3 $H/qa.py $V
