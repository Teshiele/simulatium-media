# Simulatium episode playbook (v1.1, 29 Nov 2026, distilled from Ep 1 "20,000 Years Ago"; 16:9 from Ep 2)

The standard is world-class Hollywood-documentary quality. Every video is treated as if its KPI is to go viral from upload one.
Work through the stages in order. Each one ends in a **gate**; don't start the next stage until it passes.

---

## 0. Setup (each new session)
1. Clone this repo and run `./restore.sh`. It copies `workspace/` back to `/home/claude/...`, where the scripts expect it (absolute paths).
2. Put the ElevenLabs key in `/home/claude/bbc/.key`. Scripts read it from there. **Never print it or commit it.**
3. Read the project docs: *Simulatium production status* (current state and IDs), *upload runbook*, *hero rulebook*, *launch plan*.
4. Check the Atlabs balance (get_account). Budget about **5,400 credits per episode including 4 Shorts**; Ep 2+ should be lower because masters are reused.
5. Keep **≥1 GB free disk** before any render. A full disk once corrupted a FLAC mid-assembly. Delete intermediates you made; ask Tesh before deleting anything else.

## 1. Topic research and positioning
- **Gate A (launch slate):** Tier A demand (≥100k YouTube searches a month, vidIQ), **plus** virality proof: in the last 2 years a channel under 100k subscribers hit 10× its usual views on the topic, or 3+ videos on it passed 1M.
- **Our edge:** a computable answer, a twist, and a "you / your body / your city" hook.
- Write the **title and thumbnail concept first**. The thumbnail is one striking, high-contrast image with a curiosity gap and a language-neutral number (e.g. "−20,000"); no split screens, no busy collages.
- No Dubai-specific framing (the Burj Khalifa as a reference object is fine). The audience is global.

## 2. Script (Isla narrates; the hero is nameless and is "you")
- **8+ minutes.** Chapters escalate on the sim clock (minute 3 → hour 3 → day 3 → week 3 → day 40 → year 3 → twist).
- **Cold open:** sofa → wake in the scenario → stakes → "the clock on your wrist has just started".
- **Simulation layer beats** (mandatory every episode):
  - load-in line: "Welcome to Simulatium. Every simulation runs on real science. [pause] This one starts… [whispers] now.";
  - HUD readout; corner bug clock that changes per chapter;
  - twist counter;
  - exit rez back to the sofa;
  - "Next time…" tease.
- **On-screen frames carry no English words** (numbers and icons only), so dubs reuse the visuals.
- Every fact needs a source: list them in the description, plus "our own simple model" for derived numbers.
- Engagement prompts in the VO: "Where are you watching from?" early; subscribe ask mid-episode (after a peak); the final question as the comment prompt.
- **Gate B:** Tesh approves the script, unless he has waived review for that episode.

## 3. Visual production (Atlabs)
- **Masters first:** hero master 10181212, expressions 10181219, hide-cloak 10190061, tribe sheet 10187806, sleeping wrist 10199780, cave lion (maneless) 10242194.
  - Make a master for **every recurring creature or character** before any shots, then use it as the reference everywhere.
- **Keyframes:** nano_banana_pro (**16:9** for the episode from Ep 2, 9:16 for Shorts, 2K) with reference ids. Prompt blocks live in `workspace/an5/ep/shots.py` (HERO, CLOAK, ST/STW…).
- **Motion:**
  - **Veo 3.1** for acting: 42/56 credits for 6/8 s; 1080p; generate_audio for ambience. It supports an end frame (used for loops).
  - **MiniMax H3 2K** for scenery: 4 credits per second.
- **Known model failure modes:**
  - Veo turns the hero around or wakes him late in a take: trim the take.
  - H3 invents digits on watch faces: use Veo for any watch shot.
  - The words **"tufts of dry grass"** in a prompt make Veo morph the hero's head tuft into a leaf or sprout. In motion prompts, describe it as "a smooth glossy orange cartoon cowlick made of the same skin as his head".
  - Cave lions are **maneless**: generic "lion" prompts give a mane.
  - Generations fail sometimes; re-phrase and retry (avoid surveillance wording like "being watched").
