"""Transcribe every dub line and check nothing was clipped: overall similarity, and the first/last words present."""
import json, re, sys, requests, difflib, unicodedata, concurrent.futures as cf
K = open('/home/claude/bbc/.key').read().strip()
NUM = re.compile(r'\d')


def norm(t, lang):
    t = re.sub(r'\[[^\]]*\]', ' ', t).lower()
    t = ''.join(c if (unicodedata.category(c)[0] in 'LN' or c.isspace()) else ' ' for c in t)
    return list(t.replace(' ', '')) if lang == 'ja' else t.split()


def stt(l, lang):
    for _ in range(3):
        r = requests.post('https://api.elevenlabs.io/v1/speech-to-text', headers={'xi-api-key': K}, timeout=120,
                          files={'file': open(l['out'], 'rb')}, data={'model_id': 'scribe_v1', 'language_code': lang})
        if r.status_code == 200: return l, r.json().get('text', '')
    return l, ''


def check(lang):
    L = json.load(open(f'dub/{lang}/lines.json')); bad = []
    with cf.ThreadPoolExecutor(6) as ex:
        for l, t in ex.map(lambda l: stt(l, lang), L):
            a, b = norm(l['text'], lang), norm(t, lang)
            r = difflib.SequenceMatcher(None, a, b).ratio()
            n = 3 if lang == 'ja' else 1
            head = any(NUM.search(x) for x in a[:2] + b[:2]) or a[:n] == b[:n] or difflib.SequenceMatcher(None, a[:n * 2], b[:n * 3]).ratio() > 0.6
            tail = any(NUM.search(x) for x in a[-2:] + b[-2:]) or a[-n:] == b[-n:] or difflib.SequenceMatcher(None, a[-n * 2:], b[-n * 3:]).ratio() > 0.6
            if r < 0.7 or not head or not tail:
                bad.append((l['key'], round(r, 2), head, tail, ' '.join(a) if lang != 'ja' else ''.join(a), '|', ' '.join(b) if lang != 'ja' else ''.join(b)))
    print(lang, len(L), 'checked;', len(bad), 'flagged')
    for x in bad: print('  ', *x)
    return bad


if __name__ == '__main__':
    for lang in sys.argv[1].split(','): check(lang)
