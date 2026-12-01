#!/bin/bash
# full-res 1920x1080 parts for the master: render_1080.sh a1 b1 a2 b2 ...
cd /home/claude/an5/ep4
while [ $# -ge 2 ]; do
  [ -f build/p1080/p_$1.mp4 ] || { python3 build4.py build/p1080/p_$1.mp4 --part $1 $2 > build/p1080/log_$1.txt 2>&1 && echo "ok $1" >> build/p1080/done.txt || echo "FAIL $1" >> build/p1080/done.txt; }
  shift 2
done
echo ALLDONE >> build/p1080/done.txt
