#!/bin/sh
# Builds an episode from its scenes, sound and voice files. Usage: series/make.sh ep02 OUTPUT.mp4
set -e
cd "$(dirname "$0")"; E=$1; O=$2
python3 $E/scenes.py; python3 $E/sound.py & node animate.js $E; wait
cd $E/build; ls s??.mp4 | sed "s/.*/file '&'/" > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i mix.wav -af loudnorm=I=-15:TP=-1.5:LRA=11 -c:v libx264 -preset fast -crf ${CRF:-25} -pix_fmt yuv420p -c:a aac -b:a 192k -ar 44100 -movflags +faststart "$O"
