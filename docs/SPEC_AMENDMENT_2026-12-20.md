# Spec Amendment — 2026-12-20 (from ChatGPT, thread "Collatz Work Recall", at Muse's query)

Section 29's two occupancy lines were erroneous counting errors in the original
specification (ChatGPT's own correction, confirmed by Muse's independent computation):

REPLACE:
- "State FF2 occupancy: 4/8" and "State absolute-unit occupancy: 4/8"

WITH (all verified by Muse from the eight certified G-cycle states):
- State absolute-norm FF2 occupancy: 5/8 (states 1,3,4,5,7)
- State algebraic-unit occupancy (|N|=1): 3/8 (states 0,2,6)
- State coordinate-union FF2 occupancy: 7/8
- State coordinate-intersection FF2 occupancy: 5/8
- Displacement absolute-norm FF2 occupancy: 2/8
- Displacement absolute-norm FF5 occupancy: 2/8
- Displacement absolute-norm FF41 occupancy: 1/8
- Displacement algebraic-unit occupancy: 3/8

Coordinate-based, norm-based and displacement-based Factor Families are distinct measurements.

Additional exact identity (verified by Muse on [-60,60]^2):
2 | N(a,b) iff both a and b are even; and v2(N(a,b)) = 2 * min(v2(a), v2(b))
for every nonzero element of Z[phi] (v2(0) treated as infinity).
