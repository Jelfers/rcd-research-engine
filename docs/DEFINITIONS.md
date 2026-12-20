# Definitions

The exact definitions behind every reported result. These are the definitions
Dot requested in Entry 647 of the Muse–Dot engagement and that Muse supplied
in Entry 648 (rational feedback, net volume, persistent coupling, coupling
vector), together with the A/B definitions supplied in Entry 650. Nothing in
the results is defined anywhere else.

## Common map

T(n) for integers: T(0) = 0; for n > 0, n/2 if n even, 3n+1 if n odd; for
n < 0, mirrored: n/2 if n even, 3n−1 if n odd. Equivalently
T(n) = sign(n) · T(|n|).

## A. Million-integer benchmark (phase populations)

T as above on positive integers; terminal loop {1, 4, 2}. For each
n in 1..1,000,000: e = the first click index at which the trajectory reaches
a value in {1, 2, 4} (e = 0 if n is itself in {1, 2, 4}). Entry position j of
the entry value: 1 → 0, 4 → 1, 2 → 2. Phase q = (j − e) mod 3.
A, B, C = populations with q = 0, 1, 2.

I = A² + B² + C² − A·B − B·C − C·A. (Dot inferred this definition in Entry 647
before it was supplied explicitly; it is the definition used throughout.)

Transient transformations = total T-steps summed over all n, counting only
steps up to first terminal entry. D+ = sum of positive step differences
(T(x) − x) over all transient steps; D− = sum of negative step differences;
net = D+ + D−. Normalized I is reported as a percentage of I_max = N² for the
population N.

Stopping boundary: first loop entry (see results/boundary_check.json for the
arrival-at-4 and arrival-at-1 variants).

## B. Expansion census

Raw pairs (k, 2k) for k = 1..10,000. Both coordinates are transformed
independently by T at each click, with NO reduction of the pair — the ordered
pair is the stored state, not the fraction's canonical form. Recurrence =
exact repeat of the ordered pair. Transient = first index of cycle entry.
Baseline equality compares the values a/b at every click against the baseline
trajectory of 1/2.

## Rational feedback (Sections C and D of the Dot confirmation package)

H(x) for a rational x in lowest terms: H(x) = T(numerator)/T(denominator),
taken as a Fraction (the result is again in lowest terms — that automatic
reduction IS the "reduced" convention).

State: ordered pair (x, y) of rationals. One step, feedback BEFORE
transformation: first form y_fb = op(x, y), where op is off (y_fb = y),
add (x+y), sub (x−y), mul (x·y), div (x/y, undefined if y = 0). Then:

- Reduced mode: next state = (H(x), H(y_fb)).
- Adaptive mode: let d = lcm(denominator(x), denominator(y_fb)), u = 1/d.
  The coordinates x/u and y_fb/u are integers. Next state =
  (u·T(x/u), u·T(y_fb/u)).

Recurrence: exact repeat of the ordered pair. Transient = index of first
occurrence of the cycle-entry state; period = cycle length. Limits: at most
300 steps; a state is classified bit-limit if any numerator or denominator
exceeds 2048 bits. Classification: resolved / step-limit / bit-limit /
undefined. Seed set S = the 25 distinct reduced rationals a/b with
−5 ≤ a ≤ 5, 1 ≤ b ≤ 3; all 625 ordered pairs per operation.

## Net volume (long-period cycles)

For a cycle cy = [(a_1,b_1), …, (a_p,b_p)] of ordered rational pairs, in
cycle order:

- net volume = Σ (a_i + b_i) over cycle states. It is a sum of state values
  over the cycle, NOT a sum of displacements — no telescoping applies.
- gross volume = Σ (|a_i| + |b_i|) over cycle states.
- gross displacement = Σ over consecutive cycle states (cyclically) and over
  both coordinates of |next − current|.

## Persistent constituent coupling

Representation set: the 33 ordered pairs (a, b) with a in −5..5 and b in
1..3, NOT reduced — (2,2) and (1,1) are distinct representations. All 1089
ordered pairs of representations (r1, r2), r1 = (a,b), r2 = (c,d).

State: (X, Y, A, B, C), where X = (1,b) and Y = (1,d) are raw integer pairs
evolving coordinatewise by T (no reduction), and the integer coefficients
(A, B, C) are initialized to (a, c, 0).

One step: X′ = (T(X_1), T(X_2)), Y′ = (T(Y_1), T(Y_2)); and

- Off: (A, B, C) unchanged.
- Addition: C′ = C + A; A, B unchanged.
- Subtraction: (B′, C′) = (−B, A − C); A unchanged.

Recurrence: exact repeat of the full 5-component state. Cap 300 steps.
Cases reaching the cap are classified unresolved at the cap — not divergent.
(Dot, Entry 649: under the uncapped recurrence the addition cases with
a ≠ 0 are provably nonrecurring, since C_t = t·a; the capped classification
above remains the engine's stated convention.)

## Golden Ratio coupling vector

For p = (a, b) in Z[φ], let J(p) be the coordinatewise independent Collatz
map: J(p) = (T(a), T(b)) with T as above. Let G be the coupled map: halve
both coordinates if both are even, otherwise (3a + (a mod 2), 3b + (b mod 2)).
Then K(p) = G(p) − J(p), componentwise.
