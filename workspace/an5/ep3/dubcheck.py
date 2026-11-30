"""Placement report for a dub: lines pushed later than the English start, and lines running past their section end."""
import json, sys
TL = json.load(open('timeline.json'))
for lang in sys.argv[1].split(','):
    DL = {d['key']: d for d in json.load(open(f'dub/{lang}/lines.json'))}; issues = []
    for s in TL['sections']:
        prev = -1; end = s['a'] + s['dur']
        for l in s['lines']:
            a = max(l['a'], prev + 0.2); prev = a + DL[l['key']]['dur']
            if a - l['a'] > 0.3: issues.append((l['key'], 'late', round(a - l['a'], 2)))
        en_last = s['lines'][-1]; en_end = en_last['a'] + en_last['d']
        if prev - en_end > 0.4: issues.append((s['sid'], 'section end over', round(prev - en_end, 2)))
    t = [d['tempo'] for d in DL.values()]
    print(lang, 'tempo>1:', sum(x > 1 for x in t), 'max', max(t), '|', issues)
