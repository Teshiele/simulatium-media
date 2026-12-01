#!/bin/sh
# 4K HEVC upload master in 100 s segments (resumable): 1920x1080 -> 3840x2160, x265 superfast ABR 3.6 Mb/s so the file stays
# well under the 400 MiB chat limit / ~440 MiB rule (Tesh 1 Dec: remember the 4K file size)
cd /home/claude/an5/ep4
for i in $(seq 0 7); do
  s=$((i*100)); o=build/4k/s$(printf %02d $i).mp4
  [ -f $o ] && continue
  ffmpeg -v error -y -ss $s -t 100 -i out/Simulatium_Ep4_full_1080.mp4 -an -vf "scale=3840:2160:flags=lanczos" -c:v libx265 -preset superfast -b:v 3600k -maxrate 6000k -bufsize 12000k -tag:v hvc1 -x265-params log-level=error build/4k/tmp.mp4 && mv build/4k/tmp.mp4 $o && echo "seg $i done $(date +%H:%M)"
done
echo ALLDONE