- **Cultural rules:** soles of the feet never toward camera; no pointing, thumbs-up or OK sign; give and eat with the right hand. Check every clip and trim any frames that break them.
- **QA:** contact sheets (`qa.py`) of every clip at 4–5 timestamps, checked for character drift, leaf tuft, extra fingers, text or signs, and the sole rule.
- **Gate C:** every clip in the EDL passes QA.

## 4. Edit and build (`workspace/an5/ep`)
- `edl.py` holds the sections as (shot, clip, in, out, transition, extras).
- `build_ep.py <section>` renders each section chunk. Per-shot grade, tail handles so crossfades are covered, ambience placed per segment, chunk audio level-matched.
- **From Ep 2: full-frame 16:9 (1920×1080 build, 3840×2160 upload), no letterbox bars.** Ep 1's 2.39:1 frame made YouTube disable end screens ("unsupported aspect ratio"), and YouTube advises against baked bars. Keep the film look through lighting and grade. The bug sits inside the picture.
- **End screen:** reserve the last 20 s for 4 end-screen elements (Subscribe, Best for viewer, playlist, next episode), and keep the picture calm there.
- `simbuild.py` builds the load-in insert with the sigil tracked on the watch display (connected-component mask), then the grid rez and HUD.
  - The insert length X follows from the welcome's length.
- `simexit.py` builds the exit rez.
- `graphics.py` makes the score cards and the end screen.
- `assemble.py end <out.mp4>` does the final assembly in about 20–25 min:
  - VO, ambience, score and SFX, with sidechain ducking;
  - loudnorm to −14 LUFS;
  - the bug, its pulses and interface **blips**;
  - **`alimiter … level=disabled`**, because the auto level raises loudness.
- **Rule:** a counter must always match the era on screen.
- **Don't feed one ffmpeg graph the same input twice**: buffering caused an out-of-memory kill. Use separate inputs with -ss/-t.

## 5. Narration (Isla, ElevenLabs eleven_v3, voice VQsuBbuxLjnKBgYLa5sd, seed 20000, stability 0.5, similarity 0.8)
- **Record as about 6 continuous takes**, never line by line. Line-by-line recording sounds like different sessions.
- **Split each take on the real pauses** using speech-to-text word timings aligned to the script (`gen_vo.py`, `vad.py`). **Never split on TTS character timings**: they run late and clip word onsets, and drift badly for Japanese.
- `proc_vo.py` applies one chain to everything: per-take level match to −13 LUFS, 70 Hz high-pass and a gentle compressor.
- `stt_check.py` transcribes every line and checks its first and last words. **Mandatory.**
- `welcome_fx.py`: the welcome at full narration level, a 0.45 s beat after "Welcome to Simulatium.", a held pause before "now", the bed ducked under her, and the sweep after "now".
- Lines never overlap. A long line pushes the next one later (`vo2/shift.json`); tempo is capped at 1.06× for English.
- **Gate D:** Tesh reviews a 720p cut. Fix every note at its root cause and re-QA with speech-to-text.

## 6. Dubs: es, pt(-BR), fr, de, id, hi, ja, ar (`gen_dub.py`, `stt_dub.py`, `mix_dub.py`)
- Claude translates into `dub/tr/<lang>.txt` as `key|text`, keeping the v3 tags in English.
  - **Tighten wording rather than speeding up the voice.** Japanese needs the most condensing; French and Arabic some.
  - Write "Simulatium" in the local script where needed (hi सिम्युलेटियम, ja シミュラティウム, ar سيميولاتيوم).
- **Record:** the same 6-take structure with the isla_xx voices (bbc/rts/voices.json), language_code, seed 20000. Per-take seed override: `dub/<lang>/takes/<T>.seed`. Use it when the voice skips a phrase (it happened once in pt).
- **Split** on speech-to-text of each whole take. Tempo cap 1.10×; welcome window 9.1 s.
- **QA** with `stt_dub.py` on all lines; listen to the flags. Real catches so far: a skipped phrase, and a garbled word (hi "germs").
- **Mix:** `mix_dub.py <langs>` rebuilds the whole soundtrack from the English stems.
  - Validate the pipeline once by rebuilding the English track: it must show a 0 ms offset against the master.
  - LIMIT env sets the final limiter (0.8 if the true peak runs over).
- **Captions:** `make_captions.py en,…`. Every cue is timed from word-level speech-to-text of its own line and appears about 0.1 s before the words; ja lines break after particles.
- **Kit:** zip the 8 m4a audio tracks, 9 SRT files and 3 thumbnails, and send it to Tesh. Send a 75 s sample with burned-in captions as a preview.

