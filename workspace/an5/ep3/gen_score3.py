"""Ep 3 score cues (ElevenLabs music, composition plans), section lengths taken from timeline.json so phrases end on the
era transitions. Key read from file, never printed. Usage: python3 gen_score3.py [cue ...] [--force]"""
import requests, json, os, sys
K = open('/home/claude/bbc/.key').read().strip(); H = {'xi-api-key': K}
TL = {s['sid']: s for s in json.load(open('timeline.json'))['sections']}
G = ['cinematic nature documentary score', 'epic and emotional', 'orchestral strings', 'felt piano', 'subtle synth pulse', 'high production value', 'instrumental']
NG = ['vocals', 'lyrics', 'pop', 'EDM', 'drum kit', 'choir words']
def S(name, sec, pos): return {'section_name': name, 'positive_local_styles': pos, 'negative_local_styles': [], 'duration_ms': int(sec * 1000), 'lines': []}
d = lambda s: TL[s]['dur']
CUES = {
 'm1': [S('waking in hell', 14, ['dark rumbling low drone', 'distant thunder-like timpani', 'dread']),
        S('the moon', 12, ['awe', 'vast slow string swell', 'otherworldly']),
        S('nine seconds', 8, ['ticking pulse', 'urgent rising tension']),
        S('every era', 14, ['epic promise', 'building strings and brass', 'momentum']),
        S('worse than this', d('cold') - 48, ['ominous', 'sudden drop to a low held note', 'cut to silence at the end'])],
 'm2': [S('welcome', 22, ['signature theme', 'bright pulsing synth arpeggio over strings', 'curious and confident', 'driving']),
        S('real science', 14, ['warm', 'trustworthy', 'clear piano motif over pulse']),
        S('the board', d('welcome') - 36, ['playful anticipation', 'light pizzicato', 'question hanging'])],
 'm3': [S('the first ocean', 20, ['mysterious', 'deep and primordial', 'low strings and rumble']),
        S('like venus', d('had') - 20, ['tension', 'heat shimmer textures', 'ends on an unresolved chord'])],
 'm4': [S('orange sky', 30, ['wonder', 'delicate celesta and harp', 'gentle and alien']),
        S('alive', 14, ['tender awe', 'warm strings']),
        S('first breath', 22, ['unsettling calm', 'soft but wrong', 'slowing heartbeat pulse', 'fading']),
        S('the oxygen makers', d('arc') - 66, ['hopeful rise turning ominous', 'building', 'ends on a cold icy shimmer'])],
}

def F(sid, parts):
    """parts: (name, fraction, styles); the last section takes the remainder so the cue ends exactly on the transition."""
    tot = d(sid); out = []; used = 0
    for i, (n, fr, st) in enumerate(parts):
        sec = tot - used if i == len(parts) - 1 else round(tot * fr, 1); used += sec; out.append(S(n, sec, st))
    return out
