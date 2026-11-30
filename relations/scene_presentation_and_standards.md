# Scene Architecture, Presentation Grammar & Formal Standards

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Relational Whole`](../axioms/relational_whole.md) · [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md) · Terminology: [Scenes, Negation & Standards](../terminology/GLOSSARY.md) (`R01–R16`) · Companion Engine: `ScenePresentationAndStandardsEngine` (`--audit-scene-contingency`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Every multi-view scene invites two pervasive category errors: reading a chart-level artifact (projected joins, flat ASCII case masks, orthographic depth loss, or normalized division by $|K|$) as an intrinsic property of the underlying carriers, and expecting pointwise consistency checks (pairwise table semijoins, raw topological boundary $\partial_1\partial_2 = 0$, or positive $2 \times 2$ minors) to guarantee global realizability. Keeping every view anchored on a shared carrier intersection makes those separations exact.

## 1. Situated Scene Grammar, Five Null-Place Archetypes & Domain-Normalization Guard

**Generating Core Faces:** [`Relational Whole`](../axioms/relational_whole.md) (Axiom I.6 six subdefinitions, mutual blocking & five archetypes), [`Residual Closure`](../axioms/residual_closure.md) (Safeguard 18).
**Space Bridged:** Between local marginal projections (`project-then-join`, normalized `U/|K|`) and carrier-anchored global conservation ($U + E = M$), guarding against `0/0` gauge division and 3-cell subgroup-order gaps (`xor_gap == 1`).

1. **Five-Archetype Null-Place Classification & Mutual Blocking Conservation:**
   - For situated carrier $K$, anchor $x \in K$, view subset $J \subseteq \Omega$, fiber $F_J(x) = [x]_{E(J)}$, shared irreducible fiber $H_\Omega(x) = [x]_{E(\Omega)}$, active span $M(x) = |K| - |H_\Omega(x)|$, remaining alias count $U(x; J) = |F_J(x)| - |H_\Omega(x)|$, and exterior exclusion count $E(x; J) = |K| - |F_J(x)|$, exact mutual blocking obeys
     $$U(x; J) + E(x; J) = M(x), \qquad \frac{U(x; J)}{M(x)} + \frac{E(x; J)}{M(x)} = 1 \quad (M(x) > 0),$$
     with strict **pure-gauge zero guard**: whenever $|H_\Omega(x)| = |K|$ ($M(x) = 0$), evaluation returns `(0, 0)` directly rather than dividing `0/0` or normalizing by $|K|$ (which conflates intrinsic gauge invariance with observation ambiguity).
   - Finite anchors partition exhaustively across five archetypes: `I` null exclusion ($E_{\max} = 0$), `II` free Cartesian product ($|N(\Omega)| = 0$), `III` uniform positive alias bundle ($\min U > 0$), `IV` mixed regular/singular stratum ($U_{\min} = 0 < U_{\max}$), and `V` intrinsic gauge nullspace ($|H_\Omega| > 1$).
2. **Join-Before-Projection & Four-Cell Subgroup-Order Obstruction (`xor_gap`):**
   - Joining tables before projecting satisfies $\pi_{AC}(R_{AB} \bowtie R_{BC}) \subseteq \pi_{AC}(R_{AB}) \bowtie \pi_{AC}(R_{BC})$, with strict inclusion whenever marginal projections drop shared join constraints (a 5-row joint table inflates to `9` pairs under project-then-join, fabricating `|N(R)| = 4` phantom states).
   - Indexing the four pairwise agreement/disagreement cells $(F_\varnothing, F_{\{1\}}, F_{\{0\}}, F_{\{0,1\}})$ over $\mathbb{F}_2^2$, because `3` never divides $4 = |\mathbb{F}_2^2|$, leaving one off-core cell empty (`U_2 = 0` strict refinement or `E_{12} = 0` full-union cover) forces exact closing gap `xor_gap == 1`, whereas 2-cell or 4-cell occupancy closes with `xor_gap == 0` (see also [`Polytemporal Retiming & Plural Jitter`](polytemporal_retiming_plural_jitter_and_differential_upgrades.md) §3 for the companion $3 \times 3$ Schur minor wall $\det M = -7/25 < 0$).

- **Reason:** Because $H_\Omega(x) \subseteq F_J(x) \subseteq K$, removing $H_\Omega(x)$ splits $K \setminus H_\Omega(x)$ disjointly into interior aliases and exterior exclusions; over $\mathbb{F}_2^2$, every subgroup has order dividing `4`, forbidding any 3-element XOR-closed cell set containing `0`.
- **Failing Twin:** Setting $M(x) = 0$ and normalizing $U/|K|$ on a constant gauge field fabricates positive ambiguity out of `0/0`, and projecting before joining manufactures phantom pairs invisible to marginal checks.

---

## 2. Presentation Parity Ladder, Unique Equivariant Section (`1 / 4,096`) & Slot Isolation

**Generating Core Faces:** [`Discrete Incidence`](../axioms/discrete_incidence.md) (base-free parity & `[8, 4, 4]` code), [`Source Substantiation`](../axioms/source_substantiation.md) (source-emitted addressing).
**Space Bridged:** Between rank-deficient check rows (`(15, 54, 57)` blinding bit `6`) and equivariant single-bit slot isolation (`1 / 4,096` cyclic-difference section and peer-safe masked updates).

1. **Rank-2 Degenerate vs. Rank-3 Proper Parity Repair:**
   - On 7-bit words, choosing check rows `(15, 54, 57)` creates linear dependence `15 ^ 54 == 57`, collapsing check rank from `3` to `2`, doubling kernel size from `16` to `32`, and blindfolding seat `6` (`0x40`) across all `128` inputs (`H(x ^ 0x40) == H(x)`). Replacing `57` by `108` (`(15, 54, 108)`) restores check rank `3`, kernel size `16`, and `7` distinct single-seat syndromes.
2. **Unique Cyclic-Difference-Equivariant Linear Section (`1 / 4,096`):**
   - For cyclic check map $H_{\mathrm{cyc}}$ generated by rows `(0x1D, 0x27, 0x4E)` (columns `1, 2, 4, 3, 6, 7, 5`, polynomial $1 + x + x^3$), there exist $16^3 = 4\,096$ linear right-inverse sections $s : \mathbb{F}_2^3 \hookrightarrow \mathbb{F}_2^7$ obeying $H_{\mathrm{cyc}}(s(u)) = u$. Requiring equivariance under cyclic difference $M(x) = x \oplus \operatorname{rotl}_7(x, 1)$ ($M(s(u)) = s(A(u))$) eliminates `4,095` non-canonical sections and isolates the **unique (`1 / 4,096`)** weight-4 section
     $$q_{\mathrm{sec}} = (\mathtt{0x00, 0x72, 0x65, 0x17, 0x4B, 0x39, 0x2E, 0x5C}),$$
     splitting all `64` even-weight 7-bit words into $E = (\ker H_{\mathrm{cyc}} \cap E) \oplus \operatorname{im}(q_{\mathrm{sec}})$ (`64 = 8 x 8`).
3. **Syndrome-Masked Single-Bit Slot Isolation:**
   - Splitting $\delta = \mathrm{slot} \oplus \mathrm{src} \in \mathbb{F}_2^7$ into syndrome $s = H(\delta)$, minimum-weight repair mask $\lambda = \ell(s)$, and equilibrium residual $u_{\ker} = \delta \oplus \lambda \in \ker H$, the masked update $\mathrm{slot}' = (\mathrm{slot} \mathbin{\&} \neg\lambda) \mathbin{|} (\mathrm{src} \mathbin{\&} \lambda)$ updates `0` bits on all `16` equilibrium codewords and at most `1` bit on all `112` off-codeword states with zero peer-bit clobber (`((slot ^ slot') & ~mask) == 0`).

- **Reason:** Three concurrent projective lines through one Fano point are linearly dependent, whereas a non-concurrent triangle spans $\mathbb{F}_2^3$; any two equivariant linear sections differ by $g : \mathbb{F}_2^3 \to \ker H_{\mathrm{cyc}}$ intertwining fixed-point-free $A$ with $M$, whose common kernel $\{0, \mathtt{0x7F}\}$ misses size-7 $A$-orbits and forces $g = 0$.
- **Failing Twin:** Retaining dependent check row `57` leaves bit `6` (`0x40`) permanently unobservable, omitting cyclic-difference equivariance leaves `4,095` arbitrary right inverses, and unmasked slot overwrites clobber up to `7` untouched peer bits.

---

## 3. Formal Engineering & Markup Standards (`B-Rep`, `3D Scene Graphs`, `ISO 80000`, `Parallel Markup`)

**Generating Core Faces:** [`Relational Whole`](../axioms/relational_whole.md) (typed sentinels & occurrence vs. state), [`Residual Closure`](../axioms/residual_closure.md) ($\partial_1\partial_2 = 0$), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) (dimensional nullspace).
**Space Bridged:** Between combinatorial/surface presentation (`B-Rep` $\partial_1\partial_2 = 0$, orthographic screen coordinates, typographic glyphs) and metric/semantic realizability (`w1..w6`, spotlight conservation $|H_\Omega| + U + E = |K|$).

1. **Cellular B-Rep Boundary Cancellation vs. Metric Realizability (`w5 = 10`):**
   - In exact boundary-representation modeling over oriented chains $C_0, C_1, C_2$, watertight boundary cancellation $\partial_1 \circ \partial_2 = 0$ (tetrahedron $V - E + F = 4 - 6 + 4 = 2$) and ordered 6-DOF datum frames `[A | B | C]` arrest `3 + 2 + 1 = 6` rigid degrees of freedom. Crucially, combinatorial closure $\partial_1(\text{loop}) = 0$ does not certify metric realizability: a closed 3-edge loop of lengths `(1, 1, 12)` has vanishing chain boundary yet violates the triangle inequality by $12 - (1 + 1) = 10$.
2. **3D Scene-Graph Instancing, Depth Kernel (`w4 = 1`) & Spotlight Conservation:**
   - Instancing one geometry template along distinct transform paths (`M_world = T_1 T_2 ... T_k`) directly separates shared geometry from situated occurrence, while orthographic projection $(x, y, z) \mapsto (x, y)$ introduces a 1-dimensional occluded depth kernel (`w4 = 1`). Inside a spotlight cone `(beamWidth, cutOffAngle)`, inner umbra (`angle <= beamWidth`, core $|H_\Omega|$), penumbra annulus (`beamWidth < angle < cutOffAngle`, unresolved aliases $U$), and exterior shadow (`angle >= cutOffAngle`, exclusions $E$) satisfy exact conservation $|H_\Omega| + U + E = |K|$ with $\Delta E = -\Delta U$.
3. **Typographic Posture, Dimensional Homogeneity & Six Presentation-vs.-Semantics Witnesses (`w1..w6`):**
   - Typographic posture carries an explicit type tag (upright Roman operators/units/differential $\mathrm{d}$ vs. italic variables vs. bold tensors), while parallel markup pairs presentation trees with semantic content trees across shared occurrences (`join-then-project`) and preserves four invisible operators (`U+2061..2064`: application, invisible times, invisible separator, invisible plus). Six falsification witnesses separate surface presentation from coupled semantics:
     - `w1 = 1`: scale covariance shift $\operatorname{cov}(2s, s) - \operatorname{cov}(s, s) = 1$;
     - `w2 = 0`: ASCII posture collision (`'d' - 'd' = 0`, $(+1)^2 - (-1)^2 = 0$);
     - `w3 = 2`: quadratic basepoint defect $(L + N)^2 - L^2 - N^2 = 2 L N = 2$ at $(1, 1)$;
     - `w4 = 1`: orthographic depth kernel $\dim \ker((x, y, z) \mapsto (x, y)) = 1$;
     - `w5 = 10`: closed `(1, 1, 12)` topological loop metric excess `10`;
     - `w6 = 3`: disjunctive route `(P or Q_0) -> R = 1` leaving `3` compatible states (`U = 2` aliases) until content semantics intersects both branches.

- **Reason:** Cellular boundary operators check signed incidence over $\mathbb{Z}$ without metric distance checks, planar projection erases the orthogonal $z$-fiber, and surface glyph tokens drop multiplicative, posture, and semantic-branch distinctions retained by parallel content trees.
- **Failing Twin:** Accepting topological loop closure on edges `(1, 1, 12)` as a metric triangle fabricates excess `10`, and intersecting orthographic screen points $(x, y)$ merges distinct 3D anchors $(x, y, z_1) \neq (x, y, z_2)$.

---

## 4. Cross-Script Case-Seam Carry, Unimodular $H_{16}$, Five $D = r = 3$ Locks & `CROSS`

**Generating Core Faces:** [`Discrete Incidence`](../axioms/discrete_incidence.md) (tight packing & parity), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (polynomial dimension ratios), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) (unimodular integer determinants).
**Space Bridged:** Between Unicode/SI bit-level carry seams (`0x20 -> 0x60`, `"Ms"` vs. `"m s"`) and unimodular integer structure ($|\det H_{16}| = 1$, five $D = r = 3$ locks, and the 16-operation `CROSS` operator).

