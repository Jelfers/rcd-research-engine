# Export schema (Master Spec Sec 36)

Every exported experiment is a JSON object with these fields. Arbitrary-precision
integers are serialized as decimal strings. No exact integer is serialized
through a floating-point number.

```json
{
  "schema_version": "1.0",
  "engine_version": "rcd-research-engine 0.2.0",
  "experiment_id": "string, unique per run",
  "transformation_definition": "string naming the exact map and convention",
  "signed_convention": "positive | mirrored | ordinary_signed | zero_fixed",
  "fraction_convention": "raw_pair | reduced | adaptive_common_denominator | persistent_atoms",
  "reduction_policy": "none | reduce_before_transform | reduce_after_evaluation",
  "unit_policy": "fixed_common | fixed_individual | adaptive_common_denominator | adaptive_greatest_common | explicit",
  "coupling_policy": "off | clock | arithmetic | feedback",
  "feedback_order": "feedback_before_transform | feedback_after_transform | none",
  "initial_states": ["decimal strings or [num, den] pairs"],
  "population_bounds": {"min": "string", "max": "string"},
  "step_limit": 300,
  "bit_limit": 2048,
  "recurrence_definition": "exact ordered stored-state recurrence",
  "volume_definition": "string naming the volume convention used",
  "results": {},
  "verification_status": "Exact algebraic identity | Independently reproduced computation | Previously reported computation awaiting reproduction | Unresolved trajectory | Undefined arithmetic | Computational limit reached | Proposed experiment | Conjecture",
  "sha256": "SHA-256 of the canonical results payload (integrity only, not correctness)"
}
```

Exports are also available as CSV for tabular results. Reference data files in
`reference/` carry their own SHA256SUMS.txt from the transfer package; all
hashes verified on receipt 2026-12-20.
