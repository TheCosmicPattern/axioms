# Polytemporal Retiming, Plural Jitter & Differential Syndrome Upgrades

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md) · [`Residual Closure`](../axioms/residual_closure.md) · [`Terminal Return`](../axioms/terminal_return_and_continuation.md) · [`Typed Functors`](../axioms/typed_categories_and_functoriality.md) · Terminology: [Codes, Chirality & Plural Jitter](../terminology/GLOSSARY.md) (`TR41`–`TR180`) · Cross-Links: [Finite Geometry](finite_geometry_and_cyclic_transfers.md) · [Codes & Trace Algebra](codes_trace_algebra_and_combinatorics.md) · [Silicon Bit Routing](silicon_bit_routing_and_carriers.md) · [Time, Timing & Choreography](time_timing_rhythm_and_coupled_choreography.md) · Companion Engine: `DifferentialSyndromeAndRetimingEngine`, `TemporalRhythmAndChoreographyEngine` (`--audit-differential-upgrades`, `--audit-timing-rhythm`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Multi-channel streams require preserving ordered residuals, syndrome coset differences, covariance Schur structure, quantizer accumulator ordering, oriented 4-point chirality determinants, and exact unit-order census laws. Each discrepancy acts as a localized syndrome rather than discardable noise. Static algebraic identities hold in the **rest register**, while dither keys, integrator flushes, gap insertions, and helical steps evolve in the **motion register**.

## 1. Five-Layer Canonical $RM(1,3)$ Hierarchy, 32,640 Rescue & Dual CRC-32 Pulse

1. **Canonical Self-Dual $RM(1,3)$ vs. Bit-Permuted Twin & 128 Horizon Charts:**
   - The canonical extended Hamming code $RM(1, 3) \subset \mathbb{F}_2^8$ is self-dual with check/generator rows `(0xFF, 0xAA, 0xCC, 0xF0)` (spanning `0x0F, 0x33, 0x55, 0x96`). Puncturing bit $0$ yields the 16-word kernel $\ker(\mathtt{0x55}, \mathtt{0x66}, \mathtt{0x78}) = [7, 4, 3]_2$, whereas bit-permuted Turyn companion code `span(0x8E, 0x4D, 0x2B, 0x17)` occupies a distinct subspace while sharing invariance under all eight XOR coordinate relabelings $\tau_h(i) = i \oplus h$ ($16 \text{ codewords} \times 8 \text{ horizons} = 128 \text{ charts}$).
2. **All-Seven Single-Bit Collapse vs. Weight-2 Folding & Exhaustive `32,640` Rescue:**
   - Over $\mathbb{Z}$, $[7, 4, 3]_2$ syndrome addition breaks integer additivity (`59/64` pairs), collapses every single weight-1 error $2^j$ (`7/7`), and folds weight-2 perturbations onto single-bit leaders while $RM(1, 3)$ partitions its `28` weight-2 pairs into `7` touching bit $0$ and `21` inside $\{1, \dots, 7\}$. Across all `32,640` pairs `(even-parity tx, rx != tx)`, syndrome-zero tests miss `1,920` nonzero $RM(1, 3)$ codeword slips, naive single-leader decoding recovers only `1,920 / 32,640` (`30,720` missed), whereas lane-occupancy decoding via an 8-bit $\mathbb{F}_2$ dual-channel `(info4 << 4) | syn4` inverse (`info4` 4-bit payload nibble, `syn4` 4-bit `(p8, s7)` check tuple) rescues **`32,640 / 32,640`** transitions.
3. **Dual IEEE CRC-32 & Castagnoli CRC-32C Differential Pulse + Affine Linearity:**
   - Letting `fcrc` and `aft_crc` denote forward and byte-reversed IEEE CRC-32 (`0xEDB88320`) and `fcrcc` denote forward Castagnoli CRC-32C (`0x82F63B78`), differentials `arrow = fcrc ^ aft_crc` and `jitter = fcrc ^ fcrcc` obey the $\mathbb{F}_2$ triangle identity `arrow ^ jitter == aft_crc ^ fcrcc`, separate transposed streams on non-palindromes while equating palindromes (`b"ABCCBA"`), and satisfy 3-term affine linearity `crc(a ^ b) == crc(a) ^ crc(b) ^ crc(0)`.

- **Reason:** Bit-0 puncturing aligns $RM(1, 3)$ onto $[7, 4, 3]_2$ while nonzero codewords share syndrome `0`; retaining dual lane coordinates and cross-polynomial CRC differentials separates genuine identity from byte reversal and codeword slip ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Residual Closure`](../axioms/residual_closure.md)).
- **Space Bridged:** Bridges single-leader syndrome decoding (`30,720` missed transitions) and dual-channel `(info4 << 4) | syn4` rescue (`32,640 / 32,640`) alongside forward/reversed dual-polynomial CRC-32 differentials.
- **Failing Twin:** Equating $\ker(\mathtt{0x55}, \mathtt{0x66}, \mathtt{0x78})$ with bit-0 projection of `span(0x8E, 0x4D, 0x2B, 0x17)`, relying on syndrome-zero checks (`1,920` blind slips), or using single-leader decoding (`30,720` misses) fails recovery.

---

## 2. Turyn $[24, 12, 8]$ Golay Lift & 420-Move Gap-Aligned Boundary Derivative

1. **Twinned Turyn $[24, 12, 8]$ Golay Lift vs. Same-Code Collapse:**
   - Gluing reversed twin $[8, 4, 4]$ subcodes $C_A = \mathrm{span}(\mathtt{0x8E}, \mathtt{0x4D}, \mathtt{0x2B}, \mathtt{0x17})$ and $C_B = \mathrm{span}(\mathtt{0x1E}, \mathtt{0x8D}, \mathtt{0x4B}, \mathtt{0x27})$ ($|C_A \cap C_B| = 2$) via $(b \oplus x,\, c \oplus x,\, b \oplus c \oplus x)$ ($b, c \in C_B$, $x \in C_A$) constructs all `4,096` codewords of the extended binary Golay code $[24, 12, 8]$ with minimum nonzero Hamming weight $d_{\min} = 8$.
2. **420-Move Gap-Aligned Kernel Insertion & Addressed Boundary Derivative:**
   - A byte flip at index `1` of a 4-byte stream propagates forward across prefix-XOR indices `(1, 2, 3)`, whereas addressed discrete derivative $D_i = P_i \oplus P_{i-1}$ ($D_0 = P_0$) pinpoints exact coordinate `(1,)` and separates `(65, 66)` from `(66, 65)`. Across all `28` pairs $0 \le k < l \le 7$ of an 8-byte carrier and all `15` nonzero $[7, 4, 3]_2$ kernel bytes (`syn7(b_ker) == 0`, including `0x2A`), inserting `b_ker` at $k$ and $l$ (`420 / 420` moves) leaves terminal XOR $P_7$ and pointwise $\operatorname{syn}_7(P_j)$ unchanged while exposing `b_ker` across `[k, l]` boundaries (symmetric under $k \leftrightarrow l$ exchange and canceling same-index `[p, p]` flips unless sub-gap order is tracked).

- **Reason:** Zero-syndrome kernel bytes pass linear parity readers unseen and interior pairs telescope out of terminal prefix XORs until addressed first-difference operators extract local jump support ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Residual Closure`](../axioms/residual_closure.md); see [`Codes & Trace Algebra`](codes_trace_algebra_and_combinatorics.md)).
- **Space Bridged:** Bridges twinned $[8, 4, 4]$ Turyn gluing onto Golay $[24, 12, 8]$ ($d_{\min} = 8$) and terminal prefix-XOR blindness vs. addressed boundary derivatives across all `420` kernel-byte insertions.
- **Failing Twin:** Filling all three Turyn blocks with one subcode $C_A$ creates weight-4 codewords such as $(x, 0, 0)$ ($d_{\min} = 4 < 8$), and terminal XOR checks miss all `420` kernel-byte pair insertions.

