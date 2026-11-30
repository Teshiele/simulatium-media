"""Per-shot start frame: a master used directly (USE) or a new keyframe (nano_banana_pro with refs)."""
import json, shots
M = json.load(open('masters.json'))
USE = {'SN1':'W03b','SN3':'W03','CA1':'W04','CA4':'W04b','CA7':'C01','SI2':'W05','SI6':'C06','DE1':'W06','DE3':'C02','DE7':'C03',
       'CB2':'W07','CB3':'C04','CB5':'C05','CB9':'W07b','PE1':'W08','PE4':'C07','GD3':'W09','JU2':'C08','JU4':'W10','JU6':'C09',
       'CR2':'C10','CR3':'C11','CR7':'W12','AS1':'W12','AS12':'W12b','AS20':'C13','PA1':'W13','PA5':'C12','LU1':'W14','LU5':'D'}
def plan(secs):
    out = []
    for x in shots.S:
        if x[0].split('_')[0] not in secs or x[2] not in 'VH': continue
        sid = x[1]
        if sid in USE: out.append((sid, 'USE', M.get(USE[sid]))); continue
        refs = [M[r] for r in x[4] if r in M and isinstance(M[r], int)]
        p = (shots.HERO + ' ' if 'h' in x[4] or 'c' in x[4] else '') + x[5]
        out.append((sid, refs, p))
    return out
if __name__ == '__main__':
    import sys
    for r in plan(sys.argv[1:]): print(r[0], r[1], '' if r[1] == 'USE' else r[2][:2000])
