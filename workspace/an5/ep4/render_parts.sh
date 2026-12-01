#!/bin/bash
# usage: render_parts.sh a1 b1 a2 b2 ...   (renders build/parts/p_<a>.mp4 sequentially)
cd /home/claude/an5/ep4
while [ $# -ge 2 ]; do
  python3 build4.py build/parts/p_$1.mp4 --part $1 $2 --scale 1280 > build/parts/log_$1.txt 2>&1 && echo "ok $1" >> build/parts/done.txt || echo "FAIL $1" >> build/parts/done.txt
  shift 2
done
