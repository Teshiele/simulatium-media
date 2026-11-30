# Ep 3 lessons (to add to playbook)
- Transition SFX: no high-frequency "digital" sounds; a screechy derez was rejected (Tesh 30 Nov). Use soft warm whooshes, lowpass 5 kHz, below ambience level.
- Brand moment: the Ep 1 S I M U L A T I U M wordmark (co2/wordmark.png) fades in on black as Isla says "Welcome to Simulatium"; not the sigil.
- nano_banana_pro keeps drawing palms/grass in Palaeozoic scenes and toes on Tiktaalik: state "absolutely no palm trees, no grass", "fins with fin rays, NOT legs" explicitly; check every master.
- Veo: hopping/kneeling/sitting poses often show soles; plan "feet tucked/hidden" in keyframe and trim in QA. Single-finger gestures appear unprompted: say "never extends a single finger".
- Memory: decode clips to JPEG-in-RAM in the compositor (7 GB box); render in <=85 s parts in the foreground.
- Atlabs minimax_h3_image_to_video defaults to 21:9 when aspect_ratio is omitted (cause of letterboxed clips): always pass aspect_ratio 16:9.
- Veo can turn the cowlick into a green leaf sprout even without the word 'tufts' (AS17): add 'cowlick made of orange skin, never a leaf or sprout, nothing green on his head' to every Veo hero prompt.
- 30 Nov ~05:30–05:50 UTC: every MiniMax H3 2K job failed (about 60, credits refunded; a fresh test also failed). Fallback: Veo 3.1 1080p for scenery (28 credits / 8 s, cheaper than H3 2K's 32). Check get_result on a sample of H3 jobs early instead of assuming they are queued.
- shots.S (not clip_plan.json) is the shot list: check it before calling a clip unused (AR5 was deleted by mistake, refetched).
