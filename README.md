# AXIOMS & `pure-relations`

**Why this exists:** Cross-domain software, statistical, and hardware bugs erupt at the seams between representations — `-(-128)` wraps back to `-128` in 8-bit arithmetic, pairwise `2×2` checks pass (`+9/25`) while the joint `3×3` system fails (`-7/25`), `False == 0 == None` silently merges unrelated dictionary keys and missing records, and `ch ^ 0x20` breaks at Greek `Π` where bit 5 carries into bit 6. No single numeral base or container (`base 2`, `base 10`, $\mathbb{Z}$, $\mathbb{R}$) can carry every view losslessly; exact conservation lives in the typed boundaries, carries, and transitions that connect them.

**Checkable in 5 lines of vanilla Python (`0` floats, `0` dependencies, `449/449` live engine checks, `32/32` adversarial probes, `9/9` release gates):** `AXIOMS` + `pure-relations` replaces single-root containers with a base-free $K_6$ face grammar (`15` inter-translatable faces, `165` object types, `200` transitions, `5` complements, `8` typed absences where `False != 0 != () != VOID`, `28` forbidden collapses):

- **Checkable boundary catches:** `-(-128)` wrap-carry recovery (`SectionedInt`), `2×2`-passes (`+9/25`) vs. `3×3`-fails (`-7/25`) Schur reversals, Greek `Π` Unicode carry seams (`0x20 -> 0x60`), exact `Z`-vs.-`Q` Smith Normal Form torsion, and `32,640/32,640` Golay `[24,12,8]` / `[7,4,3]` / `[8,4,4]` transitions.
- **Explicit boundary between finite verification and infinite closure:** every proof here is finite and exact (`Reason:` + `Failing Twin:` on every law); infinite conjectures and refuted models sit separately in [`atlas/OPEN_FRONTIERS.md`](atlas/OPEN_FRONTIERS.md) so finite checks are never mistaken for global closures.

> **Status: draft working form.** Scope and footing per statement: [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md). Author-maintained errata: [`ERRATA.md`](ERRATA.md). Independent objections: [`OUTSIDE_REPORTS.md`](OUTSIDE_REPORTS.md).

## Scene & Situation

- **The Scene:** Across software engineering, data pipelines, statistics, hardware design, and physics, the same underlying system is read through multiple separate lenses at once: table columns, modular hardware registers, $2\times 2$ correlation blocks, clock timestamps, character encodings, or truncated infinite sums. Between any two views sit **carried remainders**, **excluded states**, **boundary apertures**, and **scope transitions**.
- **The Situation:** Most baffling bugs are not algebra errors inside a textbook formula. They erupt **at the boundary between representations** when a shortcut drops what was carried: `-(-128)` wraps back to `-128` in fixed 8-bit arithmetic, pairwise positive correlations mask a negative 3-way Schur complement, `False == 0` merges unrelated dictionary keys, `ch ^ 0x20` breaks at Greek `Π` where bit 5 carries into bit 6, or changing observation stride/spacing alters which neighbors actually interact.

Every law in this repository starts with its **scene and situation**, connects the parts back to the whole, and supplies **two executable witnesses**: why the invariant holds (`Reason:`) and the smallest perturbation that breaks it (`Failing Twin:`).

---

## Try One 5-Line Paradox Immediately

No installation required (`python3` standard library only). Pick an example below or read all 16 standalone cards in [`shipping_pack/F1_16_LIES.md`](shipping_pack/F1_16_LIES.md):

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

Or run the interactive live explorer directly from the repository root:

```bash
# Explore the 6 root misunderstandings about whole-system reasoning (M01-M06)
python3 -B -m pure_relations --explain-misunderstandings whole

# Inspect all 16 diagnostics (M01-M16) or a single topic (e.g. M03)
python3 -B -m pure_relations --explain-misunderstandings all
python3 -B -m pure_relations --explain-misunderstandings M03

# Emit exact rational/integer JSON diagnostics for automated checks
python3 -B -m pure_relations --audit-misunderstandings default
```

---

## Implications Between the Spaces

Mathematics here is not organized from a single privileged root (`base 2`, `base 10`, $\mathbb{Z}$, or $\mathbb{R}$). Instead, five coupled boundary laws govern how distinct spaces constrain one another whenever you cross between representations:

