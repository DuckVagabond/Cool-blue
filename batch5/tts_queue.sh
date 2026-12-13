#!/bin/bash
# runs TTS for the videos listed in order.txt, 2 workers
cd /home/user/Cool-blue; export KOKORO_DIR=/tmp/claude-0/s/715576129320/scratchpad/models
run() { v=$1; [ -f $v/vo.json ] || (cd $v && VIDEO_DIR=$PWD python3 -I ../shared/tts.py > tts.log 2>&1); echo "tts $v done"; }
export -f run
cat batch5/order.txt | xargs -P 2 -I{} bash -c 'run {}'
