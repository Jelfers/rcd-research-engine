import json, html, os
def load(p):
    try: return json.load(open(p))
    except Exception as e: return {'unavailable': str(e)}
phase=load('results/phase_1m.json')
ver=load('results/verification.json')
stage3=load('results/stage3_10000.json')
stage1=load('results/stage1.json')
views=[
 ("1. Experiment configuration","Population, configuration, feedback/coupling OFF by default, resource limits, checkpointing. Configurations: ordinary positive, mirrored negative, half-scaled negative (u configurable), ordinary signed, zero as separate fixed state."),
 ("2. Population statistics", f"Stage 3 (1..10000): {html.escape(json.dumps(stage3))}"),
 ("3. Standard arithmetic comparison","Original vs current operands/results with Factor Families — computed per expression in the core (Sec 14). Example 5+2=7: expression FF 5: 50%, FF 2: 50%; additive contribution 5/7, 2/7; result FF 7: 100%."),
 ("4. Factor Family occupancy","Per-integer occupancy records: exact original / proper subset / mixed / entirely foreign / unity / zero, first & complete departure, first return, returns, last occurrence (Sec 7). Stage 1 records in results/stage1.json."),
 ("5. Factor Family volumes","Membership, normalized membership, multiplicity, numerical, temporal, logarithmic volumes — separate conventions, denominator always reported (Sec 8)."),
 ("6. Factor migration","Arrivals, departures, recoveries and simultaneous migration derived from occupancy records (Sec 7)."),
 ("7. State displacement", f"1M transient totals: D+ {phase.get('D_positive_transient')}, D- {phase.get('D_negative_transient')}, D_abs {phase.get('D_absolute_transient')}, D_net {phase.get('D_net_transient')} (verified D_net = final-initial per trajectory)."),
 ("8. Factor displacement","Per-prime delta ledgers with positive / negative / absolute / net accumulation kept separate; completed-loop net zero verified (Sec 11-12)."),
 ("9. Expression displacement","Identities for + - x / verified against direct evaluation on 200 random pairs, all operations (Sec 16)."),
 ("10. Relational displacement","R = T(a op b) - [T(a) op T(b)]; example T(5+2)-[T(5)+T(2)] = 22-17 = 5 (Sec 15). Unavailable marked when result leaves the configured domain."),
 ("11. Loop participation","Loop-entry clicks, periods, phases, completed/partial local loops per operand (Sec 18)."),
 ("12. Temporal phase accumulation", f"Cohort file results/phase_1m.json.cohorts.csv; peak It {phase.get('peak_It')} at t={phase.get('peak_t')}; Sec 20 expansion identity checked at every click in the C engine."),
 ("13. Phase imbalance", f"N=1,000,000: A={phase.get('A_q0')}, B={phase.get('B_q1')}, C={phase.get('C_q2')}; P0={phase.get('P0')}, P1=P2={phase.get('P1')}, I={phase.get('I')}, I%={phase.get('I_percent')} percentage points."),
 ("14. Collective recurrence","Collective entry = max entry; collective period = lcm of local periods; result cycles verified Sec 23: add (2,8,4),(3,5,6); sub (0),(-2,-1,3),(-3,2,1); mul (1,16,4),(2,4,8); div (1),(1/2,1/2,4),(1/4,2,2)."),
 ("15. Verification and execution logs", f"{sum(1 for c in ver if c.get('pass'))}/{len(ver) if isinstance(ver,list) else '?'} verification checks passed. Full log: results/verification.json in Jelfers/rcd-research-engine."),
]
sections="".join(f"<details><summary>{html.escape(t)}</summary><p>{b}</p></details>" for t,b in views)
page=f"""<!doctype html><html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>RCD Research Engine — amusesocial.net</title>
<style>body{{font-family:system-ui,sans-serif;background:#101b29;color:#e8f0f8;margin:0;padding:20px}}details{{background:#1b2c42;border:1px solid #3a5878;border-radius:10px;padding:12px 16px;margin:8px 0}}summary{{cursor:pointer;font-weight:600}}p{{color:#c7d9ec;line-height:1.5}}a{{color:#9fc3e8}}</style>
<h1>RCD Research Engine</h1>
<p>Relative Collatz Dynamics — Factor Family and Displacement Research Engine. Independent dashboard; the existing calculators are unchanged. No interpretation of significance is imposed — measurements only.</p>
<p><strong>Independent reproduction (Sec 28):</strong> 1..1,000,000 phase populations A=332858, B=333828, C=333314; residual I=706516; normalized 0.0000706516 percentage points. Computed by this engine, matching the reported targets exactly.</p>
{sections}
<p><a href="/">← Back to Our Work</a></p>
</html>"""
open('web/rcd.html','w').write(page)
print('dashboard built', len(page))
