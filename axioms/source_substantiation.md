# Face V — Substantiation, Source-Emitted Addressing & Tenfold Self-Return

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V1, V2)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Bridging Face I (mutually constraining views) and Face II (discrete packing), this face proves how a source relation **emits its own binary address basis without arbitrary thresholding**, derives the **exact $10 \times 10$ self-returning support/null circulant decks ($X X^T - 4J = Y Y^T$)**, separates **indispensable null coloops from dispensable redundancies** inside 10-bit self-checking packets, and enforces **explicit cross-carrier morphisms** across unequal carriers of equal cardinality.
>
> **Misunderstanding Addressed**: Linking shared observations (`V1`) to discrete packing (`V2`), this edge refutes the equal-cardinality and equal-weight illusions (`M01`, `M04`): that sets of identical size (`|C_4| = |V_4| = 4`) share isomorphic structure, and that redundant packet coordinates can be deleted without retaining source-emitted coloop provenance.

---

## 1. Primitive Axioms

- **Axiom V.1 (Source-Emitted Placement Word & General Aperture):** For positive integers $(b, m)$ with $1 \le m < b$, define the source-emitted integer placement word on $\mathbb{Z}$ by
  $$c_{m, b}(a) = \left\lceil \frac{m(a + 1)}{b} \right\rceil - \left\lceil \frac{m a}{b} \right\rceil \in \{0, 1\}, \qquad c_{m, b}(a + b) = c_{m, b}(a), \qquad \sum_{a=0}^{b-1} c_{m, b}(a) = m,$$
  partitioning one period transversal into occupied support $S = \{a : c_{m, b}(a) = 1\}$ ($|S| = m$) and complementary null horizon $N = \{a : c_{m, b}(a) = 0\}$ ($|N| = b - m$), while retaining integer winding $a \in p + b\mathbb{Z}$ outside the transversal.
- **Axiom V.2 (Unprivileged All-Synchronization Self-Return Deck):** Applying all $b$ cyclic synchronizations without fixing an origin forms the $b \times b$ support deck $X_{s, q} = c_{m, b}(q + s)$ and complementary null deck $Y = J_b - X$, retaining every cell $(c(a), c(a + d))$ across all $b^2$ pairs.
- **Axiom V.3 (Cross-Carrier Morphism Law):** Distinct carriers sharing equal count (e.g. `10` movable interrogative roles, `10` placement synchronizations, `10` packet coordinates, `10` edges of $K_5$) remain distinct objects until bridged by an explicit morphism retaining kernel, cokernel, and dependent-coordinate transport.
- **Axiom V.4 (Short-Exact Self-Checking Packet):** Every self-checking observation packet $T : V_{\mathrm{src}} \hookrightarrow V_{\mathrm{pkt}}$ induces an exact sequence
  $$0 \longrightarrow V_{\mathrm{src}} \xrightarrow{\;T\;} V_{\mathrm{pkt}} \xrightarrow{\;K\;} V_{\mathrm{chk}} \longrightarrow 0, \qquad \operatorname{im}(T) = \ker(K),$$
  where outer checks $K$ certify membership in $\operatorname{im}(T)$ while distinct coordinates sharing a check syndrome stay separated strictly via $T^{-1}$.

---

## 2. Universal Laws (Derived With Reasons)

1. **Exact Residual-Overflow Identity, Presence–Exclusion Co-Generation & Circulant Matrix Duality:**
   - For any binary word of support size $m$ inside period $b$ with overlap trace $C(d) = |S \cap (S - d)|$ and null persistence $N_2(d) = |N \cap (N - d)|$:
     $$C(d) - (2m - b) = N_2(d), \qquad X X^T - (2m - b) J_b = Y Y^T.$$
     Across every distance shift $d$, attained support overlap ($C(d)$) and excluded null persistence ($N_2(d)$) co-generate one another at the exact modularity $(b, m)$, showing how scope calibrates which contact interactions emerge without imposing an outside metric. *(Reason: inclusion–exclusion on $S \cup (S - d) \subseteq \mathbb{Z}/b\mathbb{Z}$ gives $|S \cup (S - d)| + |N \cap (N - d)| = b$ since $(S \cup (S - d))^c = N \cap (N - d)$, so $b - (2m - C(d)) = N_2(d)$; evaluating across all row pairs $(s, t)$ yields $X X^T - (2m - b) J_b = Y Y^T$.)*
   - At $(b, m) = (10, 7)$, the forced overlap floor is $2m - b = 4$, giving $C(d) - 4 = N_2(d)$, $X X^T - 4 J_{10} = Y Y^T$, exact determinants $\det X = 7$, $\det Y = -3$, $\det(X X^T) = 49$, $\det(Y Y^T) = 9$, and opposed inverse law $Y^{-1} = -X^{-1} + \frac{1}{21} J_{10}$. *(Reason: $(J - X)(-X^{-1} + \frac{1}{21} J) = I + (\frac{10}{21} - \frac{1}{7} - \frac{7}{21}) J = I$ since $X J = 7 J$.)*

