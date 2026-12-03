#!/bin/bash
# voix + son + planche de contrôle (aucun rendu) : bash scripts/prep.sh stories/x.json
export FF=~/Projects/kartograph-studio/.venv/bin/ffmpeg; cd "$(dirname "$0")/.."; P=~/Projects/kartograph-studio/.venv/bin/python
$P scripts/tts.py "$1" && cp src/timeline.json stories/timelines/$(basename $1) && $P scripts/mix.py && $P -c "
import json;t=json.load(open('src/timeline.json'));json.dump([round((b['start']+(b['end']-b['start'])*(.2 if b['shot']=='death' else .85))*30) for b in t['beats']],open('out/frames.json','w'))"
nice -n 15 npx remotion bundle src/index.jsx --out-dir out/bundle --log=error && rm -rf out/st out/sheet*.jpg && nice -n 15 node scripts/stills.mjs && $P scripts/sheet.py
