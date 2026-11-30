import json,re
VS=(" Keep the character exactly as in the start frame: same design, watch stays on his LEFT wrist. He never extends a single finger and never points;"
    " the soles of his feet never face the camera. Smooth cinematic camera, natural physics. No text.")
HS=" Smooth cinematic camera, natural motion, photoreal. No text."
def prompt(v):
    m=v['motion']
    m=re.sub(r',? ?(and |then )?(he )?(breaks apart|breaks|dissolves) into (glowing )?cyan pixels( that blow away| mid-run)?','',m)
    m=m.replace(' and .','.').replace(',.','.').strip()
    if not m.endswith('.'): m+='.'
    return m+(VS if v['model']=='V' else HS)
if __name__=='__main__':
    import sys
    p=json.load(open('clip_plan.json'))
    for k in sys.argv[1:]: print(k,p[k]['model'],p[k]['dur'],p[k]['kf'],'|',prompt(p[k]))
