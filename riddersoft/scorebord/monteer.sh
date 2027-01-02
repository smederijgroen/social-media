#!/bin/sh
# monteer.sh <beelden> <af-map met tekst/ en klap.wav> <muziek.m4a> <uit.mp4>
ffmpeg -v error -y -framerate 30 -i "$1/%04d.jpg" -framerate 30 -i "$2/tekst/%04d.png" -ss 48 -i "$3" -i "$2/klap.wav" \
 -filter_complex "[0][1]overlay=format=auto,format=yuv420p[v];[2]atrim=0:20,asetpts=PTS-STARTPTS,volume=1.0,afade=in:d=0.3,afade=out:st=18.4:d=1.6[m];[3]volume=0.8[k];[m][k]amix=inputs=2:normalize=0,alimiter=limit=0.9:level=0,loudnorm=I=-15:TP=-1.5:LRA=9[a]" \
 -map "[v]" -map "[a]" -t 20 -r 30 -c:v libx264 -profile:v high -preset medium -crf 17 -maxrate 14M -bufsize 28M -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$4"
