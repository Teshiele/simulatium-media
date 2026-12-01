"""Per-section drift of a dub: place lines like build4 (max(EN start, prev end + 0.2)), report where a line ends
after the section's slack (next section start - 2.5 s, where the derez begins) or overruns the next line by > 0.6 s."""
import json, sys
TL = json.load(open('timeline.json'))
secs = TL['sections']
for lg in sys.argv[1:]:
    D = {d['key']: d for d in json.load(open(f'dub/{lg}/lines.json'))}
    bad = []
    for i, s in enumerate(secs):
        nxt = secs[i + 1]['a'] if i + 1 < len(secs) else TL['total']
        if s['sid'] == 'med': nxt = secs[i + 2]['a']   # sub is merged into med
        pe = -1
        for j, l in enumerate(s['lines']):
            a = max(l['a'], pe + 0.2); pe = a + D[l['key']]['dur']; lag = a - l['a']
            if lag > 0.6: bad.append((l['key'], round(lag, 2)))
        lim = max(nxt - 2.5, s['lines'][-1]['a'] + s['lines'][-1]['d'] + 0.3)
        if s['sid'] != 'sub' and pe > lim: bad.append((s['sid'] + '_END', round(pe - lim, 2)))
    print(lg, bad)
