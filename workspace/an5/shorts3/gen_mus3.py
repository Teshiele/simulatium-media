"""Short score cues: Hollywood-trailer style, ElevenLabs music with section plans. Key never printed."""
import requests, os, sys
K = open('/home/claude/bbc/.key').read().strip(); H = {'xi-api-key': K}
G = ['epic Hollywood film trailer score', 'cinematic orchestral', 'deep braams and low brass', 'taiko and orchestral percussion hits', 'tense strings ostinato', 'sub-bass swells', 'high production value', 'instrumental']
NG = ['vocals', 'lyrics', 'pop', 'EDM', 'drum kit', 'choir words', 'happy']
def S(n, s, p): return {'section_name': n, 'positive_local_styles': p, 'negative_local_styles': [], 'duration_ms': int(s * 1000), 'lines': []}
CUES = {
 'asteroid': [S('the flash', 5, ['sudden massive braam hit', 'ringing tension', 'ominous']), S('falling sky', 11, ['building ostinato', 'rising strings', 'pounding percussion', 'urgent']),
              S('firestorm', 9, ['full orchestra climax', 'huge brass', 'relentless percussion', 'apocalyptic']), S('one hour', 7, ['sudden drop to low drone', 'single deep heartbeat', 'dread', 'suspended'])],
 'snowball': [S('frozen', 7, ['icy glassy high strings', 'cold shimmer', 'vast emptiness', 'low pulse']), S('white planet', 8, ['awe', 'slowly swelling strings', 'deep sub swell']),
              S('the twist', 9, ['sudden tension', 'heartbeat-like low pulse', 'dissonant strings', 'breathless']), S('fade', 8, ['thinning out', 'slow heartbeat', 'fading icy shimmer', 'unresolved'])],
 'dunk': [S('the water', 6, ['eerie underwater drone', 'tense low strings', 'suspense']), S('first forests', 6, ['brief majestic swell', 'golden horns', 'wonder']),
          S('the monster', 10, ['menacing low brass', 'pounding percussion hits', 'menacing low string ostinato building', 'danger rising']), S('beneath', 10, ['suspense', 'low pulse', 'unresolved tension', 'single deep hit then silence'])],
 'titanoboa': [S('not a log', 6, ['humid jungle suspense', 'low tribal percussion', 'tension']), S('hot rainforest', 7, ['exotic percussion', 'heat', 'rising strings']),
               S('the snake', 10, ['epic reveal', 'huge brass', 'pounding taiko', 'awe and fear']), S('its home', 9, ['sinister', 'slow low pulse', 'creeping strings', 'unresolved'])],
}
for k in (sys.argv[1:] or list(CUES)):
    plan = {'positive_global_styles': G, 'negative_global_styles': NG, 'sections': CUES[k]}
    r = requests.post('https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192', headers=H, json={'composition_plan': plan}, timeout=900)
    if r.status_code != 200 or not r.headers.get('content-type', '').startswith('audio'): print(k, r.status_code, r.text[:300]); continue
    open(f'mus/{k}.mp3', 'wb').write(r.content); print(k, 'ok', flush=True)
