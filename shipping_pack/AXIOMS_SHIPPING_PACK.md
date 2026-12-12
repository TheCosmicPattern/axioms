# Repository Overview & `TheCosmicPattern` Ecosystem Guide

> **Scene & Situation:** When you first open a multi-domain math and verification repo, the worst failure mode is being drowned in terminology before seeing a concrete bug it catches. `shipping_pack/` sits at the front door: run `5–10` lines of standard-library Python first (`F1_16_LIES.md`), try five exact-arithmetic developer checks (`PURE_RELATIONS_QUICKSTART.md`), and step deeper only when a live seam in your own work demands it.
>
> **Role of This Folder (`shipping_pack/`):** Lightweight entry guides and automated code-snippet checks (`verify_shipping_pack.py`) helping engineers, data scientists, physicists, and mathematicians get immediate value from `pure-relations` and `AXIOMS` without reading the full theoretical reference upfront.

---

## 1. Pick Your Starting Point

| If You Want To... | Start Here | Time |
|---|---|---|
| **See `16` concrete bugs caught in 5–10 lines of vanilla Python** | [`F1_16_LIES.md`](F1_16_LIES.md) | 5 min |
| **Use `pure-relations` in your own Python code or CI pipeline** | [`PURE_RELATIONS_QUICKSTART.md`](PURE_RELATIONS_QUICKSTART.md) | 5 min |
| **Explore symptom-by-symptom diagnostics (`--explain-misunderstandings`)** | [`../atlas/MISUNDERSTANDINGS.md`](../atlas/MISUNDERSTANDINGS.md) | 10 min |
| **Browse all `15` Core Axiom Faces, `23` Relation Compendia & `36` Theorems** | [`../INDEX.md`](../INDEX.md) | Reference |

---

## 2. Repository Structure & Verified Scope

Every claim in the repository is paired with both its constructive reason (`Reason:`) and a concrete failing control (`Failing Twin:`):

- **`pure_relations/` (`18` stdlib modules, `68` classes, `76` `PUBLIC_API` exports, `48` CLI flags):** Exact integer (`Z`), rational (`Q`), and certified rational-interval verification engine. Rejects runtime floating-point values (`TypeError`) and avoids external dependencies and Python `3.10+`-only `.bit_count()`.
- **`axioms/` (`15` Core Axiom Faces):** Fifteen mutually inter-translatable foundations arranged cleanly across pairwise contacts ($K_6$) without forcing one coordinate system as a permanent root.
- **`relations/` (`23` Domain Compendia):** Self-contained technical modules spanning functional dependencies, `[7,4,3]` / `[8,4,4]` / `[24,12,8]` error-correcting codes, ASCII/Unicode bit seams, dimensional analysis, Schur memory kernels, Laguerre–Hankel spectral bounds, and scope-calibrated modularity.
- **`terminology/` (`165` Typed Objects, `200` Reversible Transitions):** Disambiguates overloaded mathematical terms (`T, t`, `J`, zero vs. `False` vs. `VOID`) and tracks `28` forbidden type collapses across domains.
- **`atlas/` (`16` Diagnostics, `36` Cross-Domain Theorems, Open Frontiers):** Explicitly separates proved finite theorems and certified intervals from infinite-frontier items tracked in [`../atlas/OPEN_FRONTIERS.md`](../atlas/OPEN_FRONTIERS.md) (including `RH`, `Yang–Mills`, `Navier–Stokes`, `P vs NP`, and the standard-verifier certificate tracked for `collatz` alongside its nonsymmetric closure at $n = 0$).
- **`verification/` (`449/449` Engine Checks, `32/32` Probes, `9/9` Release Gates):** Automated release verification ensuring AST purity (`0` float literals), terminology connectivity, link integrity, and isolated clean-room execution.

---

## 3. How `axioms` Connects to Companion Publications

The `TheCosmicPattern` organization separates shared foundations from applied code and long-form papers:

1. **`axioms` (This Repository):** Shared exact-arithmetic Python audit library (`pure-relations`), cross-domain mathematical grammar, and verified failure counterexamples.
2. **`relational-distinction` (`TheCosmicPattern/relational-distinction`) & `collatz` (`TheCosmicPattern/collatz`):** Complete mathematical monograph (`133`-theorem Lean 4 kernel) and the carrier-free pure-order / three-primitive Collatz program (`Gate 6C` / `Gate 7H`).
3. **`dossiers` (`TheCosmicPattern/dossiers`), `exact-residuals` (`TheCosmicPattern/exact-residuals`), `notes` (`TheCosmicPattern/notes`), & `kernels` (`TheCosmicPattern/kernels`):** Standalone zero-dependency domain demonstrators, applied Python/Lean workbench, engineering letters, and C99 exact-arithmetic weight kernels sharing the same integer and rational verification standards. Finite invariants verified in `axioms` remain strictly separated from the infinite-frontier items tracked in [`../atlas/OPEN_FRONTIERS.md`](../atlas/OPEN_FRONTIERS.md).

---

## 4. Automated Verification for `shipping_pack/`

Run [`verify_shipping_pack.py`](verify_shipping_pack.py) to execute every Python snippet in `shipping_pack/*.md` under both assertions-enabled (`python3 -B`) and assertions-stripped (`python3 -B -O`) modes and confirm release-manifest hygiene:

```bash
python3 -B shipping_pack/verify_shipping_pack.py
```
