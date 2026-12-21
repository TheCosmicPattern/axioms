# Symbol Disambiguation, SI Case Laws & Register Conventions

> **Context Header** · Stratum: `GS Terminology` · Anchors: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](GLOSSARY.md) · [Object Types](OBJECT_TYPES.tsv) · [Terminology Transitions](TERMINOLOGY_TRANSITIONS.tsv)

---

## 1. Local-Scope Symbol & Theorem Disambiguation

Repeated letters and short names are strictly local to their declared carrier and equation; never merge roles by spelling:

| Symbol / Name | Context A (Declared Definition) | Context B (Distinct Role — Never Conflate) |
|---|---|---|
| **$\Delta_n^{\mathrm{surplus}}$ vs. $\Delta_n^{\mathrm{roots}}$** | $\Delta_n^{\mathrm{surplus}}(k)$: positive quotient-remainder surplus excess across modular splits | $\Delta_n^{\mathrm{roots}}(k)$: cyclotomic root-difference selector across unit-root divisor cells |
| **$g_{\mathrm{gap}},\, q,\, d,\, D$** | $g_{\mathrm{gap}}$: gap defect weight; $q$: affine $3x + q$ shift parameter | $d = |\mu|/\gcd(C, |\mu|)$: periodic reduced denominator; $D = u - v$: signed placement–landing displacement |
| **Local quadratic positivity vs. modular ascent-chain avoidance** | Prime-wise indefinite quadratic forms satisfying $q(0) = 0, q(1) = 1$ (diagonal obstruction to prime-by-prime global sums) | Collatz congruence-class avoidance modulo `3` along ascent chains |
| **Five-Field Profiles** | `5-Field Quotient Classifier`: quotient-residual coordinate signature | `5-Field Periodic Expansion Profile`: periodic radix expansion invariants |
| **$K_6$ Subspaces (`[15, *, *]_2`)** | Cut–cycle intersection on $K_6$: `4`-dimensional $[15, 4, 8]_2$ simplex code | Cut space $[15, 5, 5]_2$, cycle space $[15, 10, 3]_2$, sum space $[15, 11, 3]_2$ |
| **$m,\, H,\, \phi,\, R$** | $m$: modulus/period (`Z/mZ`) vs. mass/mean; $H$: parity matrix vs. fiber class vs. Hamiltonian | $\phi$: Euler totient vs. phase vs. $\frac{1+\sqrt{5}}{2}$; $R$: relational substrate vs. logarithmic curvature vs. residual |
| **$T,\, t$ (`12` local roles)** | (1) coordinate chart $t$ (`COORDINATE_TIME_CHART`); (2) nominal step $T, T_{\mathrm{nom}} = 1/\rho$ (`TEMPO_CADENCE_RATE`, $e_k = t_k - k T$); (3) dispersive delays $T_g, T_\phi, T_0$ (`PROPAGATION_DELAY`); (4) linear transfer $T$ (`SIGNED_TRANSITION_MATRIX`); (5) section transport $T$ (`TRANSPORTED_TIMING_RESIDUAL`, $\kappa_T = N' - T N$); (6) $(7,10)$ quotient-transition height sum $T = q_u + q_v$ paired with $D = q_v - q_u$ on reduced $(u, v)$ cells (`GLOBAL_QUOTIENT_MOMENT`) | (7) opposite $\mathbb{F}_q$ trace $t = \sum w_x x^{-1}$ (`OPPOSITE_CYCLIC_TRACE`); (8) denominator-retaining quotient $(T_{0,2m}, J_{0,2m})$ (`GLOBAL_QUOTIENT_MOMENT`); (9) centered potential kernel $T(s)$ (`CENTERED_POTENTIAL_KERNEL`); (10) unimodular $T \in \mathrm{GL}_m(\mathbb{Z})$ (`UNIMODULAR_ROW_CHANGE`); (11) unit-group order census $T(n, k)$ (`CARRIER_INDEXED_FAMILY`); (12) deletion–contraction polynomial $T_G(x, y)$ (`INCIDENCE_RELATION`) |
| **$J$ (`8` local roles)** | (1) observable subset $J \subseteq \Omega$ (`FINITE_POINT_SUPPORT`); (2) Jacobian matrix $J$ or all-ones $J_n$ (`TRANSFORM_KERNEL`); (3) skew circulation $J = (S - S^T)/2$ (`STATIONARY_LAG_COVARIANCE`); (4) moving-base source $J_b$ (`TRANSPORTED_TIMING_RESIDUAL`, `(I - M_b)k_1 = J_b`) | (5) conjugating operator intertwiner $J$ (`COMMUTING_TRANSPORT`, $A J = J H$); (6) bounded jitter $J \ge 0$ & four-field channels $(J_{\mathrm{acq}}, J_{\mathrm{enc}}, J_{\mathrm{medium}}, J_{\mathrm{display}})$ (`BOUNDED_REGISTRATION_JITTER`, `FOUR_FIELD_DISPLACEMENT_PLURALITY`); (7) exterior current $J_{0,2m}$ (`GLOBAL_QUOTIENT_MOMENT`); (8) order-census variations $J_{\mathrm{closed}}(n), J_{\mathrm{open}}(n)$ (`SCOPE_ENLARGEMENT_GUARD`) |
| **$\tau,\, P$** | $\tau$: dynamical self-map $\tau: S \to S$ vs. conjugation $\tau_e = \pi \circ R_e$ vs. first-return $\tau_1(0)$ vs. proper/thermal clocks ($\tau_{\mathrm{prop}}, \tau_{\mathrm{th}}$) vs. dispersion/feedback delay $\tau > 0$ vs. root flow $\tau$ ($dg/d\tau$) vs. relaxation time $\tau_{\mathrm{amp}}$ | $P$: periodic modulus $P > 0$ vs. dispersive delay split $P = (T_g - T_\phi)/2$ vs. SESSCII seat permutation $P = (4,6,5,7,1,2,3)$ vs. intervention $P(Y \mid \mathrm{do}(X))$ vs. Markov matrix vs. orthogonal projector vs. polynomial $P_j(c)$ |

### 1.1 Notation Channels, Sectioned Epimorphisms & Chart Separation

**Enumerated role rows vs. binary contrast rows.** In the table above, six rows contrast two distinct definitions across Context A and Context B (such as $\Delta_n^{\mathrm{surplus}}$ against $\Delta_n^{\mathrm{roots}}$), whereas the two multi-role rows ($T,\, t$ with `12` local roles and $J$ with `8` local roles) split their enumerated lists evenly across the two columns solely for layout balance. Every role in those two rows carries both an ordinal `(n)` and an address `` `TYPE_ID` `` into [`OBJECT_TYPES.tsv`](OBJECT_TYPES.tsv), binding it to its `exact_definition`, `required_structure`, `not_the_same_as`, and `public_rule`.

**Five spatial displacement channels.** Two-dimensional mathematical notation partitions into five spatial displacement channels generated by the `16` codewords of the extended `[8,4,4]` code under the weight split $1 + 3 + 4 + 4 + 3 + 1 = 16$ (`F12_NegativeField_Spatial16`):

| Ch | Spatial Displacement Channel | Examples in §1 |
|---:|---|---|
| `1` | adjacency (zero-width juxtaposition) | $\kappa_T = N' - T N$ (role `T`(5)); $A J = J H$ (role `J`(5)) |
| `2` | horizontal fraction bar (vinculum) | $d = \lvert\mu\rvert/\gcd(C, \lvert\mu\rvert)$; $P = (T_g - T_\phi)/2$ |
| `3` | upward superscript (contravariant order) | $\Delta_n^{\mathrm{surplus}}$, $\Delta_n^{\mathrm{roots}}$; $t = \sum w_x x^{-1}$ (role `T`(7)) |
| `4` | downward subscript (covariant address) | $T_g, T_\phi, T_0$ (role `T`(3)); $J_{\mathrm{acq}}, J_{\mathrm{enc}}, J_{\mathrm{medium}}, J_{\mathrm{display}}$ (role `J`(6)) |
| `5` | enclosing aperture (`( … )`, `` ` … ` ``) | every ordinal `(n)` and nominal address `` `TYPE_ID` `` |

Underscores inside a `` `TYPE_ID` `` are literal characters of a `PROGRAM_IDENTIFIER` (not channel `4`). The `ISO 80000-2` upright-versus-italic convention in §2 governs channels `3` and `4` only, where an upright script denotes a name and an italic script denotes a running index.

**Three-part sectioned epimorphism decomposition.** Under `SplitEpimorphism` ([`../pure_relations/kernel.py`](../pure_relations/kernel.py)), a quotient projection forms a sectioned short exact sequence `0 -> ker(q; s) -> K <-> I -> 0`:

```
image    = q(x)                 the epimorphic image in I
lift     = s(image)             the right-inverse section lift in K, q(s(y)) == y
residual = residual(x, lift)    the kernel coordinate, q(residual) == q_zero
recompose(lift, residual) == x  identically (zero residual never erases K)
```

Only the pair `(lift, residual)` recomposes `x`. Reading a single scalar projection without its section and residual conflates distinct carrier roles:

| Projected Coordinate | Underlying Structure | Transition Guard ([`TERMINOLOGY_TRANSITIONS.tsv`](TERMINOLOGY_TRANSITIONS.tsv)) |
|---|---|---|
| Coset leader / basin | Section lift `s(q(x))` | A second section `s'` shifts by an exact 1-cocycle `delta(s, s'; q(x))` while leaving `q(x)` invariant (`section_shift_cocycle`) |
| Syndrome | Half of the `[8,4,4]` image `(syndrome, overall_parity)` | `TR81` (`SYNDROME -> DISCRETE_REGISTRATION_SLIP`): requires full kernel-residual check beyond syndrome alone |
| Phase residue | Congruence class modulo period $P$ | `TR69` (`PHASE_RESIDUE -> INTEGER_WINDING_COUNT`): requires a declared transversal section `s` and period $P$ (`2` and `18` share residue `2 mod 8` at windings `0` and `2`) |
| Distance `0` | Membership in one chosen chart's code | `recompose` invariant: zero distance in one chart never implies vanishing kernel coordinate or chart-independent completeness |
| Display summary | `DISPLAY_ONLY` channel | `TR83` (`BOUNDED_REGISTRATION_JITTER -> FOUR_FIELD_DISPLACEMENT_PLURALITY`): admitting a display channel breaks functional determination (`ndpr_display_ablation_separated`) |

**Chart dependence across linear `[7,4,3]` codes.** Four distinct linear `[7,4,3]` binary codes appear across standard positional and cyclic constructions, each with `16` codewords and pairwise intersections of size $2^k$ (every pair shares `0x00` and `0x7f`):

| Linear `[7,4,3]` Chart | `S` positional | `E` cyclic $x^3+x+1$ | `O` cyclic $x^3+x^2+1$ | `T` masks `0x17,0x2D,0x4B` |
|---|:-:|:-:|:-:|:-:|
| `S` — positional parity masks `0x55`, `0x66`, `0x78` | 16 | 2 | 4 | 8 |
| `E` — cyclic generator $x^3+x+1$ | 2 | 16 | 2 | 4 |
| `O` — cyclic generator $x^3+x^2+1$ | 4 | 2 | 16 | 8 |
| `T` — cyclic parity masks `0x17`, `0x2D`, `0x4B` | 8 | 4 | 8 | 16 |

The `S`–`T` intersection is the 3-dimensional subcode `(0, 25, 45, 52, 75, 82, 102, 127)`, whereas `S` and `E` intersect only in `{0x00, 0x7f}` and assign different Hamming distances to `28` of the `128` 7-bit words (for example, `0x53` is a codeword in `E` and distance `1` in `S`, while `0x52` is the reverse). Arithmetic residue and parity-check syndrome are also transverse: `0x09` and `0x49` share identical residues modulo `2`, `4`, and `8` yet carry distinct positional syndromes (`5` and `2`). Likewise, the collective XOR fold across $n \ge 1$ arbitrary 7-bit reports attains each of the `8` syndromes exactly $128^n / 8$ times (`0x00` and `0x07` disagree yet fold to syndrome `0`; three copies of `0x08` agree yet fold to syndrome `4`; `0` and `128` agree in their low seven bits yet differ as inputs), so fold syndrome, low-7 projection, and input unanimity are reported separately (`topological_consensus_and_profinite_witness`).

**Typed absence, distinct complements, and residual schemas.** Four distinct complement operations act on `3` in `[0..7]` — set complement (size `7`), bitwise XOR `3 ^ 7 = 4`, radix-10 complement `9 - 3 = 6`, and additive inverse `-3` — and typed absence keeps `VOID`, `0`, `()`, and `False` strictly disjoint (`forbidden_collapses_audit`). Separately, the `10` relational dimensions of `Whole.reveal_ten_dimensions` (`1_Nominal` through `10_Horizonal`) are multi-measure carrier projections (with `8_Conditional` keeping void counts, one-sided bounds, and alias-pair counts separate), while `presentation_residuals_schema_audit` tracks `16` presentation-drift coordinates `R01..R16` (`15` fixed-point zero coordinates including `R12_erased_native_residual`, alongside positive `R08_presentation_multiplicity`). The authoritative terminology tables are [`OBJECT_TYPES.tsv`](OBJECT_TYPES.tsv) (`165` types) and [`TERMINOLOGY_TRANSITIONS.tsv`](TERMINOLOGY_TRANSITIONS.tsv) (`200` bridges), audited directly by `TerminologyTopologyEngine.audit_terminology_tables`.

---

## 2. Case Sensitivity, Script Boundaries & SI Conventions (`ISO 80000-2`)

1. **SI Prefix vs. Unit vs. Spacing (`ms / Ms / m s / M s`)**: Lowercase `m` denotes milli (`10^-3`) or metre, whereas uppercase `M` denotes mega (`10^6`) or molar/moment; space separation turns a single prefixed unit (`ms` = millisecond) into a product (`m s` = metre-second). Case folding cannot be applied unconditionally across scientific symbols.
2. **Latin–Greek 7-Bit Case Seams (`low7 = codepoint mod 128`)**:
   - In ASCII Latin (`'A'..'Z'`), case pairs satisfy both arithmetic `l - u = 32` (`+0x20`) and bitwise XOR `l ^ u = 0x20`.
   - Across Greek (`Α..Ω`), arithmetic `l - u = 32` persists on all `24` standard pairs, whereas bitwise XOR `l ^ u` equals `0x20` on `Α..Ο` (`15` letters), jumps to **`0x60`** across `Π..Ω` (`9` letters across the `U+03A0 -> U+03C0` bit-5 carry seam), and splits on word-final `ς` (`U+03C2`) to `l - u = 31` / `l ^ u = 0x61`.
   - Distinguishing `Σ` (summation) / `σ` (standard deviation, Boltzmann constant, Pauli matrix) / `ς` (word-final sigma), `Π` (product) / `π` (circle ratio) / `ϖ` (variant pi), `S` (entropy, siemens) / `s` (second), and `C` (coulomb, capacitance) / `c` (speed of light) preserves SI meaning without ambiguity.
3. **Hexadecimal Display vs. Group-Theoretic Invariance**: In base-10 affine wall $w = 9$ displayed modulo `16`, signed residues appear as hex glyphs `E = -2`, `D = -3`, `A = -6`, `C = -4`. Those glyphs are properties of the chosen `(w=9, mod 16)` chart, not invariants of arbitrary abelian walls $w \in G$.

---

## 3. Motion Register vs. Rest Register

Every outward mathematical sentence distinguishes trajectories from static identities by grammatical aspect:

- **Rest Register** (`is, has, equals, holds, commutes, partitions`, `lhs - rhs = 0`): Used whenever the grammatical subject is a fixed relation, quotient map, conservation identity ($U + E - M = 0$, $I - I^T = 0$), semigroup, or impossibility theorem. Never attribute temporal agency to a static matrix or invariant.
- **Motion Register** (`steps, lands, arrives, carries, crosses, flips`): Used strictly when the subject is a moving orbit $x_{t+1} = \tau(x_t)$, an iterative carry wave, a byte cursor advancing along a stream, or a stateful accumulation path.
- **Temporal, Epoch & Precedence Register**: Evolution parameters ($t$, $\tau_{\mathrm{prop}}$, $\tau_{\mathrm{th}}$, semigroup $s \ge 0$), composition precedence (`FIRST -> NEXT` whenever $[A, B] \neq 0$), static delay identities ($T_0 = \frac{T_g + T_\phi}{2}$, $P = \frac{T_g - T_\phi}{2}$), and conserved choreography balances ($s + \Delta x_h + 7\Delta W_h = 0$) remain in **Rest Register**, whereas signal propagation, retimed residual transport ($e + r + p$), bounded-jitter walks, and discrete slips take **Motion Register**; never equate evaluation precedence with physical elapsed duration.

---

## 4. Scope & Symbol-Introduction Discipline

Every theorem and executable check states the exact domain, modulus, interval bracket, or finite range proved (`1 <= k <= 500`, `0 <= nu <= 1`, `[lo, hi]`), and every mathematical symbol or specialized constant is explicitly defined in plain language before first formula appearance. Global statements that remain unproved simply stay unasserted without boolean denial flags or defensive disclaimer banners alongside proved finitary mathematics.
