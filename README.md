# RCD Research Engine

Relative Collatz Dynamics — Factor Family and Displacement Research Engine.
Project owner: Joshua Elfers. Development environment: amusesocial.net.
Private research application. Not a replacement for Collatzulator / Gollatzulator.

Exact-arithmetic computational engine implementing the 30-section specification
verified against the ChatGPT thread "Collatz Work Recall" on 2026-12-20.

Validation: docs/VALIDATION.md records the three separate validations
(Muse's independent implementations, ChatGPT's in-thread confirmation, and
Dot's independent confirmation, Entries 645–652). Definitions for every
reported quantity: docs/DEFINITIONS.md.

## Verified reproduction (Sec 28)
Population 1..1,000,000, phase convention c=(1,4,2), q=(j-e) mod 3:
A=332858, B=333828, C=333314, I=706516, I% = 0.0000706516 percentage points.
Transient steps 129,434,427. D+ = 36,494,028,742,698; D- = -36,994,025,242,703; net -499,996,500,005.
All values independently computed by this engine (engine/phase_populations.c), not copied.

## Layout
- src/rcd_core.py — exact core (configs, factor families, ledgers, phases, matrices)
- engine/phase_populations.c — fast C phase/displacement engine with cohort imbalance (Sec 19-20)
- tests/run_verification.py — 24 checks (Sec 3,10,12,14,15,16,23)
- tests/run_stages.py — initial experiment sequence stages 1,3,4,5
- results/ — JSON/CSV outputs per run
- web/ — dashboard (15 views, Sec 26)
