# simulatium-media

## Simulatium production pipeline
- **PLAYBOOK.md**: the end-to-end process (research → script → visuals → narration → dubs → captions → thumbnails → Shorts → metadata → upload) with quality gates and the lessons from Episode 1.
- **workspace/**: the pipeline scripts and episode data, mirrored at the paths they run from (`/home/claude/an5`, `/home/claude/bbc`). Run `./restore.sh` in a new session.
- No media and no keys are stored here. The ElevenLabs key goes in `/home/claude/bbc/.key` at runtime.
- Large uploads are still hosted temporarily on other branches when needed (e.g. `upload-test`).
