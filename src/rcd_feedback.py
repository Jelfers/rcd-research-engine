"""Sec 17 rational feedback benchmarks + Sec 19 persistent coupling.
Interpretation A (to be verified against reported tables):
 state = ordered pair of reduced Fractions (x, y).
 Right feedback BEFORE transformation: y_fb = x op y (or y if off), then
 reduced mode: next = (H(x), H(y_fb)), H(x)=Fraction(T_mirror(num), T_mirror(den)) with T_mirror
   mirrored for negatives, zero fixed, denominator transformed by ordinary positive T (den>0 in S,
   but after feedback denominators can be any nonzero int; use T_any on signed denominator? 
   NOTE: H as stated uses T on numerator and denominator as integers; denominator of a Fraction
   is always positive in canonical form, so T_pos applies there. Numerator uses mirrored signed T.)
 adaptive mode: next via Sec 16 adaptive_step(x, y, op).
 Recurrence: exact ordered-state repeat; transient = first index of cycle entry; period = cycle length.
 Classification: resolved (cycle found within step limit and bit limit), step_limit, bit_limit, undefined.
 Bit limit: any numerator/denominator with bit_length > 2048.
"""
from fractions import Fraction
from collections import Counter
from rcd_ext import T_any, lcm

def H_frac(x):
    x=Fraction(x)
    return Fraction(T_any(x.numerator), T_any(x.denominator))

def apply_op(x,y,op):
    if op is None: return y
    if op=='add': return x+y
    if op=='sub': return x-y
    if op=='mul': return x*y
    if op=='div':
        if y==0: return None
        return x/y
    raise ValueError(op)

def bits_ok(state, limit=2048):
    for v in state:
        v=Fraction(v)
        if v.numerator.bit_length()>limit or v.denominator.bit_length()>limit: return False
    return True

def run_reduced_pair(x,y,op,max_steps=300,bit_limit=2048):
    state=(Fraction(x),Fraction(y))
    seen={state:0}; seq=[state]
    for t in range(1,max_steps+1):
        cx,cy=seq[-1]
        yfb=apply_op(cx,cy,op)
        if yfb is None: return ('undefined',None,None,seq)
        nxt=(H_frac(cx), H_frac(yfb))
        if not bits_ok(nxt,bit_limit): return ('bit_limit',None,None,seq)
        if nxt in seen:
            return ('resolved', seen[nxt], t-seen[nxt], seq)
        seen[nxt]=t; seq.append(nxt)
    return ('step_limit',None,None,seq)

def run_adaptive_pair(x,y,op,max_steps=300,bit_limit=2048):
    from rcd_ext import adaptive_step
    state=(Fraction(x),Fraction(y))
    seen={state:0}; seq=[state]
    for t in range(1,max_steps+1):
        cx,cy=seq[-1]
        r=adaptive_step(cx,cy,op)
        if r is None: return ('undefined',None,None,seq)
        nxt=(r[0],r[1])
        if not bits_ok(nxt,bit_limit): return ('bit_limit',None,None,seq)
        if nxt in seen:
            return ('resolved', seen[nxt], t-seen[nxt], seq)
        seen[nxt]=t; seq.append(nxt)
    return ('step_limit',None,None,seq)

def S_values():
    vals=set()
    for a in range(-5,6):
        for b in range(1,4):
            vals.add(Fraction(a,b))
    return sorted(vals)

def benchmark(runner):
    S=S_values()
    assert len(S)==25, len(S)
    out={}
    for op in [None,'add','sub','mul','div']:
        counts=Counter(); periods=Counter(); details={}
        for x in S:
            for y in S:
                status,trans,per,seq=runner(x,y,op)
                counts[status]+=1
                if status=='resolved': periods[per]+=1
                details[f"{x}|{y}"]={'status':status,'transient':trans,'period':per}
        out[str(op)]={'counts':dict(counts),'periods':{str(k):v for k,v in sorted(periods.items())},'details':details}
    return out

if __name__=='__main__':
    import json,sys
    mode=sys.argv[1] if len(sys.argv)>1 else 'reduced'
    runner=run_reduced_pair if mode=='reduced' else run_adaptive_pair
    out=benchmark(runner)
    for op,v in out.items():
        print(op, v['counts'], v['periods'])
    json.dump(out, open(f'results/ext_benchmark_{mode}.json','w'), indent=1)
