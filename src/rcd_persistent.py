"""Sec 19 persistent constituent coupling."""
from rcd_ext import H_raw
from collections import Counter

def step(state, mode):
    X,Y,A,B,C = state
    Xn=H_raw(X); Yn=H_raw(Y)
    if mode is None: return (Xn,Yn,A,B,C)
    if mode=='add': return (Xn,Yn,A,B,C+A)
    if mode=='sub': return (Xn,Yn,A,-B,A-C)
    raise ValueError(mode)

def run(rep1, rep2, mode, max_steps=300):
    a,b=rep1; c,d=rep2
    state=((1,b),(1,d),a,c,0)
    seen={state:0}
    cur=state
    for t in range(1,max_steps+1):
        cur=step(cur,mode)
        if cur in seen:
            return ('resolved', seen[cur], t-seen[cur])
        seen[cur]=t
    return ('unresolved',None,None)

def benchmark():
    reps=[(a,b) for a in range(-5,6) for b in range(1,4)]
    assert len(reps)==33
    out={}
    for mode in [None,'add','sub']:
        counts=Counter(); periods=Counter()
        for r1 in reps:
            for r2 in reps:
                s,tr,per=run(r1,r2,mode)
                counts[s]+=1
                if s=='resolved': periods[per]+=1
        out[str(mode)]={'counts':dict(counts),'periods':dict(periods)}
        print(mode, dict(counts), dict(periods))
    return out

if __name__=='__main__':
    import json
    out=benchmark()
    json.dump(out, open('results/ext_benchmark_persistent.json','w'), indent=1)
