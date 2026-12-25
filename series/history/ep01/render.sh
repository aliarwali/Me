#!/bin/sh
# Renders the 3D shots and brings them to 24 fps 1080x1920. Usage: render.sh BLENDER_PYTHON "name seconds fps twos|flow"...
cd "$(dirname "$0")"; P=$1; shift; mkdir -p build/raw build/seq
for g in "$@"; do set -- $g; n=$1
 $P world1.py build/raw $n $2 $3 720 1280 ${SPP:-6} > build/raw/$n.log 2>&1
 rm -rf build/seq/$n; mkdir -p build/seq/$n
 [ "$4" = flow ] && I="minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none" || I="fps=24"
 ffmpeg -y -loglevel error -framerate $3 -i build/raw/$n/%04d.jpg -vf "$I,tpad=stop=12:stop_mode=clone,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5" -q:v 2 build/seq/$n/%04d.jpg
 echo "$n $(ls build/raw/$n | wc -l) raw, $(ls build/seq/$n | wc -l) frames"
done