1. **Cross-Script Case-Seam Carry (`0x20 -> 0x60`), SI Case-Space Square & Morphology Shift:**
   - Across ASCII `A..Z / a..z` and pre-seam Greek `U+0391..039F`, lowercase and uppercase satisfy both `lower - upper == 32` and `lower ^ upper == 0x20` (zero bit-5 carry). At `U+03A0 / U+03C0` ($\Pi / \pi$), bit-5 carries into bit-6 so arithmetic separation stays `32` while bitwise XOR jumps to **`0x60 = 96`** (with final sigma `U+03C2` vs. `U+03A3` shifting to difference `31` and XOR `0x61`, `'a'`).
   - On raw byte XOR folds, SI megasecond `"Ms"` ($10^6\,\mathrm{s}$) collides identically with metre-second `"m s"` (`0x4D ^ 0x73 == 0x6D ^ 0x20 ^ 0x73 == 0x3E`), proving raw byte folds cannot parse dimensional units; across arbitrary ASCII stems, morphology difference satisfies `XOR(STEM + "ING") ^ XOR(STEM + "ED") == 0x41` (`'A'`; lowercase `'a'`).
2. **Sixteen-Place Unimodular Matrix $H_{16}$ With `n = 0` Nullspace Guard:**
   - Over ordered labels `(1, 2, ..., 15, 0)`, stacking `4` binary bit rows, `6` prime-valuation rows ($p \in \{2, 3, 5, 7, 11, 13\}$), and `6` explicit composite/zero indicator rows (`9, 10, 12, 14, 15, 0`) produces a $16 \times 16$ integer matrix with exact unimodular determinant $|\det H_{16}| = 1$.
