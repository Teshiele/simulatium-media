#!/bin/sh
cd /home/claude/an5/ep3
nice python3 build3.py out/tracks/Simulatium_Ep3_audio_en.m4a --audio-only --track > /tmp/mix_en.log 2>&1 && echo "en done $(date +%H:%M)"
for l in es pt fr de id hi ja ar; do
  nice python3 build3.py out/tracks/Simulatium_Ep3_audio_$l.m4a --audio-only --lang $l > /tmp/mix_$l.log 2>&1 && echo "$l done $(date +%H:%M)" || echo "$l FAILED"
done
echo MIXDONE
