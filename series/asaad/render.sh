#!/bin/sh
# Renders the 3D sequences at 8 fps, then interpolates and enlarges them to 24 fps frames. Usage: render.sh BLENDER_PYTHON [names...]  (needs build/seq.json)
cd "$(dirname "$0")"; P=$1; shift; mkdir -p build/raw build/seq
for n in ${@:-masal zafar army makkah tawaf kiswa kiswa2}; do
 f=$(python3 -c "import json;print(json.load(open('build/seq.json'))['$n'])"); s=$(python3 -c "print(($f+4)/24)")
 $P world.py build/raw $n $s 8 ${W:-720} ${H:-1280} ${SPP:-6} > build/raw/$n.log 2>&1
 mkdir -p build/seq/$n; ffmpeg -y -loglevel error -framerate 8 -i build/raw/$n/%04d.jpg -vf "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,tpad=stop=8:stop_mode=clone,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5" -q:v 2 build/seq/$n/%04d.jpg
 echo "$n $(ls build/raw/$n | wc -l) raw, $(ls build/seq/$n | wc -l) of $f needed"
done