---

## 3. Plural Jitter, Whole Display Ablation, Schur Minors & Exact Pseudoinverse

1. **Four Unmerged Jitter Regimes & Interference Beat:**
   - Bounded registration jitter ($|\sum d_k| \le 2J$) separates structurally from secular drift ($\pm 2J$ exceeded), zero-syndrome $[7, 4, 3]_2$ codeword slips, and rational detuned phases $\phi_1(n) = n$, $\phi_2(n) = \frac{11}{10} n$, whose exact integer interference crossings arrive at $n \in \{10, 20\}$.
2. **Whole Display Ablation vs. Leaky Projection:**
   - Retaining tuple $(J_{\mathrm{acq}}, J_{\mathrm{enc}}, J_{\mathrm{medium}}, J_{\mathrm{display}})$ inside `Whole` across three display perturbations and two medium states proves exact physical determinacy $\mathrm{defect}([\mathrm{acq}, \mathrm{enc}, \mathrm{medium}] \to \mathrm{phys}) = 0$, whereas leaking display channel `j_display` (`leaky`) or omitting `j_medium` yields strictly positive distinction defects.
3. **Pairwise-vs.-Joint Schur Minor Failure & Column-Space-Consistent Rank-1 Pseudoinverse:**
   - Positive $2 \times 2$ principal minors $1 - (4/5)^2 = 9/25 > 0$ never guarantee global $3 \times 3$ Schur positivity: with equal off-diagonal couplings `-4/5` against orthogonal covariates, joint Schur complement drops to $1 - 16/25 - 16/25 = -7/25 < 0$, whereas balanced couplings `-1/2` stay positive at $1 - 1/4 - 1/4 = 1/2 > 0$ (companion witness in [`Scene Presentation & Standards`](scene_presentation_and_standards.md) §1 and symmetric `-3/4` form in [`Continuum Transfer`](continuum_transfer_and_operational_routing.md) §5). On rank-1 covariance $C_F = u u^T$ ($u = (1, 2)^T$), Moore–Penrose pseudoinverse $C_F^+ = C_F / 25$ preserves column-space consistency $V - C_F C_F^+ V = 0$ and idempotence with zero Tikhonov bias ($\frac{25}{25 + \varepsilon} \neq 1$).

