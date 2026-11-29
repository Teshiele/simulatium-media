"""Score cues for Episode 1 via ElevenLabs music (composition plans). Key read from file, never printed."""
import requests, json, os, sys
K = open('/home/claude/bbc/.key').read().strip(); H = {'xi-api-key': K}
os.makedirs('mus', exist_ok=True)
G = ['cinematic orchestral documentary score', 'intimate', 'felt piano', 'soft strings', 'subtle synth pads', 'high production value', 'instrumental']
NG = ['vocals', 'choir words', 'drum kit', 'pop', 'EDM', 'lyrics']
def S(name, sec, pos, neg=()):
    return {'section_name': name, 'positive_local_styles': pos, 'negative_local_styles': list(neg), 'duration_ms': int(sec * 1000), 'lines': []}
CUES = {
 'm1': [  # promise + where + minutes  (68.2 -> 171.2 = 103 s)
   S('promise', 15, ['quiet celesta and glassy pads', 'curious', 'hushed']),
   S('the world', 33, ['broad warm strings swell', 'awe and wonder', 'slow', 'horns softly']),
   S('steppe', 15, ['gentle pulse', 'wide open', 'hopeful but cold']),
   S('noticed', 8, ['low cello drone', 'ominous', 'sparse']),
   S('minute three', 22, ['nervous pizzicato pulse', 'ticking', 'tension rising', 'icy high strings']),
   S('shelter', 10, ['tension releases', 'warm soft piano chord', 'relief']),
 ],
 'm2': [  # night (74 s)
   S('dusk', 10, ['dark low pads', 'cold', 'sparse piano notes']),
   S('fire attempts', 22, ['rhythmic muted strings ostinato', 'determined', 'building effort', 'playful frustration']),
   S('failure', 6, ['music drops away', 'single sad piano note']),
   S('survival tricks', 18, ['light inventive pizzicato', 'resourceful', 'gentle']),
   S('longest night', 8, ['very quiet', 'lonely solo cello', 'stars']),
   S('sunrise', 10, ['warm sunrise swell', 'hope', 'strings and horns rise']),
 ],
 'm3': [  # days + lion (122 s)
   S('trudge', 26, ['slow weary walking pulse', 'low strings', 'exhaustion', 'vast']),
   S('animals', 14, ['majestic rolling strings', 'wild animals', 'grand but frustrated']),
   S('carcass and marrow', 18, ['curious light texture', 'small victory', 'warm']),
   S('realisation', 9, ['sudden dread', 'low drones', 'heartbeat-like low pulse']),
   S('lion standoff', 30, ['tense suspense', 'deep sustained brass', 'trembling strings', 'slow build', 'very restrained']),
   S('relief', 8, ['release', 'warm chord', 'exhale']),
   S('stay with me', 17, ['warm intimate piano theme', 'gentle momentum', 'anticipation']),
 ],
 'm4': [  # tribe + wound (155 s)
   S('reach the smoke', 12, ['anticipation', 'hand drums very soft', 'mysterious']),
   S('first contact', 26, ['tense quiet', 'sparse plucked strings', 'uncertain']),
   S('offering', 14, ['tender', 'warm strings bloom', 'acceptance']),
   S('least useful', 25, ['light playful comedic pizzicato and woodwinds', 'charming']),
   S('the hunt', 10, ['urgent percussion-like low strings', 'danger']),
   S('fever', 12, ['sorrowful', 'slow cello']),
   S('idea and care', 24, ['hopeful building', 'determined', 'curious']),
   S('he lives', 8, ['warm emotional swell', 'friendship']),
   S('far away', 18, ['contemplative', 'wonder', 'gentle']),
   S('winter coming', 6, ['ominous low drone', 'darkening']),
 ],
 'm5': [  # years + twist + end + endscreen (152 s)
   S('storms', 14, ['dark wind-like strings', 'endurance', 'pulsing low']),
   S('together', 10, ['warm communal theme', 'tender']),
   S('the spear', 8, ['triumphant but restrained horns', 'pride']),
   S('lifespan', 22, ['thoughtful', 'gentle piano and strings', 'reflective']),
   S('final score', 14, ['building', 'confident', 'rising']),
   S('mystery', 6, ['mysterious shimmer', 'suspended']),
   S('generations', 20, ['slow epic build', 'many generations', 'majestic strings']),
   S('ancestor of everyone', 18, ['huge emotional awe-inspiring swell', 'full orchestra', 'goosebumps']),
   S('including you', 4, ['sudden quiet', 'single shimmering note']),
   S('next time', 14, ['eerie suspended stillness', 'clock-like delicate texture', 'mysterious']),
   S('end card', 22, ['warm reprise of the intimate piano theme', 'gentle resolve', 'fade to silence']),
 ],
}
for k, secs in CUES.items():
    f = f'mus/{k}.mp3'
    if os.path.exists(f) and '--force' not in sys.argv: continue
    plan = {'positive_global_styles': G, 'negative_global_styles': NG, 'sections': secs}
    r = requests.post('https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192', headers=H, json={'composition_plan': plan}, timeout=600)
    if r.status_code != 200 or not r.headers.get('content-type', '').startswith('audio'):
        print(k, r.status_code, r.text[:400]); continue
    open(f, 'wb').write(r.content); print(k, 'ok', len(r.content), sum(s['duration_ms'] for s in secs) / 1000)
