"""Per-shot start frame: a master used directly (USE), a reused Ep 3/Ep 4 clip (R), or a new nano_banana_pro keyframe."""
import json, shots4 as sh
M = json.load(open('masters.json'))
USE = {'CO1':'W06','IC1':'W01','AF1':'W02','ME1':'W03','PA1':'W04','EC1':'W05','SE1':'W07','LA2':'W08','LA5':'W08b','EN2':'W09','EN5':'W10'}
REUSE = {'CO7':'PA1','CO8':'EC3','CO9':'EN5','LA6':'ep3:AR5'}
def plan():
    out=[]
    for x in sh.S:
        sid=x[1]
        if x[2] not in 'VH' : continue
        if sid in REUSE: continue
        if sid in USE: out.append((sid,'USE',M[USE[sid]])); continue
        refs=[M[r] for r in x[4] if r in M]
        p=(sh.HERO+' ' if 'h' in x[4] else '')+x[5]
        out.append((sid,refs,p))
    return out
if __name__=='__main__':
    P=plan(); new=[p for p in P if p[1]!='USE']
    print(len(P),'start frames,',len(new),'new keyframes')
    json.dump(new,open('kf_todo.json','w'))