CUES.update({
 'm5': F('snow', [('white planet', .35, ['vast cold emptiness', 'glassy high strings', 'icy shimmer', 'awe']),
                  ('minus fifty', .35, ['bleak', 'wind-like sustained tones', 'slow heartbeat']),
                  ('the volcano', .30, ['warmth returns', 'rising hopeful swell', 'thaw', 'ends on a bright resolving chord'])]),
 'm6': F('cam', [('the explosion of life', .40, ['wonder', 'playful marimba and harp over strings', 'teeming and alive']),
                 ('first predators', .30, ['sneaky tension', 'low pizzicato', 'menace under the beauty']),
                 ('thin air', .30, ['breathless', 'thinning texture', 'fragile solo piano', 'fades out'])]),
 'm7': F('sil', [('tiny green stems', .55, ['delicate hope', 'solo piano and soft strings', 'gentle']),
                 ('nothing to eat', .45, ['quiet loneliness', 'sparse', 'slow descending motif', 'fades'])]),
 'm8': F('dev', [('first forests', .35, ['majestic', 'rising strings and horns', 'golden light']),
                 ('the fish that walked', .25, ['tender curiosity', 'warm woodwinds', 'heartfelt']),
                 ('dunkleosteus', .40, ['dark menace', 'low brass and pounding taiko-like percussion', 'danger', 'ends abruptly on a hit'])]),
 'm9': F('carb', [('electric air', .50, ['euphoric', 'shimmering arpeggios', 'big lush strings', 'flying']),
                  ('firestorm', .35, ['sudden danger', 'urgent ostinato', 'roaring brass']),
                  ('coal', .15, ['reflective', 'soft piano', 'fades'])]),
 'm10': F('perm', [('dry heat', .40, ['arid', 'sparse plucked strings and low drone', 'heat haze']),
                   ('the sabre-tooth', .40, ['stalking tension', 'slow low pulse', 'held breath']),
                   ('the volcanoes wake', .20, ['ominous build', 'rumbling low end', 'ends on a dark swell'])]),
 'm11': F('dying', [('the great dying', .45, ['grief', 'slow mournful strings', 'requiem-like without voices']),
                    ('hot sea', .25, ['oppressive', 'still', 'heavy drone']),
                    ('recovery', .15, ['fragile hope', 'single rising piano line']),
                    ('something is coming', .15, ['whispered dread', 'ticking pulse', 'unresolved', 'cut to silence'])]),
 'm12': F('jur', [('giants', .55, ['epic wonder', 'soaring full orchestra', 'majestic horns', 'adventure']),
                  ('the hunter', .45, ['suspense', 'heavy slow footsteps-like percussion', 'tense strings'])]),
 'm13': F('cret', [('first flowers', .55, ['romantic', 'lush and colourful strings', 'gentle']),
                   ('tyrannosaurus', .45, ['primal danger', 'deep brass and drums', 'heart-pounding'])]),
 'm14': F('ast', [('a quiet morning', .18, ['peaceful', 'warm pastoral strings', 'birdsong-like flute']),
                  ('the bright point', .17, ['creeping unease', 'sustained high note', 'slowly rising']),
                  ('impact', .15, ['massive', 'low boom-like orchestral hit then rumbling', 'awe and fear']),
                  ('the beautiful sky', .22, ['heartbreaking beauty', 'emotional strings and piano', 'transcendent']),
                  ('fire', .13, ['urgent chaos', 'racing strings', 'pounding percussion']),
                  ('the dark', .15, ['aftermath', 'hollow', 'then a tiny warm hopeful motif at the end'])]),
 'm15': F('pal', [('hot jungle', .55, ['lush humid', 'exotic percussion', 'warm and alive']),
                  ('titanoboa', .45, ['slithering menace', 'low cello glissandi', 'tension', 'ends on a sting'])]),
 'm16': F('lucy', [('dinkinesh', .50, ['deeply emotional', 'warm strings and solo cello', 'tender wonder', 'family']),
                   ('night', .50, ['quiet danger', 'night textures', 'protective warmth', 'fades'])]),
 'm17': F('ice', [('cold again', .25, ['cold', 'sparse', 'wind-like pads']),
                  ('your people', .75, ['triumphant warmth', 'full emotional orchestra', 'swelling strings and horns', 'the summit of the journey'])]),
 'm18': F('today', [('home', .45, ['warm intimate', 'soft piano and strings', 'gentle smile']),
                    ('the fish in your arm', .35, ['wonder', 'building emotional strings']),
                    ('your guess', .20, ['playful', 'light and curious'])]),
 'm20': [S('end screen', 20, ['light and warm', 'soft felt piano carrying the signature theme', 'gentle pads and quiet strings', 'calm and satisfied', 'slow tempo', 'fades out gently at the end'])],   # Tesh 30 Nov: light music under the credits
 'm19': F('outro', [('the future', .30, ['mysterious', 'forward-moving pulse', 'intrigue']),
                    ('the last era', .12, ['ominous hint', 'single low note']),
                    ('end screen', .58, ['signature theme reprise', 'warm and confident', 'gentle pulse', 'fades out at the end'])]),
})
want = [a for a in sys.argv[1:] if not a.startswith('--')] or list(CUES)
for k in want:
    f = f'mus/{k}.mp3'
    if os.path.exists(f) and '--force' not in sys.argv: continue
    plan = {'positive_global_styles': G, 'negative_global_styles': NG, 'sections': CUES[k]}
    r = requests.post('https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192', headers=H, json={'composition_plan': plan}, timeout=900)
    if r.status_code != 200 or not r.headers.get('content-type', '').startswith('audio'): print(k, r.status_code, r.text[:300]); continue
    open(f, 'wb').write(r.content); print(k, 'ok', round(sum(s['duration_ms'] for s in CUES[k]) / 1000, 1), flush=True)
