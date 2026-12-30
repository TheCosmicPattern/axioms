# Axioms / `pure-relations` — Exact Joint Consistency & Base-Free Grammar

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [Scene Atlas: Unchanged addresses](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#can-an-unchanged-address-make-a-difference) › **`axioms`** · [`INDEX.md`](INDEX.md) · [`F1_16_LIES.md`](shipping_pack/F1_16_LIES.md) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · Peers: [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) · [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) · [`kernels`](https://github.com/TheCosmicPattern/kernels) · [`Rubicon`](https://github.com/TheCosmicPattern/Rubicon) · [`navier-stokes`](https://github.com/TheCosmicPattern/navier-stokes)

**Change the first input. Which second input keeps the same answer?** Start with two zeros. Use addition modulo four, then try bitwise XOR. Ask what must accompany a 1 to keep the output at 0. Addition needs **3**. XOR needs **1**.

Count how often each first input meets each output. Do the same for the second input. Both tables give one for every pair. [Keep track of which cells agree](axioms/relational_whole.md#which-label-comes-back) and you can recover every such move without knowing the names of the outputs. [Try asking only three questions](axioms/relational_whole.md#can-the-direction-of-a-question-save-a-visit). Their directions matter.

`pure-relations` is a Python 3.9+ library for studying which combinations of observations are possible, which are excluded and which are still open. Its core uses exact arithmetic and the standard library. In Python, `False == 0`. In a recorded observation, `False`, `0`, `()` and `VOID` can carry four distinct meanings. [Try a lookup with an unavailable observation](shipping_pack/PURE_RELATIONS_QUICKSTART.md).

[When local proofs return to their own premises](axioms/residual_closure.md#when-local-proofs-return-to-their-own-premises) gives a test that applies to this grammar itself. Two derivations may agree on every shared name while each depends on the other for its only premise. The proof determines which source withdrawals remove every justification and which leave another proof intact.

> **Status: draft working form.** Scope & footing: [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · Open infinite frontiers & refuted models: [`atlas/OPEN_FRONTIERS.md`](atlas/OPEN_FRONTIERS.md) · Errata: [`ERRATA.md`](ERRATA.md) · Objections: [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md).

---

## Outstanding Findings

| Question | Try it | What settles it |
|---|---|---|
| Can every smaller table miss an impossibility? | Take the ordered product of any number of group elements. Keep the output and omit one factor. Every remaining assignment is possible. For a binary parity check, one output bit can involve arbitrarily many inputs. | [Recover the missing factor in its original position](axioms/residual_closure.md#source-arity-and-retained-return). |
| Can a reading return to its starting value while its source moves? | Change the first label twice. The even labels return as a class. Do the two members exchange places? | [Follow the signed weights](axioms/relational_whole.md#which-label-comes-back) and try [probe P9](verification/probes.py). |
| When can a static calculation miss a change? | Two moving projections can agree at one instant and have different derivatives. A missing term in the calculation changes the predicted motion. | [Derive the finite inverse](axioms/residual_closure.md#when-the-conditions-participate-in-the-return) and [test it against the original equation](verification/retained_conditions.py). |
| Can a zero syndrome hide a changed word? | Toggle a whole codeword. The parity checks agree. Which extra reading would recover the change? | [The two channels](relations/polytemporal_retiming_plural_jitter_and_differential_upgrades.md) and [the counterexamples](shipping_pack/F1_16_LIES.md). |

[Explore digit sums, order and signed reconstruction](atlas/DISCIPLINE.md) · [See the binary and decimal carry laws](https://github.com/TheCosmicPattern/prismatic-lens/blob/main/proof/PROOF.md) · [Compare a real flow with a moving description](https://github.com/TheCosmicPattern/navier-stokes/blob/main/docs/analysis/trajectory_return.md)

---

<a id="1-try-one-5-line-paradox-immediately"></a>
## 1. Can three predictions share one target?

Three standardized predictors have the same correlation $\rho$ with one another. A fourth signal, the proposed target, has the same positive correlation $c$ with each. Try predicting the target from two of them, then from all three. The [derivation](shipping_pack/F1_16_LIES.md#how-many-signals-were-actually-tested) gives the residual variance for each selection.

```python
from fractions import Fraction as F

rho, c_squared = F(-1, 5), F(32, 125)
for m in (2, 3):
    # Keep the target in both matrices. Only the predictor count changes.
    print(m, "predictors plus the target:", 1 - m*c_squared/(1 + (m-1)*rho))
```

The answers are $9/25$ and $-7/25$. A variance cannot be negative. The predictors alone can coexist. The proposed target correlations cannot all hold with them. Try $c^2=1/5$ instead. The target becomes exactly predictable. [Move the slider](https://thecosmicpattern.github.io/TheCosmicPattern/#trioPaneSchur) or [change the number of hidden signals](shipping_pack/F1_16_LIES.md#what-if-the-named-signals-stay-fixed).

The [sixteen examples](shipping_pack/F1_16_LIES.md) also include a letter whose lowercase code point differs by 32 while its XOR difference is 96. Run the explanations from the checkout.

```bash
python3 -B -m pure_relations --explain-misunderstandings whole   # 6 root misunderstandings (M01-M06)
python3 -B -m pure_relations --explain-misunderstandings M03     # single topic with exact witnesses
python3 -B -m pure_relations --audit-misunderstandings default   # exact Z/Q JSON audit
```

---

<a id="2-find-your-wheelhouse--api-entrypoint"></a>
## 2. Where to start

| Audience | Core Python Classes & Workflows | Open This Hub |
| :--- | :--- | :--- |
| **Software & Data Engineers** | Functional-dependency and alias-fiber auditing (`Whole`), schema pullback failure guards, lossless signed wrapping (`SectionedInt`), and strict typed separation across booleans, integers, empties, and `VOID` | **[`shipping_pack/PURE_RELATIONS_QUICKSTART.md`](shipping_pack/PURE_RELATIONS_QUICKSTART.md)** |
| **ML, Causal & Scientific Computing** | Validated rational intervals (`CertifiedCompletionEngine`) blocking uncertified truncations, multi-way Schur positivity checks, rank-1 boundary pseudoinverses, and exact rational Simpson `do`-calculus | **[`shipping_pack/F1_16_LIES.md`](shipping_pack/F1_16_LIES.md)** |
| **Coding Theory, Crypto & Hardware** | Binary `[7,4,3]` / `[8,4,4]` / Golay `[24,12,8]` decoders, 3-bit XOR character dithering, dual IEEE/Castagnoli CRC-32 pulses, integral `smith_normal_form_Z`, and exact `Z/Q` modular tools | **[`relations/polytemporal_retiming_plural_jitter_and_differential_upgrades.md`](relations/polytemporal_retiming_plural_jitter_and_differential_upgrades.md)** |
| **Mathematicians & Physicists** | Compare two descriptions at the same instant, then ask whether their derivatives agree. Check a positivity argument on its smallest unsupported extension. | [Moving projections](axioms/residual_closure.md#when-the-conditions-participate-in-the-return) · [Diagnostics](atlas/MISUNDERSTANDINGS.md) |

---

## 3. Five Boundary Laws & Sixteen Diagnostics (`M01–M16`)

Each diagnostic in [the atlas](atlas/MISUNDERSTANDINGS.md) pairs a reason with a nearby failure. Try one substitution at a time.

1. In `Whole.comparison_rows`, replace a measured zero with `VOID`. A row can stay open. An exact disagreement elsewhere can still exclude it.
2. Keep every smaller comparison positive. Check [the full matrix](shipping_pack/F1_16_LIES.md#how-many-signals-were-actually-tested).
3. In $2a=2b$, dividing over the integers gives $a=b$. Reducing modulo two first loses the whole constraint. [Which residue patterns lift?](axioms/residual_closure.md#which-residue-patterns-have-an-exact-realization)
4. If a partial sum exceeds a threshold by exactly the remainder bound, equality can still occur. [Try a strict comparison](shipping_pack/AXIOMS_SHIPPING_PACK.md).
5. Move the observation window past a carry. [Which distinctions survive?](axioms/sectioned_quotient_folds.md)

`MisunderstandingDiagnosticEngine` runs the checks behind the explanations. Compare the [letter](https://github.com/TheCosmicPattern/mathlint), the [signed word](https://github.com/TheCosmicPattern/kernels) and the [measurement](https://github.com/TheCosmicPattern/exact-residuals) at their own sources.

---

<a id="4-minimal-k_6-architecture--directory-map"></a>
## 4. How the files work together

Each of the 15 [axiom faces](INDEX.md) connects two of six roles. Three faces can meet pairwise without sharing one role. For example, $01,12,02$ do so, while $01,02,03$ share 0. [Count every such triple](axioms/terminal_return_and_continuation.md#which-collections-actually-share-a-role). Adjacency supplies a question. The local proof supplies the conditions for carrying an answer across.

[Subject arguments](INDEX.md#relations--twenty-three-relation-compendia) · [Names and their scope](terminology/GLOSSARY.md) · [Program and API](pure_relations/__init__.py) · [Release evidence](INDEX.md#release-evidence) · [UniversalTransitionBridgeEngine](pure_relations/universal_transitions.py)

---

## 5. Install & Verify Locally

Run from the checkout. The first command installs the optional `pure-relations` shell entry point. The Python commands work from the repository root without installation.

```bash
python3 -m pip install -e .
python3 -B -m pure_relations --list-tools
python3 -B verification/self_audit_axioms.py --check-manifest
python3 -B shipping_pack/verify_shipping_pack.py
```

The [audit](verification/self_audit_axioms.py) runs the package checks and the probes. To inspect each case run `python3 -B -m pure_relations --verify` and `python3 -B verification/probes.py`. The [examples](shipping_pack/AXIOMS_SHIPPING_PACK.md) test the instructions a person actually receives. The [numerical comparison](verification/verify_relational_arithmetic.py) uses a separate calculation.

---

## 6. Finite Boundary & Workshop Connections

The [frontier notes](atlas/OPEN_FRONTIERS.md) distinguish the stated results for particular equations, carriers and bounds from the remaining questions about Collatz, the Riemann hypothesis, Yang–Mills, Navier–Stokes and P versus NP. A successful finite comparison establishes its tested instance. See [what a change of carrier can preserve](axioms/residual_closure.md#source-arity-and-retained-return).

Part of [`TheCosmicPattern`](https://github.com/TheCosmicPattern): supplies the base-free grammar and `pure-relations` engine beside [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) (bare-`Init` Lean 4 core · [`CROSS_KERNEL_MAP.md`](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/CROSS_KERNEL_MAP.md)), [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals), [`dossiers`](https://github.com/TheCosmicPattern/dossiers), [`collatz`](https://github.com/TheCosmicPattern/collatz) (which cites [`axioms/discrete_incidence.md`](axioms/discrete_incidence.md)), [`kernels`](https://github.com/TheCosmicPattern/kernels), [`mathlint`](https://github.com/TheCosmicPattern/mathlint), and [`Rubicon`](https://github.com/TheCosmicPattern/Rubicon) (chart check `C4`).

Licensed under **Apache-2.0** ([`LICENSE`](LICENSE)). See [`NOTICE`](NOTICE) for defensive public prior-art disclosure (35 U.S.C. § 102(a)(1) / EPC Art. 54(2)).

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#can-an-unchanged-address-make-a-difference) · [Workshop](https://github.com/TheCosmicPattern/TheCosmicPattern)
