#!/bin/sh
# Junta os quadros em dois vídeos. A cena nova abre em círculo, como na abertura atual.
# Uso: sh montar.sh <pasta dos quadros>
set -e
Q="$1"
S="$(dirname "$0")/.."
for f in v h; do
  ffmpeg -v error -y \
    -framerate 24 -i "$Q/${f}1/%03d.png" -framerate 24 -i "$Q/${f}2/%03d.png" \
    -framerate 24 -i "$Q/${f}3/%03d.png" -framerate 24 -i "$Q/${f}4/%03d.png" \
    -framerate 24 -i "$Q/${f}5/%03d.png" \
    -filter_complex "[0][1]xfade=transition=circleopen:duration=0.1667:offset=1[a];[a][2]xfade=transition=circleopen:duration=0.1667:offset=2[b];[b][3]xfade=transition=circleopen:duration=0.1667:offset=3[c];[c][4]xfade=transition=circleopen:duration=0.1667:offset=4,format=yuv420p[v]" \
    -map "[v]" -c:v libx264 -preset veryslow -crf 27 -movflags +faststart -an "$S/abertura-$f.mp4"
done
ls -l "$S"/abertura-*.mp4
