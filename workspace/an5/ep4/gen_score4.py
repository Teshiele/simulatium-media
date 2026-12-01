"""Ep 4 score cues (ElevenLabs music, composition plans). Section lengths from timeline.json so phrases end on the era
transitions; 'sub' is folded into the med cue (no transition between them). Key read from file, never printed.
Usage: python3 gen_score4.py [cue ...] [--force]"""
import requests, json, os, sys
from concurrent.futures import ThreadPoolExecutor
os.chdir('/home/claude/an5/ep4'); os.makedirs('mus', exist_ok=True)
K = open('/home/claude/bbc/.key').read().strip(); H = {'xi-api-key': K}
TL = {s['sid']: s for s in json.load(open('timeline.json'))['sections']}
G = ['cinematic nature documentary score', 'epic and emotional', 'orchestral strings', 'felt piano', 'subtle synth pulse', 'high production value', 'instrumental']
NG = ['vocals', 'lyrics', 'pop', 'EDM', 'drum kit', 'choir words']
def S(name, sec, pos): return {'section_name': name, 'positive_local_styles': pos, 'negative_local_styles': [], 'duration_ms': int(sec * 1000), 'lines': []}
def d(s): return TL[s]['dur'] + (TL['sub']['dur'] if s == 'med' else 0.0)
def F(sid, parts):
    tot = d(sid); out = []; used = 0
    for i, (n, fr, st) in enumerate(parts):
        sec = round(tot - used, 1) if i == len(parts) - 1 else round(tot * fr, 1); used += sec; out.append(S(n, sec, st))
    return out
CUES = {
 'm1': F('cold', [('white-gold sky', .30, ['eerie stillness', 'high glassy strings', 'blinding heat', 'awe and unease']),
                  ('familiar air', .25, ['recognition', 'echo of a previous theme on felt piano', 'mysterious']),
                  ('into the future', .30, ['epic promise', 'building strings and brass', 'forward momentum', 'ticking pulse']),
                  ('the last era', .15, ['ominous', 'sudden drop to a low held note', 'cut to near silence at the end'])]),
 'm2': F('welcome', [('welcome', .40, ['signature theme', 'bright pulsing synth arpeggio over strings', 'curious and confident', 'driving']),
                     ('real science', .25, ['warm', 'trustworthy', 'clear piano motif over pulse']),
                     ('the life icons', .15, ['delicate', 'twinkling celesta', 'fragile']),
                     ('your guess', .20, ['playful anticipation', 'light pizzicato', 'question hanging'])]),
 'm3': F('ice', [('almost home', .35, ['gentle familiarity', 'soft strings and warm horn', 'night sky wonder']),
                 ('drifting stars', .20, ['twinkling', 'slow celesta and harp', 'awe']),
                 ('the cold returns', .45, ['bleak', 'icy shimmer', 'wind-like sustained tones', 'slow heartbeat', 'ends on a cold unresolved chord'])]),
 'm4': F('afar', [('the rift', .40, ['raw power', 'deep taiko-like low percussion', 'rumbling low strings', 'tectonic']),
                  ('a new ocean', .30, ['majestic', 'soaring strings', 'birth of something vast']),
                  ('no water to drink', .30, ['dry heat', 'sparse plucked strings over a drone', 'irony', 'fades out'])]),
 'm5': F('med', [('a sea squeezed shut', .40, ['grand', 'slow rising brass', 'continents moving', 'sweeping']),
                 ('the kind valley', .35, ['warm and gentle', 'pastoral strings and woodwinds', 'hopeful', 'sunlight']),
                 ('last gentle earth', .25, ['wistful', 'tender felt piano', 'bittersweet', 'brief playful lift then a hint of heat to come'])]),
 'm6': F('pan', [('the supercontinent', .30, ['massive', 'dark low brass', 'slow grave build', 'scale']),
                 ('furnace', .40, ['relentless heat', 'pulsing ostinato', 'rising tension', 'storm']),
                 ('hours', .15, ['suffocating', 'thin high drone', 'held breath']),
                 ('the margins', .15, ['resolve', 'small hopeful motif against the darkness', 'fades'])]),
 'm7': F('ecl', [('a brighter sun', .25, ['strange calm', 'hazy bronze warmth', 'slow strings']),
                 ('the ring of fire', .30, ['awe', 'shimmering harp and celesta', 'otherworldly beauty', 'vast swell']),
                 ('starving trees', .45, ['melancholy', 'sparse piano', 'dry wind textures', 'slow decline', 'fades'])]),
 'm8': F('oxy', [('where we started', .25, ['eerie recognition', 'glassy high strings', 'white-gold glare']),
                 ('the oxygen runs out', .45, ['grave', 'slow descending string line', 'thinning texture', 'heavy']),
                 ('everything bigger than a microbe', .30, ['grief', 'solo cello', 'quiet', 'ends on an ominous low swell'])]),
 'm9': F('sea', [('the oceans rise as steam', .40, ['dread', 'roiling low brass and timpani', 'storm']),
                 ('runaway', .35, ['intense', 'accelerating ostinato', 'overwhelming', 'peak']),
                 ('four billion years of ocean', .25, ['sorrow', 'sudden thinning to strings alone', 'fades to silence'])]),
 'm10': F('last', [('scorched desert', .20, ['bleak', 'hollow wind drone', 'empty']),
                   ('someone', .20, ['hushed wonder', 'tiny glowing celesta motif', 'intimate', 'delicate']),
                   ('descended from us', .40, ['deeply emotional', 'heartfelt strings swelling slowly', 'felt piano theme', 'tears']),
                   ('the last life', .20, ['tender farewell', 'solo piano', 'fading to silence'])]),
 'm11': F('end', [('the planet alone', .20, ['vast cosmic emptiness', 'quiet pads', 'distant']),
                  ('andromeda', .40, ['cosmic majesty', 'slow galactic swell', 'mysterious', 'coin-flip tension']),
                  ('the red giant', .40, ['overwhelming', 'massive dark orchestral build', 'deep brass', 'ends on a final impact then silence'])]),
 'm12': F('today', [('every icon green', .25, ['relief', 'warm sunrise strings', 'home']),
                    ('earth in a day', .35, ['playful curiosity', 'ticking clock pizzicato', 'light']),
                    ('the best part', .40, ['uplifting', 'triumphant signature theme', 'full warm orchestra', 'joyful'])]),
 'm13': F('outro', [('next time', .45, ['curious tease', 'signature synth arpeggio returns', 'question']),
                    ('simulation complete', .55, ['resolution', 'calm power-down', 'soft final chord'])]),
 'm20': [S('end screen', 20, ['light and warm', 'soft felt piano carrying the signature theme', 'gentle pads and quiet strings', 'calm and satisfied', 'slow tempo', 'fades out gently at the end'])],
}
def gen(k):
    f = f'mus/{k}.mp3'
    if os.path.exists(f) and '--force' not in sys.argv: return
    plan = {'positive_global_styles': G, 'negative_global_styles': NG, 'sections': CUES[k]}
    for _ in range(2):
        r = requests.post('https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192', headers=H, json={'composition_plan': plan}, timeout=900)
        if r.status_code == 200 and r.headers.get('content-type', '').startswith('audio'):
            open(f, 'wb').write(r.content); print(k, 'ok', round(sum(s['duration_ms'] for s in CUES[k]) / 1000, 1), flush=True); return
        print(k, r.status_code, r.text[:200], flush=True)
if __name__ == '__main__':
    want = [a for a in sys.argv[1:] if not a.startswith('--')] or list(CUES)
    with ThreadPoolExecutor(4) as ex: list(ex.map(gen, want))
