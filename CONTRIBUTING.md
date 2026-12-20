# Contributing to `axioms` (`pure-relations`)

Contributions that improve clarity, add exact counterexamples or checks, expand documentation, or add clean-room benchmarks are welcome.

## Design Standards

1. **Zero External Runtime Dependencies**:
   - All modules in `pure_relations/` and `verification/` use the Python `3.9+` standard library only (`fractions`, `itertools`, `json`, `argparse`, `ast`, `pathlib`, `typing`).
   - Do not introduce `numpy`, `scipy`, or other third-party runtime dependencies into `pure_relations/`.
2. **Exact Arithmetic & Failing Twins**:
   - Runtime code in `pure_relations/` must contain zero `float` literals and zero `.bit_count()` calls (preserving CPython `3.9` compatibility).
   - Every mathematical or code verification check must be paired with an explicit failing twin (a wrong sign, wrong offset, dropped remainder, or confounded control) demonstrating that the check actually rejects invalid inputs.
3. **Prose & Terminology Hygiene**:
   - Outward markdown documentation contains zero exclamation marks outside code/math, zero raw LaTeX backslashes inside inline backticks, zero local machine paths, and consistent cross-domain definitions matching [`terminology/OBJECT_TYPES.tsv`](terminology/OBJECT_TYPES.tsv) and [`terminology/TERMINOLOGY_TRANSITIONS.tsv`](terminology/TERMINOLOGY_TRANSITIONS.tsv).
   - Every section in `relations/` includes explicit equations, a `Reason:`, a `Space Bridged:`, and a `Failing Twin:`.

## Local Verification

Run the full verification suite before opening a pull request:

```bash
python3 -B -W error -m pure_relations --verify
python3 -B -W error verification/probes.py
python3 -B -W error verification/self_audit_axioms.py
python3 -B -W error shipping_pack/verify_shipping_pack.py
```

The self-audit updates `CENSUS_MANIFEST.tsv` for changed content and keeps the previous observation time on unchanged rows. Inspect the manifest diff alongside your edits. To check the recorded version without updating it, pass `--check-manifest`.

If you add executable Python examples under `shipping_pack/`, verify they succeed under both `python3 -B` and `python3 -B -O`.

## Licensing

By submitting a contribution, you agree that your contribution is licensed under the **[Apache License, Version 2.0](LICENSE)** (including its explicit Section 3 patent grant and the public prior-art notice in [`NOTICE`](NOTICE)).
