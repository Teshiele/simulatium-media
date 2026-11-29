"""Ep 2 timeline: narration keeps the takes' own pacing inside each section; extra beats only between sections."""
import json
L = json.load(open('vo/lines.json'))
SEC = lambda k: {'where': 'welcome', 'sub': 'year'}.get(k.split('_')[0], k.split('_')[0])
ORDER = ['cold', 'welcome', 'sec', 'min', 'hour', 'day', 'year', 'cost', 'restart', 'twist', 'outro']
PRE = {'cold': 0.8, 'welcome': 1.2, 'sec': 1.2, 'min': 1.2, 'hour': 1.0, 'day': 1.0, 'year': 1.2, 'cost': 1.2, 'restart': 1.0, 'twist': 1.2, 'outro': 0.6}
POST = {s: 0.7 for s in ORDER}; POST['cold'] = 1.0; POST['outro'] = 20.0   # calm end-screen zone
out = []; t = 0.0
for s in ORDER:
    ls = [l for l in L if SEC(l['key']) == s]; t0 = ls[0]['ta']; a = t
    lines = [dict(key=l['key'], a=round(a + PRE[s] + (l['ta'] - t0), 3), d=l['dur']) for l in ls]
    end = lines[-1]['a'] + lines[-1]['d'] + POST[s]
    out.append(dict(sid=s, a=round(a, 3), dur=round(end - a, 3), lines=lines)); t = end
json.dump(dict(sections=out, total=round(t, 3)), open('timeline.json', 'w'), indent=1)
for s in out: print(s['sid'], s['a'], s['dur'])
print('total', round(t, 1))
