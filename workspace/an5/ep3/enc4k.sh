#!/bin/sh
# 4K HEVC upload master in 100 s segments (resumable): scale 1920x804 -> 3840x1608, x265 superfast ABR 2.7 Mb/s
cd /home/claude/an5/ep3
for i in $(seq 0 13); do
  s=$((i*100)); o=build/4k/s$(printf %02d $i).mp4
  [ -f $o ] && continue
  ffmpeg -v error -y -ss $s -t 100 -i out/Ep3_full.mp4 -an -vf "scale=3840:1608:flags=bicubic" -c:v libx265 -preset superfast -b:v 2700k -tag:v hvc1 -x265-params log-level=error build/4k/tmp.mp4 && mv build/4k/tmp.mp4 $o && echo "seg $i done $(date +%H:%M)"
done
echo ALLDONE
