#!/bin/bash
# Final assembly. Usage: render.sh CLIPS_DIR OUT.mp4   (CLIPS_DIR/NAME/0001.png ... from ../brand/paint/tdec.py, ringclip.py, glow.py)
set -e; cd "$(dirname "$0")"; C=$1; O=$2; B=build/ep/build
python3 scenes.py; python3 clips.py "$C"; python3 sound.py
node ../../animate.js build/ep
for i in $(python3 -c "import json;print(*[x['id'] for x in json.load(open('$B/film.json'))])"); do printf "file 's%02d.mp4'\n" $i; done > $B/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $B/list.txt -i $B/mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 21.5 -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.5:LRA=9 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest "$O"