- **Reason:** Marginal $2 \times 2$ determinants ignore quadratic cross-drain against simultaneous orthogonal predictors, and regularization $\varepsilon > 0$ damps well-resolved directions away from unit eigenvalue ([`Relational Whole`](../axioms/relational_whole.md), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md)).
- **Space Bridged:** Bridges four unmerged jitter regimes, display-channel ablation in `Whole`, pairwise vs. joint $3 \times 3$ Schur positivity, and exact rank-1 Moore–Penrose inversion without Tikhonov shrinkage bias.
- **Failing Twin:** Inferring $3 \times 3$ Schur positivity (`-7/25 < 0`) from $2 \times 2$ minors (`9/25 > 0`), leaking `J_display` into physical invariants, or adding Tikhonov shift $\varepsilon = 1$ ($\frac{25}{26} \neq 1$) breaks exact reconstruction.

---

## 4. Schuchman Dither, `SIGMA-then-DELTA` & Three-Way Delayed Sign-Flip Flush

1. **Exhaustive `16,384`-Pair Schuchman Dither & `SIGMA-then-DELTA` Quantizer Bounds:**
   - Across all `128 x 128 = 16,384` state–key pairs in $\mathbb{F}_2^7$, exact XOR dither $t = x \oplus k,\, r = t \oplus k = x$ eliminates key distortion completely. Ordering accumulation prior to 1-bit quantization and feedback (`v += x`, quantize $y \in \{-1, 0, 1\}$, `v -= y`) keeps $|v_n| \le 1$ and cumulative sum error $|\sum x - \sum y| \le 2$ across unipolar (`x = 3/7`) and bipolar (`+3/7`, `-2/5`) sequences from nonzero $v_0$, contrasting with open-loop drift (`v_70 = 30`) and repeating a 1-bit quantizer update twice per input sample without advancing the reference (`2x` low-frequency DC gain error vs. exact `1x` average; hardware guard cross-linked in [`Silicon Bit Routing`](silicon_bit_routing_and_carriers.md) §5).
2. **Three-Way Delayed Feedback Flush Ablation ($\tau = 4,\, g = 17/25,\, e_0 = 540$):**
   - Along 48 steps of integer delayed recurrence $p = e - \lfloor 17 e_{k - \tau}/25 \rfloor$ (truncated toward zero, proportional feedback `prop = p - e`):
     - Uncompensated recursion diverges rapidly (`max|e| > 5,000`);
     - `5/6` contraction without clearing the delay buffer leaves persistent oscillation (`|e_48| = 2,470`);
     - Sign-flip buffer flush without `5/6` contraction halts instability (`|e_48| = 7`) without asymptotic zeroing;
     - Combining sign-flip buffer flush (`prop * e < 0`) with `5/6` contraction converges strictly to `0` (`5` flushes triggered).
3. **Numerical Semigroup $\langle 7, 10 \rangle$ vs. Constant-Grain Greedy Dispatch Control:**
   - Semigroup $\langle 7, 10 \rangle$ has Frobenius number $g(7, 10) = 53$ and Sylvester gap count $\Sigma(7, 10) = 27$ (central antisymmetry $P(v) + P(53 - v) = 1$ in [`Codes & Trace Algebra`](codes_trace_algebra_and_combinatorics.md) §5). Greedy load balancing over paired targets achieves low skew (`21/20 < 23/20`) even on uniform grain size `8`, blocking false attribution of generic greedy balance to $\langle 7, 10 \rangle$ Frobenius symmetry.