## 7. Thumbnails (`workspace/an5/thumb/make_thumbs.py`)
- Make 3 variants of the single-image curiosity-gap concept from the hero refs, then composite "−20,000"-style text and the real sigil on the watch.
- Check them at phone size. Lead with the strongest; Tesh runs Test & Compare with the other two.

## 8. Shorts, 3–4 per episode (`workspace/an5/shorts`)
- **Native 9:16 footage.** New keyframes plus Veo/H3, never crops of the episode frames. About 290 credits per Short.
- **Structure:**
  - a hook in the first second;
  - a new beat every 2–4 s;
  - 28–34 s long;
  - a cliffhanger last line that **runs straight back into the first line**;
  - "somewhat sensationalised".
- **Seamless loop:** set the Veo end frame of the last shot to the first shot's keyframe, then a 0.15–0.3 s blend into frame 1.
  - The score bed's tail is folded into its head, so start and end levels match within 1 dB.
- **VO:** one continuous Isla take per Short. `tighten.py` caps pauses at about 0.4 s and applies a 1.03–1.04 tempo.
- **Cuts land on word timings.** Captions are pop-on word groups (Inter Black 96, yellow active word, y≈1280, clear of the Shorts UI). Sim chip top-left.
- **Cross-link Shorts** (e.g. the lion's eyes appear inside the Wake Short).
- **Targets:** >75% stayed-to-watch, >80% retention. Judge them in Analytics after launch.

## 9. Metadata and upload (see the upload runbook for IDs)
- `bbc/meta/<key>_meta.py` → `common.build()` produces 9-language titles and descriptions:
  - the format line first ("Simulatium runs real-science simulations, and you're the one inside them.");
  - hook paragraph; chapters; sources; comment prompt; language line; hashtags.
- **Tags** (≤480 characters) across the audience clusters: what-if and science explainers · nature documentaries · survival and bushcraft · prehistory and anthropology · ancestry and DNA · animation · games. **Never misleading tags** (no ASMR unless it is ASMR).
- **Episode upload master:** 4K HEVC **3840×2160**, ≤4.3 Mbps for an 11-min film (about 350 MiB). The chat file limit is **below 440 MiB** (a 462 MB file was refused). Encode in about 85 s segments in the foreground and join them with -c copy (`workspace/an5/ep/out/hseg/enc.sh`). YouTube gives uploads of 1440p and above its better codec. Tesh uploads it in Studio as Private (the Atlabs CDN caps at 200 MB).
- **Shorts:** host on the Atlabs CDN, upload via Zapier `upload_video`, private.
- **One PUT for all metadata:** `videos?part=snippet,localizations,status`, including `containsSyntheticMedia: true`.
- Thumbnail via Zapier; add the video to its playlists.
- **Tesh:** adds audio tracks and captions in Studio; runs Test & Compare; sets each Short's Related video to the episode at launch; switches to public on the release schedule.
- After publishing: reply to comments within 48 h; pin the comment prompt.

## 10. Housekeeping
- Update the project's *production status* doc after every version (what changed, rules learned, credits).
- Commit new or changed scripts and episode data to this repo (no media, no keys).
- Delete superseded renders, so disk stays above 1 GB.

## Lessons log (Ep 1)
| Problem | Fix (now standard) |
|---|---|
| Cold audience didn't realise it's a simulation channel | Simulation layer: load-in, sigil, HUD, bug, twist counter, exit |
| Black bars wasted space | Native 2.39:1, bug inside the picture |
| Bug changes not noticed | 1.6 s pulse (pop, cyan bloom, ripple) plus a soft blip |
| Counter showed present-day while scenes were 20,000 years ago | Counter is driven by on-screen era (ramp only during the generations montage) |
| Isla sounded "recorded differently" between scenes | Continuous takes, one processing chain, smoother ducking |
| Clipped "Tonight" and "Welcome" | Split on real pauses and speech-to-text timings; STT check on every line |
| Welcome too soft, rushed, "now" buried | welcome_fx: level, beats, ducking, sweep after "now" |
| Japanese dub lines lost their first word | Split on whole-take speech-to-text, not TTS alignment |
| Dub ran long | Condense the translation, don't speed the voice |
| Old thumbnails too busy or low contrast, one with a glitch | Single-image curiosity gap; check at phone size |
| Head tuft became a leaf in Veo | Cowlick wording; avoid "tufts" in prompts |
| Lion had a mane | Maneless master reference for every lion shot |
| Disk full corrupted the audio | Keep ≥1 GB free; verify the master decodes cleanly |
| alimiter auto level raised loudness | `level=disabled` |
| 991 MB master couldn't be sent | 4K HEVC ≤4.3 Mbps, about 350 MiB (limit is below 440 MiB) |
| End screen disabled: "unsupported aspect ratio" (2.39:1) | 16:9 full frame from Ep 2; Ep 1 uses Cards instead |
| Upload arrived as Unlisted | Check privacy after every Studio upload; set it in the metadata PUT |
| Channel PUT with brandingSettings plus localizations returned 400 | Send two separate PUTs |
| Background encodes die when a turn is interrupted | Keep long renders inside an active turn, or restart them |

## Lessons from Ep 2 (29 Nov)
- Narration must sound like one recording: as few takes as possible (eleven_v3 max 5,000 characters per take, so 2 takes for about 7,800), split at a scene break, keep each take's own pacing inside a section (timeline2.py), add beats only between sections. Direct Isla brightly (curious, intrigued, excited); whispers and "softly" everywhere put viewers to sleep.
- Veo animates background crowds even when told the world is frozen: freeze_bg.py keeps the acting characters live in a soft box and freezes the rest to the clip's own first frame (alphamerge + overlay; maskedmerge with a gray mask ghosts).
- H3 animates "frozen" objects and people too: use local keyframe push-ins for frozen scenery.
- Tracking/walking shots in a frozen world can't be fixed in post: use a keyframe push-in.
- Short sections: slow the K/G/H shots (up to 3x) before ever slowing acting.

## Ep 3 additions (30 Nov 2026)
- **Dubs (gen_dub3.py):** windows come from the final timeline (gap to the next line; the last line of a section gets its English length + 0.4 s). Placement in the mix starts each dub line on the English start and pushes it later only if the previous line is still running (`build3.py --lang xx`, `dubcheck.py` reports late lines and section overruns).
- **Seed changes pacing:** the same text can come out 20% slower on another seed. If a take runs long, try another seed before cutting more words (fr take E: seed 1 = +5 s, seed 0 = fine).
- **Loanwords break the split:** STT writes names like Tyrannosaurus/Triceratops in Latin script in hi/ar, so the first words don't align and the boundary lands late. The split now extrapolates a line's start/end from the first/last matched character using the TTS spacing.
- **Check every track for clicks:** max sample-to-sample jump must stay below ~1.0 (pt had one right-channel click; patched by interpolation).
- **sidechaincompress ends with its shortest input:** apad the VO key, or everything after the last line goes silent (Ep 3 v1 end screen was silent). Give the end screen its own light music cue and dissolve from the exit wordmark into it.
- **Upload master for a 2.39:1 build:** pad to 3840×2160 so YouTube end screens stay enabled; ABR ≈2.35 Mb/s for 22 min keeps it under the ~440 MiB chat limit; x265 superfast at 4K runs ≈3× realtime on 2 cores (100 s segments, resumable `enc4k.sh`).
- **Never run two encode loops writing one temp file:** it silently corrupted 9 clips; decode-check every clip before rendering.

## Sound rules (Tesh, 30 Nov, from the Ep 3 v3 notes) — apply to every episode
1. **Isla dominates whenever she speaks.** The effects-and-music stem above 120 Hz is ridden down under every word (`mix3.py`) so her speech band (300 Hz–4 kHz) sits **about 6 dB above everything else (never more than ~18 dB of cut)**; 12 dB was too much ("lost the impact, Isla over-dominant"); below 120 Hz (sub, rumble body) is never ducked, because it gives the weight and does not mask speech. Check with `vocheck.py` (stems from `build3.py --stems`): every line ≥ ~2 dB at its worst moments, most far higher. Tame steady noise beds (wind, heat) under narration rather than the hits.
2. **Big moments get clear air.** If a major hit (flash, quake, eruption, stomp) lands within ~1 s of a line starting, start the line 1–1.6 s later (`VOSHIFT`, only where the next line has room); the hit plays at full force, then she speaks over the tail. If there's no room, the rider handles it.
3. **Hits lead the picture slightly.** Motion-detected events are placed 0.12–0.15 s before the frame change; a sound that arrives with or after the visual reads as late.
4. **Music at one steady level.** Every cue normalised to the same loudness (−16 LUFS before the −15 dB bed gain) with a slow compressor on swells; no cue louder than another (Ep 3 reference: the asteroid-approach level).
5. **No high-frequency ringing.** Run `hfclean.py` on all generated music and effects (removes the generator's steady tones on 172/200 Hz grids) and darken hiss-heavy layers.
6. **Hollywood weight:** layered hits (designed impact + debris + synthesised sub drop + tremolo rumble), footfalls detected from lower-frame motion, a silence beat where the simulation cuts out, one linear loudness gain + a true-peak limiter (no dynamic loudnorm, which flattens the hits).
7. **Never play a clip backwards.** The compositor used to ping-pong a clip that was shorter than its shot (Tesh: "the last second plays in reverse"). Now: slow up to 1.8×, otherwise stretch forward; any shot still short gets a **Veo extension** from its last good frame (`build/ext/join.py`). Run the "still short" check before every render.
8. **Mix memory:** one `build3.py` audio mix needs ~5 GB; never run it beside a video render or a second mix (an OOM kill is silent in a loop).
- **Chat upload limit is 400 MiB (30 Nov 2026).** A 415 MiB Ep 3 master was refused. Size 4K masters to ≤385 MiB: ≈2.15 Mb/s video + 192 kb/s audio for 22 min.


## Thumbnail rules (Ep 3, Tesh 1 Dec)
1. Movie-poster / Hollywood one-sheet look, not bold white "YouTube" text: Cinzel (Trajan-style) title in metallic gold, wide tracking; film grade, grain, thin letterbox.
2. Top: the real SIMULATIUM wordmark with a small "PRESENTS". Bottom: tagline in bold tracked caps above the title, a gold rule with a dot, a credit line below ("4.5 BILLION YEARS · ONE SURVIVOR"). Bold caps for the small lines, so they read on a phone.
3. Multi-era episodes: round gold-ringed medallions (~250 px on a 2560 canvas) on an arc, in time order, with clear space under "PRESENTS". At most one medallion may contain the hero. Crop each medallion tight on a recognisable subject.
4. Backgrounds are episode keyframes (no new credits). Scripts: an5/ep3/thumb/poster2.py, eras.py, medal.py (fonts from npm @fontsource/cinzel and cormorant-garamond, copied to thumb/fonts).
5. Ep 3 choice: lead A8b (arc over the meteor-storm forest), Test & Compare A3b (arc over the asteroid strike).


## Shorts loop rules (Ep 3, Tesh 1 Dec)
1. The last line ends on the bridging word that runs into the first line ("…and it all starts with" → "That flash?").
2. No pause at the seam: trim the narration to the end of the last word (no breath), start the first line at 0.0 s, and end the Short right after the last word.
3. Close the picture loop with a Veo end frame equal to the first keyframe.

## Era/location labels (Tesh, 1 Dec, after Ep 3)
Viewers need to know which era/place they're in. Frames stay language-neutral, so label with: (1) a big numeric date card at each section start (e.g. −700 000 000, plus the sim chip), and (2) the era name as a localized caption cue at each section start in every SRT (e.g. "[SNOWBALL EARTH]"), with chapters matching. Plan this at script stage.

## Ep 4 lessons (1 Dec 2026)
- 4K upload master: size the bitrate from the runtime so it lands ~330–380 MiB (under the 400 MiB chat limit / ~440 MiB rule). Ep 4: 3.6 Mb/s for 12:14 → 327.9 MiB.
- Veo: seated shots → "hands resting flat on his knees the whole time", waist-up (else shoes + pointing); "only white water vapour, no fire, no explosion" for steam.
- Keyframes: ask for a "completely blank glowing cyan screen, no digits"; restate the pyjamas on every edit/recompose prompt; eclipses can draw a halo over his head.
- Globes drift onto today's continents: check geography; hflip or re-roll.
- Shots share a line by usable (post-trim) seconds; add H3 alternate-angle cutaways where a line exceeds 1.8× its clips.
- Dubs: draft ja/fr/ar ~15% shorter than English; run dubdrift.py; jump check per channel.