3. **Five Integer Locks Isolating $D = r = 3$ & `[8, 4, 4]` Ternary Coset-Sum Identity:**
   - Five polynomial equations isolate $D = r = 3$ uniquely (using cyclotomic evaluations $\Psi_k(D) = \Phi_k(D)$): (i) $2^{r-1} - 1 = r \iff r = 3$; (ii) $2D + 1 = \Psi_6(D) = D^2 - D + 1 \iff D = 3$; (iii) $D^5 + \Psi_6(D) = \Psi_3(D)^2 + D^4 \iff D = 3$ (`243 + 7 = 169 + 81 = 250`); (iv) $\Psi_3(D)\Psi_4(D) + \Psi_6(D) = (\Psi_3(D) - D)\Psi_3(D) + (2D + 1) \iff D = 3$ (`13 * 10 + 7 = 137`); and (v) projective divisor lock $\tau(q^r - q) = (q^r - 1)/(q - 1) - r$ isolating `{(2, 3), (13, 2), (25, 2)}` ([`Arithmetic & Cyclotomy`](arithmetic_cyclotomy_and_transducers.md) §2). Across the `16` cosets of `[8, 4, 4]`, ternary weight sums $\sum_{v \in C_{p, s}} 3^{\operatorname{wt}(v)}$ equal **`7,696`** on `(0, 0)`, **`3,600`** on each of `7` even non-code cosets, and **`4,080`** on each of `8` odd cosets, conserving $7\,696 + 7(3\,600) + 8(4\,080) = 65\,536 = 4^8$ ([`Collatz Affine Transport`](collatz_affine_transport_and_carry_order.md)).
