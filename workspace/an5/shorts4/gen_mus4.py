"""Short score cues: Hollywood-trailer style, ElevenLabs music with section plans. Key never printed."""
import requests, os, sys
K = open('/home/claude/bbc/.key').read().strip(); H = {'xi-api-key': K}
G = ['epic Hollywood film trailer score', 'cinematic orchestral', 'deep braams and low brass', 'taiko and orchestral percussion hits', 'tense strings ostinato', 'sub-bass swells', 'high production value', 'instrumental']
NG = ['vocals', 'lyrics', 'pop', 'EDM', 'drum kit', 'choir words', 'happy']
def S(n, s, p): return {'section_name': n, 'positive_local_styles': p, 'negative_local_styles': [], 'duration_ms': int(s * 1000), 'lines': []}
CUES = {
 'pangaea': [S('hours', 5, ['sudden massive braam hit', 'heat-shimmer drone', 'ominous']), S('supercontinent', 9, ['vast awe', 'rising strings', 'deep sub swell', 'building']),
             S('furnace', 10, ['relentless pounding percussion', 'huge brass', 'tense ostinato', 'urgent']), S('nothing cools you', 7, ['sudden drop to low drone', 'slow heartbeat', 'dread', 'unresolved'])],
 'oxygen': [S('last breath', 4, ['single deep braam', 'breathless tension', 'thin high strings']), S('bright sun', 7, ['shimmering bright high strings', 'rising tension', 'pulse']),
            S('dying world', 9, ['mournful low brass', 'pounding percussion', 'tragic strings', 'building']), S('heart stops', 9, ['sudden drop', 'slow heartbeat fading', 'suspended drone', 'unresolved'])],
 'family': [S('oceans gone', 6, ['desolate low drone', 'sparse piano notes', 'emptiness']), S('the pool', 7, ['gentle wonder', 'warm swelling strings', 'tender']),
            S('same code', 10, ['emotional rising strings', 'heartfelt swell', 'majestic horns', 'awe']), S('family', 10, ['tender emotional peak', 'soft resolve then hanging suspended chord', 'unresolved'])],
 'redgiant': [S('look up', 6, ['colossal braam hit', 'deep rumbling sub', 'awe and dread']), S('red giant', 6, ['massive swelling brass', 'rising strings', 'cosmic scale']),
              S('coin flip', 7, ['suspense', 'ticking pulse', 'tense strings', 'mysterious']), S('pulled in', 10, ['apocalyptic full orchestra climax then drop to low drone', 'slow heartbeat', 'unresolved'])],
}
for k in (sys.argv[1:] or list(CUES)):
    plan = {'positive_global_styles': G, 'negative_global_styles': NG, 'sections': CUES[k]}
    r = requests.post('https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192', headers=H, json={'composition_plan': plan}, timeout=900)
    if r.status_code != 200 or not r.headers.get('content-type', '').startswith('audio'): print(k, r.status_code, r.text[:300]); continue
    open(f'mus/{k}.mp3', 'wb').write(r.content); print(k, 'ok', flush=True)
