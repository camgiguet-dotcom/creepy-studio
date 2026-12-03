#!/bin/bash
# Rendu local : à lancer seulement sur demande
cd "$(dirname "$0")/.."
N=$(node -p "require('./src/timeline.json').name")
npx remotion bundle src/index.jsx --out-dir out/bundle --log=error
nice -n 15 npx remotion render out/bundle Nacht "out/$N.mp4" --scale=2 --concurrency=2 --crf=16
