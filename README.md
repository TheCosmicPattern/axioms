# Axioms / pure-relations — exact joint consistency

A zero-dependency Python library and mathematical grammar for **what can occur together**, what is excluded, and what a reading retains. Model typed absence, reconstruct wrapped arithmetic, and test entire source relations rather than only individual or pairwise readings.

**Every pair of predictors can pass a positivity check at `+9/25` while the three together fail at `−7/25`.** Keeping the joint relation exposes the failure that all pairwise checks miss. The same library retains the carry needed to recover `+128` after an 8-bit wrap and distinguishes a measured zero, `False`, an empty tuple, and out-of-domain absence. What one representation merges remains available to the next.

**One bit can retain arbitrarily many sources.** [Source arity and retained return](axioms/residual_closure.md#source-arity-and-retained-return) proves the ordered-product obstruction for every nontrivial finite group and all source counts, then distinguishes a compact reading from a lower-arity relation.

**A reversible reading is not necessarily a reversible evolution.** [Changing carriers and their exact return](axioms/residual_closure.md#source-arity-and-retained-return) connects source-arity retention to the chain-rule defect and its discrete counterpart. In the fluid scene, it distinguishes a norm-preserving regular carrier from the original trajectory, and returns the moving weight to the conserved chiral difference.

Run the exact `Fraction` example below, or open the [executable counterexamples](shipping_pack/F1_16_LIES.md). These are finite mathematical witnesses with explicit failing twins; they establish the stated distinctions, not a claim that most software bugs have one cause. In Python, `False == 0` is true but `0 == None` is false; the library keeps their source types separate.

`AXIOMS` and `pure-relations` supply the base-free relational grammar and its Python `3.9+` implementation (`0` floats, `0` external dependencies). The [architecture map](INDEX.md) places its `15` inter-translatable faces, `165` object types, `200` transitions, `5` complements, `8` typed absences, and `28` forbidden collapses; the [verification commands](#5-install--verify-locally) exercise `449` checks, `32` adversarial probes, and `9` release gates.

> **Status: draft working form.** Scope & footing: [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · Open infinite frontiers & refuted models: [`atlas/OPEN_FRONTIERS.md`](atlas/OPEN_FRONTIERS.md) · Errata: [`ERRATA.md`](ERRATA.md) · Objections: [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md).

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

## 2. Find Your Wheelhouse & Proper Hub

| Audience | Concrete Problems Solved Here | Open This Hub |
| :--- | :--- | :--- |
| **Software & Data Engineers** | Functional-dependency and alias-fiber auditing (`Whole`), schema join/pullback failure guards, lossless signed wrapping (`SectionedInt`), strict type separation (`False` / `0` / `()` / `VOID`), and ASCII/Unicode carry seams (`0x20 -> 0x60`) | **[`shipping_pack/PURE_RELATIONS_QUICKSTART.md`](shipping_pack/PURE_RELATIONS_QUICKSTART.md)** |
| **ML, Causal & Scientific Computing** | Validated rational intervals (`CertifiedCompletionEngine`) blocking uncertified truncations, `2x2`-vs.-`3x3` Schur positivity checks, rank-1 boundary pseudoinverses, and exact rational Simpson causal `do`-calculus | **[`shipping_pack/F1_16_LIES.md`](shipping_pack/F1_16_LIES.md)** |
| **Coding Theory, Crypto & Hardware** | Binary `[7,4,3]` / `[8,4,4]` / Golay `[24,12,8]` decoders (`32,640/32,640` transitions), 3-bit XOR character dithering, dual IEEE/Castagnoli CRC-32 pulses, integral Smith Normal Form (`smith_normal_form_Z`), and exact `Z/Q` modular tools | **[`relations/polytemporal_retiming_plural_jitter_and_differential_upgrades.md`](relations/polytemporal_retiming_plural_jitter_and_differential_upgrades.md)** |
| **Mathematicians & Physicists** | `15` mutually inter-translatable Core Axiom Faces (`K_6` minimal contact alignment, nonsymmetrically open past any finite base), `23` domain compendia, `36` structural theorems, dimensional balance, Laguerre–Hankel barriers, and open infinite frontiers | **[`INDEX.md`](INDEX.md)** · **[`atlas/MISUNDERSTANDINGS.md`](atlas/MISUNDERSTANDINGS.md)** |

---

## 3. Five Boundary Laws & Six Core Misunderstandings (`M01–M06`)

Every law here opens with its concrete **Scene & Situation** and supplies **two executable witnesses**: why the invariant holds (`Reason:`) and the smallest perturbation that breaks it (`Failing Twin:`). Five boundary laws govern all cross-representation seams:

1. **Presence & Structured Absence:** Zero (`0`), missing/empty (`()`), out-of-domain absence (`VOID`), one-sided resolution bounds (`AtLeast` / `AtMost`), and unattained possibilities carry distinct algebraic structure (distinct typed states, even where Python equality identifies `False` with `0`).
2. **Local Agreement vs. Global Consistency:** Every $2\times 2$ minor, pairwise join filter, or closed-cycle curl check can look clean while the full multi-way tensor turns negative or the global join is empty.
3. **Discrete Carries vs. Continuous Transfer:** Modular arithmetic without its winding quotient, $\mathbb{Q}$-division without integral Smith Normal Form over $\mathbb{Z}$, and Schur elimination without dynamic memory all drop real invariants.
4. **Finite Verification vs. Infinite Closure:** Finite partial sums, Laguerre orders, or open slices never settle an infinite claim without an explicit remainder-vs.-threshold gap ($|S - \theta| > R$) or compactness on closed slices.
5. **Scope, Stride & Contact Modulation:** Widening an observation scope ($K \hookrightarrow K'$) or modulating stride changes which contacts collide (`overflow aliases`) and which parity checks catch errors.

See **[`atlas/MISUNDERSTANDINGS.md`](atlas/MISUNDERSTANDINGS.md)** for all `16` diagnostics (`M01–M16`), backed live by `MisunderstandingDiagnosticEngine`:

| ID | Common Assumption | Verified Counterexample (Zero Floats) |
| :--- | :--- | :--- |
| **`M01`** | One numeral base (`2`, `10`, $\mathbb{Z}$, $\mathbb{R}$) sits at the root | Binary popcount collapses `128` odd numbers into `8` buckets while pure downward inversion order is `1-to-1` |
| **`M02`** | Remainders, carries, and exclusions can be safely discarded | Retaining wrap carry resolves `-(-128) = +128` losslessly; excluded states satisfy conservation $U + E_{\mathrm{ex}} = M$ |
| **`M03`** | Pairwise and local checks guarantee joint consistency | Every `2`-way Schur minor is `+9/25 > 0` while `3`-way joint Schur hits `-7/25 < 0`; singular boundary Hankel gives $\det H_2 = -9$ |
| **`M04`** | Shared equality (`0`/`False`), equal sizes, or real slices equal intrinsic truth | Typed `False`, `0`, and `VOID` remain distinct; relabeling shifts coordinate span `1 -> 50` with zero intrinsic change; $K_4$ loop holonomy needs complex $\mathbb{Q}[i]$ edges |
| **`M05`** | Non-commutativity breaks inner-product positivity, and symmetries center at midpoints | Pauli $XZ = -ZX$ blocks group splitting yet yields Gram matrix $I_4 \succ 0$; affine duals balance at `{0, q}`, not `q/2` |
| **`M06`** | Truncated partial sums and finite ratios settle infinite limits | Partial sum `101/100` with tail `1/10` straddles `1` (`AMBIGUOUS`); family $x^k(x^2 + 1)$ evades arbitrary Laguerre depth while `H_2` catches every `k` |

---

## 4. Minimal $K_6$ Architecture & Directory Map

No single axiom file acts as a fixed root. Across the six structural roles (**`V0`** Situated Occurrences $K$, **`V1`** Shared Observations & Evidence, **`V2`** Discrete Parity & Packing, **`V3`** Continuum & Flow Transport, **`V4`** Residual Closure & Duality, **`V5`** Global Completion, Torsion & Functors), pairwise contacts trace $K_6$: `15` Core Axiom Faces (`4` triangles / `8` cross-links per face), forming a minimal contact packing that remains **nonsymmetrically open** past `15` whenever new directional couplings or wider scopes enter (`UniversalTransitionBridgeEngine`).

| Directory | Contents | Verified Scale | Hub Entry |
| :--- | :--- | :--- | :--- |
| **`shipping_pack/`** | Vanilla Python counterexamples, 5-utility quickstart & snippet verifier | `16` cards, `5` developer recipes | [`shipping_pack/F1_16_LIES.md`](shipping_pack/F1_16_LIES.md) |
| **`pure_relations/`** | Zero-dependency, zero-float Python `3.9+` verification library & CLI (`pip install .`) | `68` classes, `76` `PUBLIC_API` exports, `48` CLI flags, `449/449` checks | [`pure_relations/__init__.py`](pure_relations/__init__.py) |
| **`axioms/`** | **`15`** mutually transitive Core Axiom Faces covering relational equivalence, packing, continuum cascades, closure, cohomology & causal intervals | `15/15` faces (`120` symmetric links) | [`axioms/relational_whole.md`](axioms/relational_whole.md) |
| **`relations/`** | **`23`** self-contained technical compendia grounded in Scene & Situation, exact `Z/Q` laws, `Reason:`, `Space Bridged:`, and `Failing Twin:` | `23` compendia | [`INDEX.md`](INDEX.md) |
| **`terminology/`** | Cross-domain disambiguation tables preventing overloaded symbol and boundary errors | `165` object types, `200` transitions, `28` forbidden collapses | [`terminology/GLOSSARY.md`](terminology/GLOSSARY.md) |
| **`atlas/`** | Diagnostic walkthroughs (`M01–M16`), **`36`** cross-domain theorems, open infinite problems, refuted models & proof rules | `16` diagnostics, `36` theorems | [`atlas/THEOREM_ATLAS.md`](atlas/THEOREM_ATLAS.md) |
| **`verification/`** | Independent adversarial probes & 9-gate release, AST purity, link, and clean-room verifier | `32/32` probes, `9/9` release gates | [`verification/self_audit_axioms.py`](verification/self_audit_axioms.py) |

---

## 5. Install & Verify Locally

Requires Python `3.9+` standard library only (`0` external dependencies; `pure_relations/` also runs standalone in an isolated directory):

```bash
python3 -m pip install -e .                        # exposes `pure-relations` CLI (~7 ms lazy import)
python3 -B -m pure_relations --verify              # 449/449 live engine checks
python3 -B verification/probes.py                  # 32/32 adversarial probes
python3 -B verification/self_audit_axioms.py       # 9/9 release & clean-room gates
python3 -B shipping_pack/verify_shipping_pack.py   # verifies every quickstart/lie snippet
python3 -B -m pure_relations --list-tools          # lists all 48 CLI audit modes
```

---

## 6. Finite Boundary & Workshop Neighbors

Everything `pure-relations` proves is **finite and exact**. Infinite statements and refuted models sit separately in [`atlas/OPEN_FRONTIERS.md`](atlas/OPEN_FRONTIERS.md) — Collatz and the Riemann Hypothesis by their nonsymmetric scene closures (`collatz` and `relational-distinction` §§6–6A, §8.1, `Theorem 8A` under `S_V(u) = ‖P_- u‖²`, alongside their classical single-carrier scope limits), and Yang–Mills, Navier–Stokes, and P vs NP as open.

Part of [`TheCosmicPattern`](https://github.com/TheCosmicPattern): supplies the base-free grammar and `pure-relations` engine beside [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) (`147` zero-`sorry` Lean 4 theorems, `S_V(r) = ‖P_- r‖²`), [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals), [`dossiers`](https://github.com/TheCosmicPattern/dossiers), [`collatz`](https://github.com/TheCosmicPattern/collatz) (which cites [`axioms/discrete_incidence.md`](axioms/discrete_incidence.md)), [`kernels`](https://github.com/TheCosmicPattern/kernels), and [`Rubicon`](https://github.com/TheCosmicPattern/Rubicon) (chart check `C4`).

Licensed under **Apache-2.0** ([`LICENSE`](LICENSE)). See [`NOTICE`](NOTICE) for defensive public prior-art disclosure (35 U.S.C. § 102(a)(1) / EPC Art. 54(2)).

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#can-an-unchanged-address-make-a-difference) · [Workshop map](https://github.com/TheCosmicPattern/TheCosmicPattern).
