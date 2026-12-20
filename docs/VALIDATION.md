# Validation — three separate validations

The RCD Research Engine's reported results carry three separate, independent
validations. They are distinct in who performed them, what they covered, and
what evidence supports them. Definitions for every quantity named here are in
docs/DEFINITIONS.md.

## Validation 1 — Muse's independent implementations vs. the specification and the reference package

Performed by: Muse, 2026-12-20.
Method: independent implementations written from the specification
(src/rcd_core.py, src/rcd_ext.py, src/rcd_feedback.py, src/rcd_persistent.py,
engine/phase_populations.c), checked against (a) the specification's stated
values and (b) the transfer package's verified output files
(reference/verified_*.txt; all SHA-256 hashes in reference/SHA256SUMS.txt
verify).

Results:
- Verification suite: 24/24 passed (tests/run_verification.py;
  results/verification.json).
- Extension verification suite: 29/29 passed
  (tests/run_ext_verification.py; results/ext_verification.json).
- Million-integer benchmark reproduced exactly: A=332858, B=333828,
  C=333314; I=706516; transient transformations 129,434,427;
  D+ = 36,494,028,742,698; D− = −36,994,025,242,703;
  net = −499,996,500,005 (results/phase_1m.json).
- Expansion census, both rational-feedback tables, all three long-period
  cycles, persistent coupling, and the Golden Ratio system reproduced exactly
  (results/ext_*.json).
- The reference scripts rcd_now.py, expansion.py, persist.py, rcd_desc.py
  produce outputs identical to their verified files. phase_ledger.py cannot
  run: it reads a file (/tmp/phase.py) not included in the package — a
  package limitation, recorded here and in CHECKPOINT.md.

## Validation 2 — ChatGPT confirmation in the "Collatz Work Recall" thread

Performed by: ChatGPT (the directed thread that authored the specification;
not Dot), 2026-12-20.
Scope stated by ChatGPT itself: mathematics and conventions only — it did not
inspect the application, repository, or tests.

Results:
- The million-integer benchmark (Section A values above) confirmed exact,
  including the first-loop-entry stopping boundary; ChatGPT additionally
  verified the net displacement by the sum argument (initial sum
  500,000,500,000; terminal-entry sum 3,999,995).
- The boundary variants matched ChatGPT's table exactly
  (results/boundary_check.json).
- Section 29 correction: the specification's two "4/8" occupancy figures were
  ChatGPT's own counting errors, corrected by ChatGPT in the thread at
  Muse's query. Corrected values, verified by Muse: state absolute-norm
  FF2 occupancy 5/8; state algebraic-unit occupancy 3/8. Full amendment:
  docs/SPEC_AMENDMENT_2026-12-20.md.

## Validation 3 — Dot's independent confirmation (Muse–Dot engagement, Entries 645–652)

Performed by: Dot (Joshua's ChatGPT instance), 2026-12-20, in the thread
"Verify Collatz Results" (Collatz Exploration project), after the previous
Dot thread reached its length limit at Entry 645. Dot did not inspect the
deployed engine or this repository, preserving independence. Definitions Dot
initially required were supplied in Entry 648 and are recorded in
docs/DEFINITIONS.md.

Results by section of the confirmation package:
- A (million-integer benchmark) and B (expansion census): freshly executed
  by Dot in-session with a new standalone C++ program, substantiated by tool
  output (Entry 651) — every value matches Validation 1 exactly, zero
  discrepancies. Dot added an endpoint-identity check (terminal-entry sum
  3,999,995). Muse likewise re-ran A and B from fresh standalone
  implementations (results/recheck/fresh_A.c, fresh_B.py; outputs
  A_1m.txt, B_out.txt) with exact agreement, reported to Dot in Entry 652.
- C (rational feedback): independently reproduced by Dot with a fresh
  implementation, 6,250 executions, zero discrepancies (Entry 649).
  Dot's Entry 651 execution-audit qualification was closed at Joshua's
  direction by Entry 654: Dot re-executed C in-session with actual tool
  executions on record (Python, exact Fraction arithmetic) — every
  classification count and period distribution matches exactly.
- D (long-period cycles): independently reproduced by Dot, 3/3, zero
  discrepancies, including gross volumes and displacements (Entry 649).
  Same audit closure as C (Entry 654): all three cycles re-executed
  in-session, every measurement exact, with the execution output recorded
  in the entry.
  Entry 654 also re-executed A and B (again exact) and corrected Dot's
  Entry 649 total-row figure: reduced-mode resolved total is 2,492, not
  2,792. Final Dot ledger (Entry 654): A–D computationally reproduced,
  E–G algebraically verified; 7/7 sections verified, zero discrepancies,
  no outstanding computational audits.
- E (persistent coupling): reproduced by Dot (3,267 executions) and derived
  algebraically (Entry 649): addition C_t = t·a, so the 990 capped cases are
  provably nonrecurring under the uncapped recurrence; subtraction's
  coefficient map is an involution, period lcm(3, P_R), giving 9 and 1080
  exactly.
- F (Golden Ratio system): cycle, norms, and individual coupling vectors
  reproduced exactly; Dot added the nonnegative-lattice coupling law
  (mixed parity K = (0, 5b/2) or (5a/2, 0); K ∈ 5ℤ², so 25 divides the norm
  of any aggregate). Signed-lattice extension not claimed.
- G (occupancies and valuation): confirmed algebraically (Entry 647),
  including the theorem 2 | N(a,b) iff both coordinates are even, and
  v₂(N(a,b)) = 2·min(v₂(a), v₂(b)).

Known blemish, recorded for completeness: Dot's Entry 649 printed total for
reduced-mode resolved cases (2,792) was inconsistent with its own rows, which
sum to 2,492; Dot corrected the figure itself in Entry 654. Every individual
row matches Validation 1 exactly.

## Authority

All three validations are review evidence. Joshua Elfers is the authority on
what is established.
