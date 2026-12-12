#!/bin/bash
# usage: shared/build.sh <video_dir>   (needs lines.json + config.json in the folder; KOKORO_DIR optional)
set -e
V=$(cd "$1" && pwd); H=$(cd "$(dirname "$0")" && pwd); export VIDEO_DIR=$V
cd "$V"; rm -f still_*.png
[ -f vo.json ] || python3 -I "$H/tts.py" >/dev/null
N=$(python3 -c "import json;print(len(json.load(open('lines.json'))))")
python3 -I "$H/pen_video.py" still $(python3 -c "import json;print(json.load(open('lines.json'))[0][0])"):0.1 >/dev/null; rm -f still_*.png
A=$(seq 0 2 $((N-1))); B=$(seq 1 2 $((N-1)))
python3 -I "$H/pen_video.py" run $A >/dev/null & python3 -I "$H/pen_video.py" run $B >/dev/null; wait
python3 -I "$H/audio.py" >/dev/null
for f in scenes/[0-9][0-9].mp4; do echo "file '$PWD/$f'"; done > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy silent.mp4
ffmpeg -v error -y -i silent.mp4 -i mix.wav -c:v copy -c:a aac -b:a 160k -shortest "$(basename $V).mp4"
rm -f list.txt silent.mp4; ls -la "$(basename $V).mp4"
