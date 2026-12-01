"""Ep 4 timeline: inside an era the narration keeps its take's own pacing; between eras there is a sim transition gap
(derez -> survival stamp + tier board in sim space -> rez into the next world)."""
import json
L = json.load(open('vo/lines.json'))
ORDER = ['cold','welcome','ice','afar','med','sub','pan','ecl','oxy','sea','last','end','today','outro']
SEC = lambda k: k.split('_')[0]
PRE = {s: 1.6 for s in ORDER}; PRE['cold'] = 1.2; PRE['welcome'] = 2.0; PRE['ice'] = 1.8; PRE['sub'] = 0.3; PRE['end'] = 2.0; PRE['today'] = 2.0; PRE['outro'] = 1.0
POST = {s: 4.2 for s in ORDER}   # era change: ~1 s derez + stamp/board + rez-in, overlapping PRE of the next era
POST.update({'cold': 3.0, 'welcome': 0.6, 'med': 0.6, 'sub': 4.2, 'oxy': 3.0, 'end': 3.0, 'today': 1.0, 'outro': 20.0})
EXTRA = {'ecl_03': 3.0, 'last_03': 1.2, 'last_04': 1.5, 'last_09': 1.5, 'end_04': 1.5, 'today_03': 0.8, 'pan_07': 0.8, 'oxy_06': 0.5, 'end_03': 1.0}   # air before these lines
out = []; t = 0.0
for s in ORDER:
    ls = [l for l in L if SEC(l['key']) == s]; a = t; t0 = ls[0]['ta']; shift = 0.0; lines = []
    for i, l in enumerate(ls):
        if i and ls[i-1]['take'] != l['take']: shift += 0.6
        shift += EXTRA.get(l['key'], 0.0)
        base = (l['ta'] - t0) if l['take'] == ls[0]['take'] else None
        if base is None:   # take changed inside a section: continue after previous line
            base = lines[-1]['a'] - a - PRE[s] + lines[-1]['d'] + 0.6 - shift
        lines.append(dict(key=l['key'], a=round(a + PRE[s] + base + shift, 3), d=l['dur']))
    end = lines[-1]['a'] + lines[-1]['d'] + POST[s]
    out.append(dict(sid=s, a=round(a, 3), dur=round(end - a, 3), lines=lines)); t = end
json.dump(dict(sections=out, total=round(t, 3)), open('timeline.json', 'w'), indent=1)
for s in out: print(f"{s['sid']:8s} {s['a']:7.1f} {s['dur']:6.1f}")
print('total', round(t, 1), f'= {int(t//60)}:{int(t%60):02d}')
