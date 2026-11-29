#!/bin/bash
# usage: enc.sh idx startframe nframes
i=$1; sf=$2; nf=$3
cd /home/claude/an5/ep/out
FPS=$(ffprobe -v error -select_streams v -show_entries stream=r_frame_rate -of csv=p=0 Simulatium_Ep1_v10_4K.mp4)
ss=$(python3 -c "from fractions import Fraction as F;print(float($sf/F('$FPS')))")
ffmpeg -loglevel error -y -ss $ss -i Simulatium_Ep1_v10_4K.mp4 -map 0:v -frames:v $nf -c:v libx265 -preset fast -b:v 4300k -maxrate 6000k -bufsize 12000k -x265-params log-level=error -pix_fmt yuv420p -tag:v hvc1 hseg/s$i.tmp.mp4 && mv hseg/s$i.tmp.mp4 hseg/s$i.mp4 && echo "seg $i ok"