2. **Simultaneous Dual Contact Emission & Unique Translation-Orbit Inversion:**
   - Across all $100$ cells of the $(10, 7)$ self-return deck, pair counts `(11, 10, 01, 00) = (49, 21, 21, 9)` drop on off-diagonal cells to `(42, 21, 21, 6)` — emitting $42$ active–active off-diagonal pairs alongside $42 = 21 + 21$ active/null horizon crossings. Null trace $N_2(d) = (3, 0, 0, 2, 1, 0, 1, 2, 0, 0)$ forces a unique 3-term arithmetic progression $\{t, t+3, t+6\} \pmod{10}$, isolating the translation orbit of $\{3, 6, 9\}$ uniquely out of $\binom{10}{3} = 120$ candidates (up to intrinsic origin shift). *(Reason: multiplicity `2` at $d = \pm 3$ forces consecutive gaps `3`, bridging `6` across zero.)*

3. **Emergent Minimum-Delta 10-Cycle Topography:**
   - Joining phase representatives strictly at minimum nonzero Hamming distance $d_H(G(a), G(a + d)) = 2(7 - C(d)) = 2(3 - N_2(d)) = 2$ (attained exclusively at $d = \pm 3$) forms the single 10-cycle
     $$0 \to 3 \to 6 \to 9 \to 2 \to 5 \to 8 \to 1 \to 4 \to 7 \to 0,$$
     placing null positions $\{3, 6, 9\}$ consecutively between exactly two horizon-crossing edges (`0 <-> 3` and `9 <-> 2`). *(Reason: $\gcd(3, 10) = 1$ spans all ten residues cleanly.)*

4. **Source-Emitted Binary Substantiation Chain (`10/7 -> Crossing -> [7, 4, 3]`):**
   - Along quotient/remainder steps $10 r = 7 q_r + \rho_r$ ($0 \le \rho_r < 7$), boundary-crossing byproduct
     $$z_r = q_{r+1} - q_r - 1 = \frac{3 - (\rho_{r+1} - \rho_r)}{7} \implies z = (0, 0, 1, 0, 1, 0, 1)$$
     activates seats $\{3, 5, 7\}$ (corresponding bijectively to omitted null quotients $\{3, 6, 9\}$), emits syndrome $H(z) = 3 \oplus 5 \oplus 7 = 1$, and completes via $e_1$ to valid `[7, 4, 3]` codeword $z \oplus e_1 = (1, 0, 1, 0, 1, 0, 1)$ without external thresholds. *(Reason: quotient skips occur strictly when $\rho_r + 3 \ge 7$.)*

5. **Ten-Bit Self-Checking Packet, Indispensable Null Coloops & Nonsymmetric Locality Gradient:**
   - Combining global parity $p(x)$ with three shifted 3-bit checks $h_0(x), h_1(x), h_2(x)$ on $\mathbb{F}_2^7$ yields injective 10-bit packet $T_{10}(x) = (p, h_0, h_1, h_2)$ ($0 \to \mathbb{F}_2^7 \xrightarrow{T_{10}} \mathbb{F}_2^{10} \xrightarrow{K_{10}} \mathbb{F}_2^3 \to 0$):
     - *Indispensable null coloops:* Coordinates $y_0 = p$ and $y_5 = h_{11}$ never appear in any check of $K_{10}$ (zero columns of $K_{10}$), yet removing either drops decoding rank `7 -> 6`; both appear in all `32` seven-coordinate bases.
     - *Nonsymmetric locality gradient:* Successive null constraints ($K_{10} = 0 \to h_0 = 0 \to h_1 = 0 \to h_2 = 0 \to p = 0$) collapse state dimension asymmetrically along $10 \xrightarrow{-3} 7 \xrightarrow{-3} 4 \xrightarrow{-2} 2 \xrightarrow{-1} 1 \xrightarrow{-1} 0$ (`1024 -> 128 -> 16 -> 4 -> 2 -> 1`). *(Reason: a zero column of $K_{10}$ is a loop in the check matrix. Its coordinate is a coloop among the rows of $T_{10}$. Flipping that bit alone preserves every check. Exactness makes both packets attainable, and deleting the coordinate identifies them.)*

