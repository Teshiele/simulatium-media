#!/bin/sh
# 4K HEVC upload master in 100 s segments (resumable): 1920x804 -> 3840x1608 padded to 16:9 3840x2160 (end screens need 16:9), x265 superfast ABR 2.15 Mb/s to stay under the 400 MiB chat limit (30 Nov)
cd /home/claude/an5/ep3
for i in $(seq 0 13); do
  s=$((i*100)); o=build/4k/s$(printf %02d $i).mp4
  [ -f $o ] && continue
  ffmpeg -v error -y -ss $s -t 100 -i out/Ep3_full.mp4 -an -vf "scale=3840:1608:flags=bicubic,pad=3840:2160:0:276:black" -c:v libx265 -preset superfast -b:v 2150k -maxrate 3800k -bufsize 7600k -tag:v hvc1 -x265-params log-level=error build/4k/tmp.mp4 && mv build/4k/tmp.mp4 $o && echo "seg $i done $(date +%H:%M)"
done
echo ALLDONE
