# Working with the Axioms examples

A partial sum of 1.01 has crossed 1. Has the full sum crossed it? If the remaining terms can change the sum by 0.1 in either direction, both answers are possible. If they can change it by at most 0.005, the full sum exceeds 1. The first example in the quickstart makes that distinction using exact fractions. Try a partial sum of exactly 1 with zero remainder. The threshold calculation certifies equality and leaves its strict-comparison flag false.

---

## Choose a question

| What do you want to do? | Where to start |
|---|---|
| Run the threshold example, then try an integer constraint, an adjusted rate or a lookup on changing data | [Python quickstart](PURE_RELATIONS_QUICKSTART.md) |
| Find a concrete case where an inference fails | [Sixteen counterexamples](F1_16_LIES.md) |
| Interpret an entry from `--explain-misunderstandings` | [Diagnostic reference](../atlas/MISUNDERSTANDINGS.md) |
| Locate a particular argument among the 15 axiom faces, 23 relation compendia and 36 theorems | [Repository index](../INDEX.md) |

---

## 2. Repository Structure & Verified Scope

For a diagnostic, read the explanation labeled `Reason:` alongside the example labeled `Failing Twin:`. The release checks below cover different parts of that argument.

- **`pure_relations/` (`18` stdlib modules, `68` classes, `76` `PUBLIC_API` exports, `48` CLI flags):** Exact integer (`Z`), rational (`Q`), and certified rational-interval verification engine. Rejects runtime floating-point values (`TypeError`) and avoids external dependencies and Python `3.10+`-only `.bit_count()`.
- **`axioms/` (`15` Core Axiom Faces):** Fifteen mutually inter-translatable foundations arranged cleanly across pairwise contacts ($K_6$) without forcing one coordinate system as a permanent root.
- **`relations/` (`23` Domain Compendia):** Self-contained technical modules spanning functional dependencies, `[7,4,3]` / `[8,4,4]` / `[24,12,8]` error-correcting codes, ASCII/Unicode bit seams, dimensional analysis, Schur memory kernels, Laguerre–Hankel spectral bounds, and scope-calibrated modularity.
- **`terminology/` (`165` Typed Objects, `200` Reversible Transitions):** Disambiguates overloaded mathematical terms (`T, t`, `J`, zero vs. `False` vs. `VOID`) and tracks `28` forbidden type collapses across domains.
- **`atlas/` (`16` Diagnostics, `36` Cross-Domain Theorems, Open Frontiers):** Explicitly separates proved finite theorems and certified intervals from infinite-frontier items tracked in [`../atlas/OPEN_FRONTIERS.md`](../atlas/OPEN_FRONTIERS.md) (including `RH`, `Yang–Mills`, `Navier–Stokes`, `P vs NP`, and the standard-verifier certificate tracked for `collatz` alongside its nonsymmetric closure at $n = 0$).
- **`verification/` (`453/453` Engine Checks, `36/36` Probes, `9/9` Release Gates):** Automated release verification ensuring AST purity (`0` float literals), terminology connectivity, link integrity, and isolated clean-room execution.

---

## 3. How `axioms` Connects to Companion Publications

The `TheCosmicPattern` organization separates shared foundations from applied code and long-form papers:

1. **`axioms` (This Repository):** Shared exact-arithmetic Python audit library (`pure-relations`), cross-domain mathematical grammar, and verified failure counterexamples.
2. **[Relational Distinction](https://github.com/TheCosmicPattern/relational-distinction) and [Collatz](https://github.com/TheCosmicPattern/collatz):** The monograph’s worked addition example shows how two different integers can have the same last digit. Its results index gives each claim’s hypotheses and verification route. The Collatz repository applies related questions to actual parity sequences and the starting values that realize them.
3. **`dossiers` (`TheCosmicPattern/dossiers`), `exact-residuals` (`TheCosmicPattern/exact-residuals`), `notes` (`TheCosmicPattern/notes`), & `kernels` (`TheCosmicPattern/kernels`):** Standalone zero-dependency domain demonstrators, applied Python/Lean workbench, engineering letters, and C99 exact-arithmetic weight kernels sharing the same integer and rational verification standards. Finite invariants verified in `axioms` remain strictly separated from the infinite-frontier items tracked in [`../atlas/OPEN_FRONTIERS.md`](../atlas/OPEN_FRONTIERS.md).

---

## 4. Automated Verification for `shipping_pack/`

From the checkout, run the [shipping verifier](verify_shipping_pack.py). It executes the Python examples in ordinary and optimized interpreters. In the quickstart it also checks that the examples actually call the documented operations in both modes. Replacing the adjusted-rate example with a second interval example preserves the count of snippets and still fails verification.

```bash
python3 -B shipping_pack/verify_shipping_pack.py
```

To verify the release inventory you downloaded, run `python3 -B verification/self_audit_axioms.py --check-manifest`. It compares each listed file with the published record and leaves that record intact. Modification times can change when Git checks out identical bytes. The release builder runs the audit without the flag to record a fresh inventory.