4. **Unified 16-Operation Prefix-Carry `CROSS` Operator & Support-Restricted Pair Orientation:**
   - Letting $P = a \oplus b$, $G = a \mathbin{\&} b$, parallel prefix carry $C = \mathrm{carry}(a, b)$, and width mask $M = 2^w - 1$, the single four-mask formula
     $$\mathrm{CROSS}(L_p, L_g, L_c, L_n;\, a, b) = (P \mathbin{\&} L_p) \oplus (G \mathbin{\&} L_g) \oplus (((C \ll 1) \mathbin{\&} M) \mathbin{\&} L_c) \oplus L_n$$
     unifies `XOR = (M,0,0,0)`, `AND = (0,M,0,0)`, `OR = (M,M,0,0)`, `ADD = (M,0,M,0)`, `SUB = ~CROSS(M,0,M,0; ~a, b)`, and all `11` remaining Boolean/additive crossings. Given $(h, k) = (a \mathbin{\&} b,\; a \oplus b)$, only $\operatorname{wt}(k)$ orientation bits $s = a \mathbin{\&} k$ recover $(a, b) = (h \oplus s,\; h \oplus (k \oplus s))$ losslessly (hardware carriers cross-linked in [`Silicon Bit Routing`](silicon_bit_routing_and_carriers.md) §4).

- **Reason:** Because `'M' ^ 'm' = 0x20 = ' '`, raw ASCII XOR folds cancel unit spaces into prefix letters, and `CROSS` expresses all 16 bitwise/additive crossings via four orthogonal bit-plane masks; in $H_{16}$, explicitly guarding `n = 0` prevents an all-zero column in bit/prime-valuation rows.
- **Failing Twin:** Equating arithmetic offset `32` with XOR `0x20` breaks at the Greek $\Pi/\pi$ carry seam (`0x60 = 96`), dropping the terminal `n = 0` indicator collapses $\det H_{16} \to 0$, evaluating `(25, 2)` over $\mathbb{Z}/25\mathbb{Z}$ instead of $\mathbb{F}_{25}$ breaks projective independence via $5 \cdot 5 \equiv 0$, and clearing the carry mask in `CROSS` breaks multi-bit addition (`0x0F + 0x01 = 0x10 != 0x0E`).
