# Axioms / `pure-relations` — Exact Joint Consistency & Base-Free Grammar

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [Scene Atlas: Unchanged addresses](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#can-an-unchanged-address-make-a-difference) › **`axioms`** · [`INDEX.md`](INDEX.md) · [`F1_16_LIES.md`](shipping_pack/F1_16_LIES.md) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · Peers: [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) · [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) · [`kernels`](https://github.com/TheCosmicPattern/kernels) · [`Rubicon`](https://github.com/TheCosmicPattern/Rubicon) · [`navier-stokes`](https://github.com/TheCosmicPattern/navier-stokes)

**Which relations actually determine an occurrence?** The grammar distinguishes admitted, excluded and unread configurations. Adding a warranted condition diminishes the admissible alternatives; changing or removing that condition can expose a distinction that the original reading concealed. The library tests these changes jointly, without assuming pairwise compatibility is sufficient.

**A zero-dependency, zero-float Python `3.9+` library (`pure-relations`) and 15-face symmetric $K_6$ relational grammar for what can occur together, what is excluded, and what a reading retains.** No fixed numeral base and no single root sits beneath the grammar: typed absence separates `0`, `False`, `()`, and out-of-domain `VOID`, and every law ships with both a passing witness and its smallest failing twin (`68` classes, `36/36` adversarial probes, `9/9` release gates).

[When local proofs return to their own premises](axioms/residual_closure.md#when-local-proofs-return-to-their-own-premises) gives a test that applies to this grammar itself. Two derivations may agree on every shared name while each depends on the other for its only premise. The proof determines which source withdrawals remove every justification and which leave another proof intact.

> **Status: draft working form.** Scope & footing: [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · Open infinite frontiers & refuted models: [`atlas/OPEN_FRONTIERS.md`](atlas/OPEN_FRONTIERS.md) · Errata: [`ERRATA.md`](ERRATA.md) · Objections: [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md).

---

## Outstanding Findings

Every entry below is an exact, zero-float witness verified directly by `python3 -B -m pure_relations --verify` alongside an explicit failing twin:

| Domain | Bottom-Line Verified Finding | Verification | Source |
|---|---|---|---|
| **16 Executable Silent Code Traps** | Collects **16 standalone Python counterexamples** where standard code silently lies — pairwise-valid / jointly-impossible Schur matrices (`+9/25` vs. `−7/25`), `{False: ..., 0: ...}` key erasure, 8-bit negation wrap (`−(-128) = −128`), Unicode bit-5 XOR jumps (`0x20 -> 0x60` at Greek `Π`), and uncertified finite-sum truncations. | Zero-dep executable Python snippets | [`shipping_pack/F1_16_LIES.md`](shipping_pack/F1_16_LIES.md) |
| **Arbitrary-Arity 1-Bit Retention, Binary/Hex Plane-A Trap & Metric Separations** | Proves the ordered-product obstruction for **every nontrivial finite group and every source count**: a single output bit can retain a genuine joint relation among arbitrarily many sources while every proper projection looks uniform; pairs with **Three-Axis De-Centering** (every power-of-two radix `2^k mod 7 in {1,2,4} = A` stays trapped on Fano Plane A alongside the base-2 pointwise affine Midy barrier at `h ≥ 2`, while decimal `10 ≡ 3 (mod 7)` exchanges `A ↔ B` and `x ↦ x²` restores full rank across `b ≥ 3`), **`comparison_rows()`** separating `hit` / `excluded` / `open` (so unread `VOID` never collapses to measured zero), signed vs. absolute reconstruction (`17` vs. `41`, [`atlas/DISCIPLINE.md`](atlas/DISCIPLINE.md)), and polar torsion symmetry vs. metric compatibility (residual `-2r`). | Exact proof + Lean 4 (`190` headline theorems incl. `arbitrary_arity_parity_bit_retention`, `binary_midy_pointwise_affine_barrier`, `binary_power_radices_trapped_on_plane_A_vs_decimal_exchange`, `composite_readout_complement_kernel_identity`) | [`axioms/residual_closure.md`](axioms/residual_closure.md#source-arity-and-retained-return) · [`relations/topology_cup_products_and_discrete_curvature.md`](relations/topology_cup_products_and_discrete_curvature.md) |
| **15-Face Symmetric $K_6$ Grammar** | Organizes **`15` mutually inter-translatable Axiom Faces**, `165` object types, `200` transitions, `5` complements, `8` typed absences (`0`, `False`, `()`, `VOID`, `AtLeast`/`AtMost`), and `28` forbidden collapses with no single privileged base or root. | `453/453` exact checks · `36/36` probes · `9/9` gates | [`INDEX.md`](INDEX.md) · [`atlas/THEOREM_ATLAS.md`](atlas/THEOREM_ATLAS.md) |
| **Exact Coding, Torsion & Causal Engine** | Ships exact zero-float `[7,4,3]`, `[8,4,4]`, and Golay `[24,12,8]` decoders (**`32,640/32,640`** transitions verified), integral Smith Normal Form over $\mathbb{Z}$, validated rational interval completion, and exact Simpson `do`-calculus in `~7 ms` lazy import. | `68` classes · `48` CLI audit flags | [`shipping_pack/PURE_RELATIONS_QUICKSTART.md`](shipping_pack/PURE_RELATIONS_QUICKSTART.md) · [`pure_relations/`](pure_relations/__init__.py) |

**A reversible reading is not necessarily a reversible evolution.** [Changing carriers and their exact return](axioms/residual_closure.md#source-arity-and-retained-return) links source-arity retention to the chain-rule defect and its discrete counterpart — separating a norm-preserving regular fluid carrier from the original trajectory in [`navier-stokes`](https://github.com/TheCosmicPattern/navier-stokes) and returning the moving weight to the conserved chiral difference. These are finite mathematical witnesses with explicit failing twins; they establish the stated distinctions without claiming all software bugs share one cause. In Python, `False == 0` is true while `0 == None` is false; the library keeps their source types separate.

---

## 1. Try One 5-Line Paradox Immediately

No installation required (`python3` standard library only). See all 16 standalone counterexamples in **[`shipping_pack/F1_16_LIES.md`](shipping_pack/F1_16_LIES.md)**:

```python
from fractions import Fraction as F

# 1. Three predictors pass every pairwise 2x2 check yet fail jointly (-7/25 < 0)
rho, v0_sq = F(-1, 5), F(32, 125)
print("2-way Schur:", 1 - 2 * v0_sq / (1 + rho))   # +9/25 > 0 (every pair passes)
print("3-way Schur:", 1 - 3 * v0_sq / (1 + 2 * rho))  # -7/25 < 0 (joint system fails)

# 2. Greek Pi keeps Unicode difference 32, yet bit-5 XOR jumps from 0x20 to 0x60
for ch in ("A", "O", "Π"):
    print(ch, ord(ch.lower()) - ord(ch), hex(ord(ch.lower()) ^ ord(ch)))
```

Or run the live interactive diagnostic explorer from the repository root:

```bash
python3 -B -m pure_relations --explain-misunderstandings whole   # 6 root misunderstandings (M01-M06)
python3 -B -m pure_relations --explain-misunderstandings M03     # single topic with exact witnesses
python3 -B -m pure_relations --audit-misunderstandings default   # exact Z/Q JSON audit
```

---

## 2. Find Your Wheelhouse & API Entrypoint

| Audience | Core Python Classes & Workflows | Open This Hub |
| :--- | :--- | :--- |
| **Software & Data Engineers** | Functional-dependency and alias-fiber auditing (`Whole`), schema pullback failure guards, lossless signed wrapping (`SectionedInt`), and strict typed separation across booleans, integers, empties, and `VOID` | **[`shipping_pack/PURE_RELATIONS_QUICKSTART.md`](shipping_pack/PURE_RELATIONS_QUICKSTART.md)** |
| **ML, Causal & Scientific Computing** | Validated rational intervals (`CertifiedCompletionEngine`) blocking uncertified truncations, multi-way Schur positivity checks, rank-1 boundary pseudoinverses, and exact rational Simpson `do`-calculus | **[`shipping_pack/F1_16_LIES.md`](shipping_pack/F1_16_LIES.md)** |
| **Coding Theory, Crypto & Hardware** | Binary `[7,4,3]` / `[8,4,4]` / Golay `[24,12,8]` decoders, 3-bit XOR character dithering, dual IEEE/Castagnoli CRC-32 pulses, integral `smith_normal_form_Z`, and exact `Z/Q` modular tools | **[`relations/polytemporal_retiming_plural_jitter_and_differential_upgrades.md`](relations/polytemporal_retiming_plural_jitter_and_differential_upgrades.md)** |
| **Mathematicians & Physicists** | `15` mutually inter-translatable Core Axiom Faces (`K_6` contact packing, nonsymmetrically open past any finite base), `23` domain compendia, `36` structural theorems, dimensional balance, and Laguerre–Hankel barriers | **[`INDEX.md`](INDEX.md)** · **[`atlas/MISUNDERSTANDINGS.md`](atlas/MISUNDERSTANDINGS.md)** |

---

## 3. Five Boundary Laws & Sixteen Diagnostics (`M01–M16`)

Every law here opens with its concrete **Scene & Situation** and supplies **two executable witnesses**: why the invariant holds (`Reason:`) and the smallest perturbation that breaks it (`Failing Twin:`). Five recurring distinctions govern the implemented engines:

1. **Presence, Unread vs. Measured Zero & Five Structured Nulls:** Zero (`0`), missing/empty (`()`), out-of-domain absence (`VOID`), one-sided resolution bounds (`AtLeast` / `AtMost`), and unattained possibilities carry distinct algebraic structure (`comparison_rows()` separates `hit`, `excluded`, and `open` rather than merging unread rows into `scoped_not`, echoing [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/RESEARCH.md) where unread vs. measured zero splits minimal mark counts `4` vs. `2`, and the five structured nulls — Midy nullspace, **Mask 61** $d_{\mathrm{vis}}=0 / c=2$, excised $\Sigma=14$, composite terminal kernel $K_N$, and $X(G)=0 \iff \mathrm{Syl}_2(G) \cong C_2$).
2. **Local Agreement vs. Global Consistency:** Every $2\times 2$ minor, pairwise join filter, or closed-cycle curl check can look clean while the full multi-way tensor turns negative or the global join is empty.
3. **Discrete Carries, Order of Operations & Continuous Transfer:** Retaining carries, antisymmetric coboundaries (`Δ` paired with `Σ`), and integral Smith Normal Form over $\mathbb{Z}$ *before* modular projection preserves exact recoverability; reducing first and dividing over $\mathbb{Q}$ or dropping Schur dynamic memory loses genuine invariants.
4. **Finite Verification vs. Infinite Closure:** Finite partial sums, Laguerre orders, or open slices never settle an infinite claim without an explicit remainder-vs.-threshold gap ($|S - \theta| > R$) or compactness on closed slices.
5. **Scope, Stride, Carrier De-Centering & Contact Modulation:** Widening an observation scope ($K \hookrightarrow K'$), modulating stride, or changing numeral radix changes which contacts collide (`overflow aliases`) and which pointwise transforms can de-null a channel (e.g., base `2` is an absolute affine barrier where `b ≥ 3` separates pair-sums).

All `16` diagnostics (`M01–M16`) live in **[`atlas/MISUNDERSTANDINGS.md`](atlas/MISUNDERSTANDINGS.md)** and run live inside `MisunderstandingDiagnosticEngine`, connecting directly to concrete sibling traps: uncertified finite-sum thresholds (`exact-residuals`), bit-5 Unicode XOR jumps (`mathlint`), signed 8-bit wraparound (`kernels`), and changing-carrier PDE decay (`navier-stokes`) — separating the arithmetic, physical, and representational hypotheses required for each conclusion.

---

## 4. Minimal $K_6$ Architecture & Directory Map

No single axiom file acts as a fixed root. Across the six structural roles (**`V0`** Situated Occurrences $K$, **`V1`** Shared Observations & Evidence, **`V2`** Discrete Parity & Packing, **`V3`** Continuum & Flow Transport, **`V4`** Residual Closure & Duality, **`V5`** Global Completion, Torsion & Functors), pairwise contacts trace $K_6$: `15` Core Axiom Faces (each occurring in four triangles and adjacent to eight faces), forming the current contact packing rather than a prerequisite for other scenes. The [three-face and higher-arity incidence law](axioms/terminal_return_and_continuation.md#which-collections-actually-share-a-role) distinguishes `20` circular arrangements from `60` common-role triples; neither count proves compatibility of the mathematics assigned to those faces. Exercise actual transition identities and countermodels via `python3 -B -m pure_relations --audit-universal-transitions default` (`UniversalTransitionBridgeEngine`).

| Directory | Role & Contents | Verified Count | Hub Entry |
| :--- | :--- | :--- | :--- |
| **`shipping_pack/`** | Vanilla Python counterexamples, 5-utility quickstart & snippet verifier | `16` cards, `5` developer recipes | [`shipping_pack/F1_16_LIES.md`](shipping_pack/F1_16_LIES.md) |
| **`pure_relations/`** | Zero-dependency, zero-float Python `3.9+` verification library & CLI (`pip install .`) | `68` classes, `76` `PUBLIC_API` exports, `48` CLI flags | [`pure_relations/__init__.py`](pure_relations/__init__.py) |
| **`axioms/`** | Mutually transitive Core Axiom Faces covering equivalence, packing, continuum cascades, closure, cohomology & causal intervals | `15/15` faces (`120` symmetric links) | [`axioms/relational_whole.md`](axioms/relational_whole.md) |
| **`relations/`** | Self-contained technical compendia grounded in Scene & Situation, exact `Z/Q` laws, `Reason:`, `Space Bridged:`, and `Failing Twin:` | `23` compendia | [`INDEX.md`](INDEX.md) |
| **`terminology/`** | Cross-domain disambiguation tables preventing overloaded symbol and boundary errors | `165` types, `200` transitions, `28` forbidden collapses | [`terminology/GLOSSARY.md`](terminology/GLOSSARY.md) |
| **`atlas/`** | Diagnostic walkthroughs (`M01–M16`), cross-domain theorems, open infinite problems, refuted models & proof rules | `16` diagnostics, `36` theorems | [`atlas/THEOREM_ATLAS.md`](atlas/THEOREM_ATLAS.md) |
| **`verification/`** | Independent adversarial probes & 9-gate release, AST purity, link, and clean-room verifier | `36/36` probes, `9/9` release gates | [`verification/self_audit_axioms.py`](verification/self_audit_axioms.py) |

---

## 5. Install & Verify Locally

Requires Python `3.9+` standard library only (`0` external dependencies; `pure_relations/` also runs standalone in an isolated directory):

```bash
python3 -m pip install -e .                                       # exposes `pure-relations` CLI (~7 ms lazy import)
python3 -B -m pure_relations --verify                             # expected: 453/453 live engine checks
python3 -B verification/probes.py                                 # 36/36 adversarial probes
python3 -B verification/self_audit_axioms.py --check-manifest     # verify all nine gates against the shipped census
python3 -B shipping_pack/verify_shipping_pack.py                  # verifies every quickstart/lie snippet
python3 -B -m pure_relations --list-tools                         # lists all 48 CLI audit modes
```

---

## 6. Finite Boundary & Workshop Connections

Everything `pure-relations` proves is **finite and exact**. Infinite statements and refuted models sit separately in [`atlas/OPEN_FRONTIERS.md`](atlas/OPEN_FRONTIERS.md) — Collatz and the Riemann Hypothesis by their nonsymmetric scene closures (`collatz` and `relational-distinction` §§6–6A, §8.1 under `S_V(u) = ‖P_- u‖²`, alongside their classical single-carrier scope limits), and Yang–Mills, Navier–Stokes, and P vs NP as open.

Part of [`TheCosmicPattern`](https://github.com/TheCosmicPattern): supplies the base-free grammar and `pure-relations` engine beside [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) (bare-`Init` Lean 4 core · [`CROSS_KERNEL_MAP.md`](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/CROSS_KERNEL_MAP.md)), [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals), [`dossiers`](https://github.com/TheCosmicPattern/dossiers), [`collatz`](https://github.com/TheCosmicPattern/collatz) (which cites [`axioms/discrete_incidence.md`](axioms/discrete_incidence.md)), [`kernels`](https://github.com/TheCosmicPattern/kernels), [`mathlint`](https://github.com/TheCosmicPattern/mathlint), and [`Rubicon`](https://github.com/TheCosmicPattern/Rubicon) (chart check `C4`).

Licensed under **Apache-2.0** ([`LICENSE`](LICENSE)). See [`NOTICE`](NOTICE) for defensive public prior-art disclosure (35 U.S.C. § 102(a)(1) / EPC Art. 54(2)).

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#can-an-unchanged-address-make-a-difference) · [Workshop Root (`TheCosmicPattern`)](https://github.com/TheCosmicPattern/TheCosmicPattern)

