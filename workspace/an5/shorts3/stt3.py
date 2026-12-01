import requests, json, sys, re
from vo3 import VO
K = open('/home/claude/bbc/.key').read().strip()
for n in sys.argv[1].split(','):
    r = requests.post('https://api.elevenlabs.io/v1/speech-to-text', headers={'xi-api-key': K}, timeout=300,
                      files={'file': open(f'vo/{n}_t.wav', 'rb')}, data={'model_id': 'scribe_v1', 'language_code': 'en'})
    j = r.json(); w = [x for x in j['words'] if x['type'] == 'word']
    json.dump([{'text': x['text'], 'start': x['start'], 'end': x['end']} for x in w], open(f'vo/{n}_words.json', 'w'))
    want = re.sub(r'\[[^\]]*\]', '', ' '.join(VO[n])).lower(); got = j['text'].lower()
    import difflib; s = difflib.SequenceMatcher(None, re.sub(r'[^a-z ]', '', want).split(), re.sub(r'[^a-z ]', '', got).split()).ratio()
    print(n, 'sim', round(s, 3), 'end', round(w[-1]['end'], 2)); print('  ', j['text'])
