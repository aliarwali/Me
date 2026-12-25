#!/bin/sh
# Replaces interpolated frames by really rendered ones in fast moves. Usage: inbetween.sh BLENDER_PYTHON "name seconds fps first last"...
cd "$(dirname "$0")"; P=$1; shift
for g in "$@"; do set -- $g; n=$1
 $P world1.py build/raw $n $2 $3 720 1280 ${SPP:-6} $((24/$3)) $4 $5 > build/raw/${n}_sub.log 2>&1
 for f in build/raw/${n}_sub/*.jpg; do j=$(basename $f .jpg | sed 's/^0*//'); ffmpeg -y -loglevel error -i $f -vf "scale=1080:1920:flags=lanczos,unsharp=5:5:0.5" -q:v 2 build/seq/$n/$(printf %04d $((j+1))).jpg </dev/null; done
 echo "$n $(ls build/raw/${n}_sub | wc -l) in-betweens"
done
