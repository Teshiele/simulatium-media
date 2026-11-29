"""Word-level cue times on the Ep 2 timeline: cue('cold_02', 'snap') -> seconds (start of that word)."""
import json, re, unicodedata
_B = '/home/claude/an5/ep2/'
_TL = {l['key']: l for s in json.load(open(_B + 'timeline.json'))['sections'] for l in s['lines']}
_L = {l['key']: l for l in json.load(open(_B + 'vo/lines.json'))}
_W = {t: json.load(open(_B + f'vo/takes/{t}_stt.json')) for t in 'AB'}
def _n(s): return ''.join(c for c in unicodedata.normalize('NFKD', s.lower()) if c.isalnum())
def words(key):
    l = _L[key]; a = _TL[key]['a']
    return [(w['text'], round(a + w['start'] - l['ta'], 3), round(a + w['end'] - l['ta'], 3))
            for w in _W[l['take']] if l['ta'] - 0.08 <= w['start'] < l['tb']]
def cue(key, word=None, nth=1):
    if word is None: return _TL[key]['a']
    for exact in (True, False):          # exact word first, then prefix (e.g. 'mid' -> 'mid-sentence')
        k = 0
        for t, s, e in words(key):
            if (_n(t) == _n(word)) if exact else _n(t).startswith(_n(word)):
                k += 1
                if k == nth: return s
    raise KeyError(f'{key}:{word}')
def line_end(key): return _TL[key]['a'] + _TL[key]['d']
if __name__ == '__main__':
    import sys
    for k in sys.argv[1:]: print(k, words(k))
