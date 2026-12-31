#!/bin/sh
# Teksten en muziek op het gerenderde beeld. Gebruik: monteer.sh <map met tekstbeelden 0000.png..> <uit.mp4>
ffmpeg -v error -y -i output/riddersoft-bureau-beeld.mp4 -framerate 30 -start_number 0 -i "$1/%04d.png" -i music/track.mp3 \
 -filter_complex "[0][1]overlay=format=auto,format=yuv420p[v];[2]atrim=0:25,volume=0.9,afade=in:d=0.2,afade=out:st=23.5:d=1.5[a]" \
 -map "[v]" -map "[a]" -t 25 -c:v libx264 -preset medium -crf 18 -maxrate 14M -bufsize 28M -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$2"
