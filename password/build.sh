#!/bin/bash
# plant video: tts (once) -> parallel render -> hq audio -> mux.  KOKORO_DIR must point at the model files.
set -e; cd "$(dirname "$0")"; export VIDEO_DIR=$PWD; H=../shared
[ -f vo.json ] || python3 -I $H/tts.py >/dev/null
rm -f still_*.png; N=$(python3 -c "import json;print(len(json.load(open('lines.json'))))")
python3 -I render_password.py still hook:0.1 >/dev/null; rm -f still_*.png
for k in 0 1 2; do python3 -I render_password.py run $(seq $k 3 $((N-1))) >/dev/null & done; wait
python3 -I $H/audio_hq.py
for f in scenes/[0-9][0-9].mp4; do echo "file '$PWD/$f'"; done > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy silent.mp4
ffmpeg -v error -y -i silent.mp4 -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest password.mp4; rm -f list.txt silent.mp4; ls -la password.mp4
