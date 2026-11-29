#!/bin/sh
# Restore the Simulatium pipeline into the absolute paths the scripts expect (/home/claude/an5, /home/claude/bbc).
# Usage: ./restore.sh            then put the ElevenLabs key in /home/claude/bbc/.key (never commit it)
set -e
cd "$(dirname "$0")/workspace"
find . -type f | while read -r f; do mkdir -p "/home/claude/$(dirname "$f")"; cp -n "$f" "/home/claude/$f"; done
echo "Restored $(find . -type f | wc -l) files under /home/claude (existing files left untouched)."
[ -f /home/claude/bbc/.key ] || echo "Missing /home/claude/bbc/.key — add the ElevenLabs API key before running any audio step."