- **Reason:** Flushing stale buffer energy at sign zero-crossings eliminates phase-lag sign reversal so contraction acts without phase inversion, while constant-grain control isolates algorithmic balance from additive number theory ([`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md), [`Residual Closure`](../axioms/residual_closure.md)).
- **Space Bridged:** Bridges XOR Schuchman dither, ordered `SIGMA-then-DELTA` quantization, sign-flip delay-buffer flushing, and constant-grain attribution controls separating algorithmic balance from semigroup symmetry.
- **Failing Twin:** Applying `5/6` contraction without flushing stale delayed state (`|e_48| = 2,470`), double-pulsing the 1-bit quantizer for `2x` DC error, or attributing greedy skew `21/20` to Frobenius complementarity without constant-grain control fails attribution checks.

---

## 5. Single-Bit Coset Peak, Pythagorean Helix Chirality & Unit-Order Identities

1. **Exhaustive Coset-Leader Decoding Peak & Triadic Dissent:**
   - Testing all `16 x 128 = 2,048` pairs $(c, e) \in [7, 4, 3]_2 \times \mathbb{F}_2^7$ over Hamming weights $d \in \{0, \dots, 7\}$ confirms exact unique error recovery fraction `(0, 1, 0, 0, 0, 0, 0, 0)` peaking strictly at $d = 1$. Meanwhile, `(b ^ 0x80) ^ 0x80 == b` holds on all `256` bytes while triadic XOR closure on `(0x12, 0x34, 0x3F)` leaves nontrivial dissent `0x19 != 0`.
2. **Pythagorean Constant-Torsion Helix Tumbling ($\Xi_h$) & Four Unequal Transformations:**
   - Under rational rotation $R = \frac{1}{5}\bigl(\begin{smallmatrix} 3 & -4 \\ 4 & 3 \end{smallmatrix}\bigr)$ along integer helix $\gamma(k) = (x_k, y_k, k) \in \mathbb{Q}^3$, the 4-point determinant
     $$\Xi_h[\gamma](t) = \det\bigl(\gamma(t + h) - \gamma(t),\; \gamma(t + 2h) - \gamma(t),\; \gamma(t + 3h) - \gamma(t)\bigr)$$
     flips orientation sign purely from step stride $h$ at constant torsion: stride $h = 1$ gives $\Xi_1 = +64/125 > 0$, whereas stride $h = 4$ gives $\Xi_4 = -7{,}134{,}511{,}104 / 244{,}140{,}625 < 0$ (invisible to unsigned inner products). Ambient reflection ($\operatorname{diag}(1, -1, 1)$, negating $\Xi_h$), parameter reversal ($t \mapsto -t$, preserving $\Xi_1$), route permutation, and physical clock mapping remain strictly distinct operations.
3. **Unit-Group Order-Census Identities ($J_{\mathrm{closed}}, J_{\mathrm{open}}$) & Composite Counterexample:**
   - Across reduced residues modulo $n$ ($2 \le n \le 30$) up to Carmichael exponent $\lambda(n)$ with element-order counts $r_n(k) = |\{a \in (\mathbb{Z}/n\mathbb{Z})^\times : \operatorname{ord}_n(a) = k\}|$, total open-path variation $J_{\mathrm{open}}(n) = \sum_{k=1}^{\lambda(n)-1} |r_n(k+1) - r_n(k)|$ and closed-cycle variation $J_{\mathrm{closed}}(n) = J_{\mathrm{open}}(n) + r_n(1) + r_n(\lambda(n))$ obey
     $$J_{\mathrm{closed}}(n) = 2\varphi(n) - 2\sum_{k=1}^{\lambda(n)-1} \min\bigl(r_n(k),\, r_n(k+1)\bigr) \in 2\mathbb{Z}, \qquad J_{\mathrm{closed}}(n) - J_{\mathrm{open}}(n) - 1 = r_n(\lambda(n)),$$
     yielding `(2, 2, 2, 6, 2, 8, 6, 8, 6, 18, 6, 16)` ($2 \le n \le 13$). On odd primes $p$, maximal elements satisfy $r_p(p - 1) = \varphi(p - 1)$, whereas non-cyclic modulus $n = 8$ breaks both prime relations (`r_8(2) = 3 != phi(2) = 1` and `r_8(7) = 0 != phi(7) = 6`), while `Whole` preserves contrast fibers `(+4, -4)` with defect `2` prior to pooling.

- **Reason:** Discrete step size $h$ aliases helical angular rotation past $\pi$, reversing oriented simplex volume without varying local torsion; $r_n(1) = 1$ bridges $J_{\mathrm{open}}(n)$ to $J_{\mathrm{closed}}(n)$ identically ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md); see [`Finite Geometry`](finite_geometry_and_cyclic_transfers.md)).
- **Space Bridged:** Bridges single-bit `[7, 4, 3]_2` coset decoding peaks, discrete-stride helical chirality inversion ($\Xi_1 > 0$ vs. $\Xi_4 < 0$), and cyclic vs. non-cyclic unit-group order variation ($J_{\mathrm{closed}} - J_{\mathrm{open}} - 1 = r_n(\lambda(n))$).
- **Failing Twin:** Using unsigned dot products to separate mirror chirality, equating constant differential torsion with constant signed $\Xi_h$ across strides, or applying $r_p(d) = \varphi(d)$ to non-cyclic $n = 8$ at $d = 2$ (`3 != 1`) or $d = 7$ (`0 != 6`) fails immediately.