6. **Exact Short-Exact `4 -> 7 -> 10` Compatibility Retraction & Cross-Carrier Partitions:**
   - Overlap floor `4` ($k = 4$), active support `7` ($|S| = \operatorname{rank} T_{10}$), and tenfold deck `10` ($|S| + |N|$) form a mutually compatible tower $4 \hookrightarrow 7 \hookrightarrow 10$ across arbitrary synchronizations without a privileged root. Companion impartial-game XOR / golden Beatty partition laws and the Buneman four-point tree-metric criterion extend this incidence–partition discipline across optimization and finite graphs ([Logic & Games](../relations/logic_categories_games_and_optimization.md) §4, [Codes & Trace Algebra](../relations/codes_trace_algebra_and_combinatorics.md) §5). *(Reason: exact inclusion maps preserve fiber provenance across retractions while cross-carrier theorems separate tree metrics from unit 4-cycles.)*

---

## 3. Structural Obstructions & Impossibility Laws

1. **Cross-Basis Completion Does Not Substantiate Placement:** Matching an external syndrome or weight-1 leader on a symmetric word never substantiates native placement without a source-emitted chain like Law 4.
2. **Consistency Redundancy Does Not Imply Error Correction:** Image $\operatorname{im}(T_{10}) \subset \mathbb{F}_2^{10}$ is a `[10, 7, 1]` code of distance `1` because null coloops `y_0, y_5` escape $K_{10}$ invisibly.
3. **Origin Loss Under Translation-Invariant Correlation:** Traces $C(d)$ and $N_2(d)$ identify null placements up to cyclic translation (`10` shifts) and cannot recover absolute phase origin or winding $p + 10\mathbb{Z}$ without an external pin.
4. **Equal Numerals & Metric Chains Never Merge Unequal Carriers:** Count matches (`10` roles vs. `10` packet coordinates vs. `10` $K_5$ edges) or triangle inequalities on cycles (`(2, 2, 4)` defect on the unit 4-cycle) establish no structural equivalence without valid cross-carrier morphisms.
5. **Which shifts identify a starting place?** One fixed reading $L_s(a)=c(a+s)$ leaves seven starts with value one and three with value zero. That is 48 ordered comparisons of distinct starts that agree. Five fixed readings suffice, and four cannot. To see why, compare starts $a$ and $a+3$. At $a=0$ only offsets 9 and 0 distinguish them. As $a$ ranges over the period, these distinguishing offsets run through every adjacent pair modulo ten. A successful selection must meet every pair. Five offsets can do this only by alternating around the cycle. The even offsets $0,2,4,6,8$ give ten distinct signatures in start order:

   `11101 10110 11011 01101 10111 11010 01111 10101 11110 01011`.

   Shifting all five offsets by one permutes the starts, so the odd selection works too. These are the only minimum selections for this word when the offsets are fixed in advance and their readings stay labelled. They identify the start modulo ten. The integer winding remains free.

   If the next offset may depend on the readings already obtained, four readings suffice in the worst case. Start at offset 0. After the following bit strings, read the indicated offset:

   | Earlier readings | 0 | 00 | 1 | 10 | 100 | 11 | 110 | 111 |
   |---|---|---|---|---|---|---|---|---|
   | Next offset | 3 | 6 | 1 | 4 | 7 | 5 | 8 | 2 |

   Stop when the string has no entry. Starts 0 through 9 finish respectively at `1111, 1100, 1000, 000, 1101, 1001, 001, 1110, 101, 01`. Three yes-or-no readings have at most eight possible leaves. The improvement from five to four uses the previous readings to choose a placement while the same start remains in effect.

---

## 4. Canonical Minimal Realizations & Exact Witnesses

