import sys, json, time
sys.path.insert(0,'src')
from fractions import Fraction
from rcd_core import *

out={}
# Stage1: 1-9 positive full ledgers
stage1={}
for n in range(1,10):
    seq,e=trajectory(n,T_positive,{1,2,4})
    stage1[n]={'seq':seq,'entry_click':e,'displacement':displacement_ledger(seq),'occupancy_F0':sorted(factor_family(n))}
out['stage1_1_to_9']=stage1
json.dump(out, open('results/stage1.json','w'), default=str, indent=1)
print('stage1 done')

# Stage3: FF trajectories through 10000 — summary: occupancy totals, displacement totals, unresolved count
spf=spf_sieve(200000)
tot_disp={'pos':0,'neg':0,'abs':0,'net':0}; unresolved=0; occ_counts={}
max_seq=0
for n in range(1,10001):
    seq,e=trajectory(n,T_positive,{1,2,4})
    if e is None: unresolved+=1; continue
    max_seq=max(max_seq,len(seq)-1)
    led=displacement_ledger(seq)
    tot_disp['pos']+=led['D_positive']; tot_disp['neg']+=led['D_negative']; tot_disp['abs']+=led['D_absolute']; tot_disp['net']+=led['D_net']
    occ=occupancy(seq)
    for r in occ['records']:
        occ_counts[r['class']]=occ_counts.get(r['class'],0)+1
stage3={'population':'1..10000','unresolved':unresolved,'max_entry_click':max_seq,'displacement_totals':tot_disp,'occupancy_class_counts':occ_counts}
json.dump(stage3, open('results/stage3_10000.json','w'), indent=1)
print('stage3 done', stage3)

# Stage4: 1-9 matrix, all ops, click 0 counts + relational summary
mat=eval_matrix(list(range(1,10)), clicks=0)
from collections import Counter
c=Counter((m['op'], str(m['result'])) for m in mat)
stage4={'expressions':len(mat),'per_op':{op: sum(1 for m in mat if m['op']==op) for op in OPS}}
json.dump(stage4, open('results/stage4_matrix9.json','w'), indent=1)
print('stage4 done', stage4)

# Stage5: expanded matrices 30/100/300 — counts only (4*N^2)
stage5={}
for N in (30,100,300):
    stage5[N]={'N':N,'ordered_pairs':N*N,'expressions':4*N*N}
json.dump(stage5, open('results/stage5_matrices.json','w'), indent=1)
print('stage5 done', stage5)
print('ALL STAGES DONE')