1. **Presence & Structured Absence:** Zero (`0`), missing/empty (`()`), out-of-domain absence (`VOID`), one-sided resolution bounds (`AtLeast` / `AtMost`), and unattained possibilities carry distinct algebraic structure. Collapsing them hides boundary carries and fabricates nonexistent equality classes (`False == 0`).
2. **Local Agreement vs. Global Consistency:** Every $2\times 2$ minor, every pairwise join filter, and every closed-cycle curl check can vanish or look positive while the full multi-way tensor turns negative, the global table join is empty, or every edge carries a uniform vertex-potential offset.
3. **Discrete Carries vs. Continuous Transfer:** Modular arithmetic without its winding quotient, division over $\mathbb{Q}$ without unimodular Smith Normal Form over $\mathbb{Z}$, and Schur elimination without its dynamic memory kernel all erase real invariants (integer torsion, carry cocycles, relaxation time scales).
4. **Finite Verification vs. Infinite Closure:** Checking finitely many partial sums, Taylor/Laguerre orders, or open interval slices cannot settle a universal claim without either an explicit remainder-vs.-threshold gap ($|S - \theta| > R$) or compactness paired with closed slices.
5. **Scope, Stride & Contact Modulation:** Widening or narrowing an observation scope ($K \hookrightarrow K'$), or modulating step spacing across a periodic or multi-clock lattice, changes which contacts collide (`overflow aliases`), which parity checks catch errors, and how discrete offsets couple into continuum fields.

---

## Find Your Wheelhouse

| Audience | Concrete Problems Solved Here | Start Here |
|---|---|---|
| **Software & Data Engineers** | Functional-dependency and alias-fiber auditing (`Whole`), schema join/pullback failure guards, lossless signed wrapping (`SectionedInt`), strict type separation (`False` / `0` / `()` / `VOID`), and ASCII/Unicode carry seams (`0x20 -> 0x60`) | [`shipping_pack/PURE_RELATIONS_QUICKSTART.md`](shipping_pack/PURE_RELATIONS_QUICKSTART.md) |
| **ML, Causal & Scientific Computing** | Validated rational intervals (`CertifiedCompletionEngine`) blocking uncertified truncations, `2x2`-vs.-`3x3` Schur positivity checks, rank-1 boundary pseudoinverses, and exact rational Simpson causal `do`-calculus | [`shipping_pack/F1_16_LIES.md`](shipping_pack/F1_16_LIES.md) |
| **Coding Theory, Crypto & Hardware** | Binary `[7,4,3]` / `[8,4,4]` / Golay `[24,12,8]` decoders (`32,640/32,640` transitions), 3-bit XOR character dithering, dual IEEE/Castagnoli CRC-32 pulses, integral Smith Normal Form (`smith_normal_form_Z`), and exact `Z/Q` modular tools | [`relations/polytemporal_retiming_plural_jitter_and_differential_upgrades.md`](relations/polytemporal_retiming_plural_jitter_and_differential_upgrades.md) |
| **Mathematicians & Physicists** | `15` mutually inter-translatable Core Axiom Faces (`K_6` minimal contact alignment, nonsymmetrically open past any finite base), `23` domain compendia, `36` structural theorems, dimensional balance, Laguerre–Hankel barriers, and open infinite frontiers | [`atlas/MISUNDERSTANDINGS.md`](atlas/MISUNDERSTANDINGS.md) & [`INDEX.md`](INDEX.md) |

---

## Six Core Misunderstandings at a Glance (`M01–M06`)

See [`atlas/MISUNDERSTANDINGS.md`](atlas/MISUNDERSTANDINGS.md) for all `16` diagnostics (`M01–M16`) and a symptom-first diagnostic router backed live by `MisunderstandingDiagnosticEngine`:

| ID | Common Assumption | Verified Counterexample (Zero Floats) |
|---|---|---|
| **`M01`** | One numeral base (`2`, `10`, $\mathbb{Z}$, $\mathbb{R}$) sits at the root | Binary popcount collapses `128` odd numbers into `8` buckets while pure downward inversion order is `1-to-1` |
| **`M02`** | Remainders, carries, and exclusions can be safely discarded | Retaining wrap carry resolves `-(-128) = +128` losslessly; excluded states satisfy conservation $U + E_{\mathrm{ex}} = M$ |
| **`M03`** | Pairwise and local checks guarantee joint consistency | Every `2`-way Schur minor is `+9/25 > 0` while `3`-way joint Schur hits `-7/25 < 0`; singular boundary Hankel gives $\det H_2 = -9$ |
| **`M04`** | Shared equality (`0`/`False`), equal sizes, or real slices equal intrinsic truth | `False != 0 != VOID`; relabeling shifts coordinate span `1 -> 50` with zero intrinsic change; $K_4$ loop holonomy needs complex $\mathbb{Q}[i]$ edges |
| **`M05`** | Non-commutativity breaks inner-product positivity, and symmetries center at midpoints | Pauli $XZ = -ZX$ blocks group splitting yet yields Gram matrix $I_4 \succ 0$; affine duals balance at `{0, q}`, not `q/2` |
| **`M06`** | Truncated partial sums and finite ratios settle infinite limits | Partial sum `101/100` with tail `1/10` straddles `1` (`AMBIGUOUS`); family $x^k(x^2 + 1)$ evades arbitrary Laguerre depth while `H_2` catches every `k` |

---

## Minimal $K_6$ Structure & Repository Map

No single axiom file acts as a fixed root. At the six structural roles (**`V0`** Situated Occurrences $K$, **`V1`** Shared Observations & Evidence, **`V2`** Discrete Parity & Packing, **`V3`** Continuum & Flow Transport, **`V4`** Residual Closure & Duality, **`V5`** Global Completion, Torsion & Functors), pairwise contacts trace the complete 6-node graph $K_6$: `15` Core Axiom Faces (`4` triangles / `8` cross-links per face), forming the minimal self-contained contact packing that remains **nonsymmetrically open** whenever new directional couplings, residuals, or wider scopes enter (`UniversalTransitionBridgeEngine`). Here $K$ is the local domain of real occurrences inferred from mutually constraining readings — never an external container box or fixed numeral base (`collatz/CARRIER_BIAS.md`) — and `Axiom I.5`'s five complements and eight absences keep what is ruled out, what is merely tied, what is flipped, and what is out of bounds (`VOID`) from silently collapsing across `relational-distinction` and `dossiers`:

| Directory | Contents | Verified Scale | Entry File |
|---|---|---|---|
| **`shipping_pack/`** | Vanilla Python counterexamples, 5-utility quickstart, ecosystem overview & automated snippet verifier | `16` cards, `5` developer recipes | [`shipping_pack/F1_16_LIES.md`](shipping_pack/F1_16_LIES.md) |
| **`pure_relations/`** | Zero-dependency, zero-float Python `3.9+` verification library & CLI (`pip install .`) | `68` classes, `76` `PUBLIC_API` exports, `48` CLI flags, `449/449` checks | [`pure_relations/__init__.py`](pure_relations/__init__.py) |
| **`axioms/`** | **`15`** mutually transitive Core Axiom Faces covering relational equivalence, packing, continuum cascades, closure, cohomology & causal intervals | `15/15` faces (`120` symmetric links) | [`axioms/relational_whole.md`](axioms/relational_whole.md) |
| **`relations/`** | **`23`** self-contained technical compendia grounded in Scene & Situation, exact `Z/Q` laws, `Reason:`, `Space Bridged:`, and `Failing Twin:` | `23` compendia | [`INDEX.md`](INDEX.md) |
| **`terminology/`** | Cross-domain disambiguation tables preventing overloaded symbol and boundary errors | `165` object types, `200` transitions, `28` forbidden collapses | [`terminology/GLOSSARY.md`](terminology/GLOSSARY.md) |
| **`atlas/`** | Diagnostic walkthroughs (`M01–M16`), **`36`** cross-domain theorems, open infinite problems, refuted models & proof rules | `16` diagnostics, `36` theorems | [`atlas/THEOREM_ATLAS.md`](atlas/THEOREM_ATLAS.md) |
| **`verification/`** | Independent adversarial probes & 9-gate release, AST purity, link, and clean-room verifier | `32/32` probes, `9/9` release gates | [`verification/self_audit_axioms.py`](verification/self_audit_axioms.py) |

---

## Part of the `TheCosmicPattern` Ecosystem

This repository provides the shared exact-arithmetic engine and foundational cross-domain grammar for the other public repositories under [`TheCosmicPattern`](https://github.com/TheCosmicPattern):

- **`axioms` (This Repository):** Core `pure-relations` Python audit library, `15` Core Axiom Faces, `23` domain compendia, `165`/`200` typed terminology bridge graph, and `16` live counterexamples.
- **[`dossiers`](https://github.com/TheCosmicPattern/dossiers):** Standalone zero-import domain demonstrators (`demonstrators/`), reference benchmarks, interactive scripts, and software manuscript covering stabilizer codes, symplectic geometry, lossless `bfloat16` compression, discrete Green's kernels, and relational schema repair.
- **[`kernels`](https://github.com/TheCosmicPattern/kernels):** Zero-dependency C99 headers and standard-library Python applying the same exact-arithmetic discipline to neural network weights — lossless `bfloat16` row winding, drift-free integer dot products, a single-error-correcting, double-error-detecting code carried in the two lowest mantissa bits of each weight (no bytes added; the weights change), and certified-exact output-vocabulary prescreening — each measured against a named baseline on publicly distributed checkpoints.
- **[`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction):** The unified mathematical monograph, seven standalone LaTeX journal extracts (`shipping_pack/`), five-toolchain exact verifier suite, and `139` zero-`sorry` Lean 4 theorems over `Init` developing the four-law residual homotopy calculus (`Theorems 2A–2G`, harmonic packing-distance functional $\mathcal{S}_V(r) = \lVert P_- r\rVert^2$), prime-tile and spectral witness architecture, carry-accounted Collatz ruler law, and $V_4$ multi-way critical-strip comparison (`Theorem 8A`).
- **[`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals):** The same section/residual split as a zero-dependency Python CLI, library, GitHub Action and Lean 4 kernel, on everyday data, solvers and model weights.
- **[`Rubicon`](https://github.com/TheCosmicPattern/Rubicon):** The `[7,4,3]` / `[8,4,4]` core; its check `C4` carries its first version's chart onto the positional chart that `hamming743_decode` uses here.
- **[`prismatic-lens`](https://github.com/TheCosmicPattern/prismatic-lens):** A repeating expansion split into one integer channel per cyclotomic factor, with sequences checked against the OEIS.
- **[`collatz`](https://github.com/TheCosmicPattern/collatz):** The `3x+1` paper written in retained remainders, which cites [`axioms/discrete_incidence.md`](axioms/discrete_incidence.md) here.
- **[`notes`](https://github.com/TheCosmicPattern/notes):** Short applied engineering letters with their exact verifiers.
- **[`mathlint`](https://github.com/TheCosmicPattern/mathlint):** A linter that keeps the raw distinctions a Unicode normalizer drops.

Everything this library proves is finite and exact. The infinite statements it touches are placed in [`atlas/OPEN_FRONTIERS.md`](atlas/OPEN_FRONTIERS.md), with the refuted models that were tried against them: Collatz and the Riemann Hypothesis by their nonsymmetric scene closures (the $2$-adic complement-carry cut at $n = 0$ and unrestricted pure-order halving uniqueness in `collatz` and `relational-distinction` §§6–6A; the multi-way comparison of the three reflections of a zero under $\mathcal{S}_V(u) = \lVert P_- u\rVert^2$ in `relational-distinction` §8.1 and `Theorem 8A`, alongside their classical single-carrier / machine-certificate scope limits), and Yang–Mills, Navier–Stokes and P vs NP as open. Read that file before reading a finite theorem here as one of those closures.

---

## Install & Run Verification

Requires Python `3.9+` standard library only (`0` external runtime dependencies; `pure_relations/` also runs directly from an isolated copy with zero repository docs):

```bash
# Editable install (exposes the `pure-relations` CLI command, ~7 ms lazy import)
python3 -m pip install -e .

# Run all verification suites
python3 -B -m pure_relations --verify
python3 -B verification/probes.py
python3 -B verification/self_audit_axioms.py
python3 -B shipping_pack/verify_shipping_pack.py

# Verify standalone clean-room execution of pure_relations/
tmp=$(mktemp -d)
cp -r pure_relations "$tmp/"
(cd "$tmp" && python3 -B -m pure_relations --verify)
rm -rf "$tmp"
```

### Selected CLI Audits (`48` Modes Total)

Run `python3 -B -m pure_relations --list-tools` for every solver and flag:

```bash
python3 -B -m pure_relations --audit-table data.csv --target out
python3 -B -m pure_relations --audit-snf '[[2, 0], [0, 6]]'
python3 -B -m pure_relations --audit-terminology default
python3 -B -m pure_relations --audit-universal-transitions default
python3 -B -m pure_relations --audit-timing-rhythm default
python3 -B -m pure_relations --audit-differential-upgrades default
python3 -B -m pure_relations --audit-hfield-transport default
python3 -B -m pure_relations --audit-physical-constants default
```

---

## License & Prior-Art Notice

Licensed under the **Apache License, Version 2.0** ([`LICENSE`](LICENSE)). See [`NOTICE`](NOTICE) for explicit defensive public prior-art disclosure under 35 U.S.C. § 102(a)(1) and EPC Article 54(2).
