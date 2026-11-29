"""Ep 2 score cues (ElevenLabs music, composition plans) laid to timeline.json. Key read from file, never printed."""
import requests, json, os, sys
K = open('/home/claude/bbc/.key').read().strip(); H = {'xi-api-key': K}
G = ['cinematic documentary score', 'modern', 'felt piano', 'strings', 'subtle synth pulse', 'high production value', 'instrumental']
NG = ['vocals', 'choir words', 'pop', 'EDM', 'lyrics', 'drum kit']
def S(name, sec, pos): return {'section_name': name, 'positive_local_styles': pos, 'negative_local_styles': [], 'duration_ms': int(sec * 1000), 'lines': []}
CUES = {
 'm1': [S('glass tips', 9, ['curious ticking clock texture', 'light pizzicato', 'anticipation']),
        S('snap', 6, ['everything stops', 'suspended high shimmering note', 'very sparse']),
        S('one minute to live', 14, ['ominous low drone', 'tension', 'heartbeat-like pulse']),
        S('welcome', 22, ['signature theme', 'bright pulsing synth arpeggio over strings', 'curious and confident', 'driving']),
        S('physics', 18, ['sparse', 'eerie', 'muted', 'darkness and silence']),
        S('cannot breathe', 26, ['rising tension', 'urgent heartbeat pulse', 'tremolo strings building']),
        S('the patch', 23, ['tension releases into wonder', 'warm strings bloom', 'mysterious undertone at the end'])],
 'm2': [S('frozen rain', 28, ['wonder', 'delicate glassy piano and celesta', 'gentle forward motion']),
        S('hummingbird and wave', 22, ['awe', 'broad strings swell', 'majestic']),
        S('lightning and airliner', 16, ['epic', 'grand and still', 'low brass']),
        S('the one thing', 8, ['ominous', 'sudden drop', 'low cello']),
        S('mischief', 24, ['playful light pizzicato and woodwinds', 'cheeky', 'fun']),
        S('alone', 28, ['lonely', 'soft piano', 'tender touch of hope then sadness'])],
 'm3': [S('hunger and sleep', 24, ['weary', 'slow pulse', 'warm but tired']),
        S('isolation', 18, ['eerie', 'unsettling', 'sparse high strings']),
        S('day forty', 16, ['ominous build', 'suspense']),
        S('the stranger', 24, ['tender romantic theme', 'warm strings and piano', 'gentle joy']),
        S('letting go', 10, ['heartbreaking', 'solo piano', 'quiet']),
        S('freedom montage', 28, ['hopeful journey', 'wide open', 'adventurous strings', 'momentum']),
        S('the fall', 18, ['tense', 'dark low strings', 'pain and struggle']),
        S('side effect', 16, ['dread', 'mysterious low drone', 'cliffhanger'])],
 'm4': [S('reflection', 12, ['unsettling reveal', 'dissonant shimmer']),
        S('the cost', 22, ['thoughtful', 'gentle ticking piano', 'reflective']),
        S('alone in time', 14, ['sad', 'sincere', 'soft strings']),
        S('going home', 12, ['tender', 'building emotion']),
        S('snap back', 14, ['emotional peak', 'warm swell then quiet', 'bittersweet']),
        S('real twins', 40, ['curious wonder', 'science discovery', 'light rhythmic pulse building']),
        S('already living in it', 28, ['warm uplifting resolution', 'full strings', 'awe']),
        S('next time', 6, ['mysterious', 'rain-like delicate texture', 'suspended']),
        S('end card', 20, ['calm warm reprise of the signature theme', 'gentle resolve', 'fade to silence'])],
}
for k, secs in CUES.items():
    f = f'mus/{k}.mp3'
    if os.path.exists(f) and '--force' not in sys.argv: continue
    plan = {'positive_global_styles': G, 'negative_global_styles': NG, 'sections': secs}
    r = requests.post('https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192', headers=H, json={'composition_plan': plan}, timeout=900)
    if r.status_code != 200 or not r.headers.get('content-type', '').startswith('audio'):
        print(k, r.status_code, r.text[:400]); continue
    open(f, 'wb').write(r.content); print(k, 'ok', sum(s['duration_ms'] for s in secs) / 1000, flush=True)
