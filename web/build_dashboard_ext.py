import json, html
def load(p):
    try: return json.load(open(p))
    except Exception as e: return {'unavailable': str(e)}
phase=load('results/phase_1m.json')
extv=load('results/ext_verification.json')
red=load('results/ext_benchmark_reduced.json')
ada=load('results/ext_benchmark_adaptive.json')
per=load('results/ext_benchmark_persistent.json')
cen=load('results/ext_expansion_census.json')
def summ(b):
    if not isinstance(b,dict): return html.escape(str(b))
    rows=[]
    for op,v in b.items():
        if isinstance(v,dict) and 'counts' in v: rows.append(f"{op}: counts {v['counts']}, periods {v.get('periods')}")
    return html.escape(' | '.join(rows))
ext_pass = f"{sum(1 for c in extv if c.get('pass'))}/{len(extv)}" if isinstance(extv,list) else '?'
modules=[
 ("Representation Families","Weak compositions C(n+k-1,k-1). Verified: n=5,k=3 gives 21 ordered representations; unordered patterns (5,0,0):3, (4,1,0):6, (3,2,0):6, (3,1,1):3, (2,2,1):3. Grouped-unity display distinguishes grouping separators from subtraction."),
 ("Recursive integer embedding","Any integer component can expand into unity groups, signed groups, equivalent fractions, nested expressions or algebraic representations, with grouping boundaries and ancestry retained. A zero-valued expression is not an empty expression."),
 ("Fractional expansion", f"Expansion census 1..10000: {cen.get('period3_recurrences')} period-three recurrences, max transient {cen.get('max_transient')} at multiplier {cen.get('max_transient_k')}, only k=1 trajectory-equal to baseline 1/2. Terminal ordered cycle (1,2) → (4,1) → (2,4) → (1,2)."),
 ("Fractional decomposition","Recursive numerator-unit decomposition J(a/b)=4a/T(b); discrepancy R(a,b)=(4a-T(a))/T(b), zero exactly when a is -1, 0 or 1 under mirrored dynamics (verified). Cycle decomposition counts reproduced for all three Sec. 18 cycles."),
 ("Temporal offsets","1/(2^m) expansion gives exact offset instruments: quotient cycles 1,1,1 (m mod 3 = 0); 4,1/2,1/2 (m mod 3 = 1); 2,2,1/4 (m mod 3 = 2), each with product 1 over the cycle (verified)."),
 ("Coupling and feedback", f"Reduced rational feedback over the 25-value set S, 625 pairs per operation — reproduced exactly. {summ(red)}"),
 ("Persistent constituent graphs", f"Persistent atom coupling over 1089 representation pairs — reproduced exactly. {summ(per)} | Adaptive mode: {summ(ada)}"),
 ("Factor Families","Distinct membership, multiplicity, sign, unity, zero as separate state; rational valuations v_p(a/b)=v_p(a)-v_p(b); common factors retained in the raw ledger. Every percentage discloses its denominator."),
 ("Loop Families","Exact stored-state recurrence; transient, minimal period, ordered cycle, canonical rotation, net/gross volumes and displacement recorded. Long-period library: periods 114, 158, 96 reproduced with cycle entries and volumes."),
 ("Displacement","State, factor, expression, relational, decomposition, expansion and coupling displacement ledgers kept separate. Identity-recovery displacement (new observable from the thread): 7/14 → 22/7 → 11/22 → 34/11 → 17/34 → 52/17 → 26/52, value 1/2 recovered at clicks 0, 2, 4, 6."),
 ("Golden Ratio arithmetic", "Z[phi] exact pairs. G cycle period 8 verified: states, norms -1,4,1,64,16,4,1,-4, displacement norms 5,1,41,16,4,1,-5,-1. Coupling events (5,8) K=(0,20), (2,3) K=(5,0); K_total = 5+20phi, norm -275. H(L(x))=L(G(x)) verified. AMENDED 2026-12-20: the spec's original 4/8 occupancy figures were the author's counting errors (corrected in the thread at Muse's query). Verified values: state absolute-norm FF2 5/8, state algebraic-unit 3/8, coordinate-union FF2 7/8, coordinate-intersection FF2 5/8; displacement FF2 2/8, FF5 2/8, FF41 1/8, algebraic-unit 3/8. Also verified: 2 divides N(a,b) exactly when both coordinates are even, and v2(N) = 2*min(v2(a), v2(b))."),
 ("Eisenstein arithmetic","I = N_E(A-C, B-C) with N_E(u,v)=u^2-uv+v^2 (verified identity); compared against the Golden form N_G(u,v)=u^2-uv-v^2; exact difference 2v^2 (verified)."),
 ("Relational matrices","Identity, addition, subtraction and Fibonacci reference matrices; M_phi^n = [[F(n+1),F(n)],[F(n),F(n-1)]] verified for n up to 24. Matrix recurrence tracked separately from constituent recurrence."),
 ("Comparative constant observations","Loop-volume expansion of 1/2 by 7: 7/14 → 22/7 = 3 + 1/7 in one transformation. Recorded as an observation only; no claim of an intrinsic Collatz-pi connection. Comparison constants (pi, phi, sqrt(2), user-defined) are selectable controls in the engine configuration."),
 ("Experiment verification", f"Extension verification suite: {ext_pass} checks passed (results/ext_verification.json). Classification per Sec. 37 is attached to every result. Reference package: rcd_reference_transfer.zip, all SHA-256 hashes verified; reference scripts rcd_now, expansion, persist, rcd_desc outputs match their verified files exactly; phase_ledger.py could not be run — it references a file (/tmp/phase.py) not included in the package."),
]
sections="".join(f"<details><summary>{html.escape(t)}</summary><p>{b}</p></details>" for t,b in modules)
page=open('web/rcd.html').read()
marker='<p><a href="/">← Back to Our Work</a></p>'
ext=f"<h2>Extension — Master Research Transfer (2026-12-20)</h2>{sections}"
page=page.replace(marker, ext+marker)
open('web/rcd.html','w').write(page)
print('dashboard extended, bytes', len(page))