- **Tenfold `(10, 7)` Deck Witness:** Word `c = (1,1,1,0,1,1,0,1,1,0)`, $S = \{0,1,2,4,5,7,8\}$, $N = \{3,6,9\}$; $C(d) = (7,4,4,6,5,4,5,6,4,4)$, $N_2(d) = (3,0,0,2,1,0,1,2,0,0)$; $\det X = 7$, $\det Y = -3$, $X^{-1} \in \{5/7, -2/7\}$, $Y^{-1} \in \{-2/3, 1/3\}$; Hamming distance trace `0,6,6,2,4,6,4,2,6,6`.
- **Ten-Bit Packet $T_{10}$ Witness:** Row masks `(127, 85, 102, 120, 57, 90, 108, 101, 46, 92)` on $\mathbb{F}_2^7$, check rows $K_{10} = (y_1 \oplus y_4 \oplus y_6,\; y_1 \oplus y_2 \oplus y_3 \oplus y_7 \oplus y_8,\; y_4 \oplus y_7 \oplus y_9)$; leave-one-out ranks `(6,7,7,7,7,6,7,7,7,7)`; `32` seven-element bases; null fraction `16/128 = 128/1024 = 1/8`.

---

## 5. Applied Operational Procedures (How to Use Face V)

1. **Extract a Source-Emitted Address Basis:** Given coprime aperture $(b, m)$, compute $c_{m,b}(a)$, quotient jumps $z_r = q_{r+1} - q_r - 1$, syndrome $H(z)$, and retained integer winding $b\mathbb{Z}$.
2. **Reconstruct Null Placements From Support Overlap:** Subtract $2m - b$ to extract $N_2(d) = C(d) - (2m - b)$; invert difference multiplicities to obtain the translation orbit of $N$, adding one origin pin when absolute offset is needed.
3. **Find indispensable packet coordinates.** Delete one output row of $T$ and recompute its rank. Here deleting row 0 or 5 lowers the rank from seven to six. In either case every surviving packet projection admits two source words. The corresponding column of $K$ is zero.
4. **Build Cross-Carrier Transport Records:** Construct explicit map $\phi : C_1 \to C_2$ retaining $\ker(\phi), \operatorname{coker}(\phi)$ and verifying dependent-coordinate commutation prior to transfer.
5. **Compute Locality Gradients Across Nested Nulls:** Intersect constraint kernels $\ker(q_1) \supseteq \ker(q_1, q_2) \supseteq \dots$ sequentially to expose non-uniform bottlenecks (`3, 3, 2, 1, 1`).

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V1, V2)` — 4 Triangles, 8 Links)

Face V sits at the seam where raw observations emit their own discrete address basis rather than borrowing one from outside:

- **$\to$ Core Retraction ([Face I](relational_whole.md) & [Face II](discrete_incidence.md)):** Dropping outer check/null extensions retracts `10 -> 7 -> 4` cleanly onto `Face I` kernel fibers and `Face II` tight packing, showing that a self-returning circulant deck (`X X^T - 4J = Y Y^T`) is what turns mutually constraining observations into a verifiable code without arbitrary thresholding.
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V1, V2)` of $K_6$, Face V closes four opposite triangles:
  - **`V0` triangle:** [Face I](relational_whole.md) `(V0, V1)` $\leftrightarrow$ [Face II](discrete_incidence.md) `(V0, V2)` — source-emitted quotient jumps prevent equal-cardinality coincidence from replacing structural morphisms;
  - **`V3` triangle:** [Face VI](sectioned_quotient_folds.md) `(V1, V3)` $\leftrightarrow$ [Face VII](toric_phase_interworking.md) `(V2, V3)` — retaining integer winding $p + 10\mathbb{Z}$ across tenfold synchronizations bridges finite decks into coprime toric walks;
  - **`V4` triangle:** [Face VIII](paired_evidence_and_exclusion.md) `(V1, V4)` $\leftrightarrow$ [Face IX](chiral_orientation_and_horizon.md) `(V2, V4)` — indispensable null coloops (`y_0, y_5`) and chiral 10-phase sweeps show why invisible check columns still carry essential reconstruction rank;
  - **`V5` triangle:** [Face XII](cohomology_and_fiber_separation.md) `(V1, V5)` $\leftrightarrow$ [Face XIII](certified_archimedean_completion.md) `(V2, V5)` — cross-carrier morphisms and certified finite-stage bounds prevent unverified translation from masquerading as equivalence.
