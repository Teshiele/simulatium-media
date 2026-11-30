#!/bin/sh
# full video re-render in 85 s parts (resumable: delete a part to redo it)
cd /home/claude/an5/ep3
for s in 0 85 170 255 340 425 510 595 680 765 850 935 1020 1105 1190 1275; do
  o=build/parts/p$(printf %04d $s).mp4; [ -f $o ] && continue
  e=$((s+85)); python3 build3.py $o --part $s $e > /tmp/part_$s.log 2>&1 && echo "part $s done $(date +%H:%M)" || echo "part $s FAILED"
done
(for f in build/parts/p*.mp4; do echo "file '$(basename $f)'"; done) > build/parts/list.txt
ffmpeg -v error -y -f concat -safe 0 -i build/parts/list.txt -c copy build/_v.mp4 && echo CONCAT_DONE
