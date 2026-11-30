# Codes, Trace Algebra & Combinatorial Geometry

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md) · [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) · Terminology: [Coding Theory & Support](../terminology/GLOSSARY.md) (`TR08`, `TR21`, `TR25`, `TR29`) · Companion Engine: `TraceAlgebraAndCombinatorialCodeEngine`, `NominalAppositionAndResidualWordEngine` (`--audit-qary-code`, `--audit-stabilizer`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Linear error-correcting codes are often treated as lookup tables for dropping noise bits. Retaining the full syndrome coset, the non-invertible transition residual, and the underlying projective or poset geometry converts a lossy decoder into a bijective coordinate chart separating kernel symmetries from geometric torsion and metric realizability.

## 1. General $q$-ary Quotient-Residual Tomography, Opposed Telescoping & Loop Holonomy

**Space Bridged:** Between lossy syndrome decoding and lossless left-invertible holonomy $(g, d) = (A r, (B A - I) r)$, retaining the singular kernel $\ker(A)$ inside $d$ without assuming $A$ or $B$ is invertible.

1. **General $q$-ary Quotient-Residual Decomposition and Sharp Return Bound:**
   - Let $H$ be a parity-check matrix of a linear $[n, k, d]_q$ code over $\mathbb{F}_q$ (explicit witness: ternary $[4, 2, 3]_3$ over $\mathbb{F}_3$ with $3^2 = 9$ codewords in $3^4 = 81$ ambient words). Every ambient word $w \in \mathbb{F}_q^n$ splits uniquely into its decoded codeword projection $S(w)$ and minimum-weight syndrome residual $D(w) = w - S(w)$ satisfying $\operatorname{wt}(D(w)) \le \lfloor (d - 1)/2 \rfloor$ whenever tight packing holds. Across multi-step perturbation–correction walks, cumulative drift is bounded strictly by single-step correction radius plus the non-linear cocycle defect of each step.
   - **Reason:** Tight radius-1 sphere packing $(q^r - 1)/(q - 1) = n$ assigns each nonzero syndrome a unique scalar multiple of one coordinate vector ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Residual Closure`](../axioms/residual_closure.md)).
   - **Failing Twin:** Dropping a parity row or breaking pairwise column independence creates multiple minimum-weight coset leaders per syndrome, precluding unique decoding.

2. **Opposed Transition Telescope and Unconditional Loop-Return Holonomy:**
   - For arbitrary endomorphisms $A, B$ on a finite-dimensional module (with **no invertibility assumption** on $A$ or $B$), the opposed telescope expands identically as $A^n - B^n = \sum_{j=0}^{n-1} A^{n-1-j} (A - B) B^j$, and loop-return holonomy
     $$\operatorname{Hol}_{A, B}(r) = (g, \, d) = \bigl(A r, \, (B A - I) r\bigr)$$
     admits the **unconditional left inverse** $(g, d) \mapsto B g - d = B(A r) - (B A - I) r = r$, preserving $r$ losslessly even when $A$ is singular and $r \in \ker(A)$ (where $g = 0$ and $d = -r$ carries the entire state).
   - **Reason:** Associativity makes $B(A r) - (B A - I) r = r$ valid in every unital ring without inverting $A$ or $B$, storing the blind fiber $\ker(A)$ directly inside $d$ ([`Relational Whole`](../axioms/relational_whole.md), [`Residual Closure`](../axioms/residual_closure.md)).
   - **Failing Twin:** Discarding $d$ and trying to invert $g = A r$ alone collapses every nonzero $r \in \ker(A)$ irreversibly onto zero.

---

## 2. Cut–Cycle–Simplex Lock, Integer Carry 2-Cocycle & Unfilled-Cycle Topology

**Space Bridged:** Between binary $\mathbb{F}_2$ cut–cycle orthogonality on $K_6$ (`[15, 4, 8]_2` even-cut lock) and integral $\mathbb{Z}$-lattice lifting, exposing the $|\det| = 2$ torsion line `{3, 5, 6}` and the associative integer carry 2-cocycle $\kappa_{\mathbb{Z}}(s, t)$.

1. **Cut–Cycle–Simplex Intersection Lock ($k = r + 2$) and Complete Graph $K_6$:**
   - On the complete graph $K_n$ with $\binom{n}{2}$ edges over $\mathbb{F}_2$, cut space $\mathcal{C}^*$ (dimension $n - 1$) and cycle space $\mathcal{C}$ (dimension $\binom{n-1}{2}$) intersect nontrivially **if and only if** $n$ is even, with $\dim(\mathcal{C}^* \cap \mathcal{C}) = n - 2$ (cuts $\delta(S)$ with even $|S|$). At $n = 6$ ($15$ edges), $\mathcal{C}^*$ is the $[15, 5, 5]_2$ code (weight enumerator $1 + 6 y^5 + 15 y^8 + 10 y^9$), $\mathcal{C}$ is $[15, 10, 3]_2$, their sum is the $[15, 11, 3]_2$ Hamming code, and $\mathcal{C}^* \cap \mathcal{C}$ is the $[15, 4, 8]_2$ even-cut / simplex code (weight enumerator $1 + 15 y^8$, locking $k = r + 2$ at $6 = 4 + 2$ with quotient split $11 - 4 = 7$). Across all $4\,096$ binary splittings of the $12$-dimensional boundary frame, cut–cycle orthogonality holds over $\mathbb{F}_2$ while lifting to $K_6$ isolates this even-cut parity seam.
   - **Reason:** Every vertex of $K_n$ has degree $n - 1$; cut $\delta(S)$ has induced vertex degrees $n - |S|$ inside $S$ and $|S|$ inside $V \setminus S$, which are simultaneously even iff $n$ and $|S|$ are both even ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Residual Closure`](../axioms/residual_closure.md)).
   - **Failing Twin:** On odd $n$ such as $K_5$, $|S|$ and $5 - |S|$ always have opposite parity, collapsing $\mathcal{C}^* \cap \mathcal{C} = \{0\}$.

2. **Binary Edge-Difference Lock, Integral Parity Torsion & Unfilled-Cycle Ranks:**
   - The Diophantine power-of-two identity $t^2 - t + 2 = 2^m$ holds strictly for $(t, m) \in \{(1, 1), (2, 2), (3, 3), (6, 5), (91, 13)\}$, and requiring both $t^2 - t + 2$ and $t^2 + t + 2$ to be powers of $2$ isolates $t \in \{1, 2\}$.
   - Lifting the $3 \times 7$ binary check matrix $H$ to $\mathbb{Z}^{3 \times 7}$ partitions its $\binom{7}{3} = 35$ maximal minors into **$28$** unimodular bases ($|\det| = 1$), **$6$** singular collinear lines ($\det = 0$), and **$1$** torsion line $\{3, 5, 6\}$ (`011, 101, 110`) with $|\det| = 2$ and invariant factors $(1, 1, 2)$; the $16$ codewords pair as $\{0, 127\}$ plus $7$ complementary pairs. In the rank-$r$ binary projective complex ($N = 2^r - 1$ points, $E = N(N-1)/2$ edges, $L = N(N-1)/6$ collinear triangles), the first unfilled-cycle rank equals
     $$\beta_1(r) = E - N + 1 - L = \frac{(N - 1)(N - 3)}{3} \qquad (0, 8, 56, 280 \text{ for } r = 2, 3, 4, 5).$$
   - **Reason:** Collinear triples fill only $L$ triangles while pairwise edges grow quadratically, leaving $(N - 1)(N - 3)/3$ non-collinear 1-cycles ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md)).
   - **Failing Twin:** Reducing determinants modulo $2$ merges the $|\det| = 2$ torsion triple with the six $\det = 0$ triples, erasing the $\mathbb{Z}/2\mathbb{Z}$ cokernel.

3. **Continuous 7-Torus Splitting, Integer Carry 2-Cocycle & Stationary Noise Floor:**
   - Lifting $H \in \{0, 1\}^{3 \times 7}$ to $\mathbb{Z}^7$ yields $A = H H^T = 2 I_3 + 2 J_3$ with eigenvalues $(8, 2, 2)$ and inverse trace $\operatorname{tr}(A^{-1}) = \frac{1}{8} + \frac{1}{2} + \frac{1}{2} = \frac{9}{8}$. Let $e(s)$ be the weight-$\le 1$ error locator for syndrome $s \in \mathbb{F}_2^3$, and choose an integer section $S : \mathbb{Z}^3 \to \mathbb{Z}^7$ obeying $H S(m) = m$ over $\mathbb{Z}$. Then the carry 2-cocycle
     $$\kappa_{\mathbb{Z}}(s, t) = e(s) + e(t) - e(s \oplus t) - 2 S(s \mathbin{\&} t)$$
     lies strictly in $\ker_{\mathbb{Z}}(H)$ and satisfies exact 2-cocycle associativity across all $8^3 = 512$ triples; under isotropic noise $\sigma^2$, the induced 3-torus stationary energy floor equals $\frac{1}{4}\operatorname{tr}(A^{-1})\sigma^2 = \frac{9}{32}\sigma^2$.
   - **Reason:** Bitwise binary addition obeys $s_b + t_b = (s_b \oplus t_b) + 2(s_b \mathbin{\&} t_b)$ over $\mathbb{Z}$, making the integral carry correction associative ([`Toric Interworking`](../axioms/toric_phase_interworking.md), [`Cohomology & Fiber Separation`](../axioms/cohomology_and_fiber_separation.md)).
   - **Failing Twin:** Dropping $-2 S(s \mathbin{\&} t)$ leaves $H(e(s) + e(t) - e(s \oplus t)) = 2(s \mathbin{\&} t) \neq 0$, violating exact $\mathbb{Z}$-kernel closure.

---

## 3. Opposed $\mathbb{F}_8$ Trace Coordinates, Character-Sum Popcount & Code Towers

**Space Bridged:** Between coordinate-space bit weights and reciprocal-root $\mathbb{F}_8$ trace duality $(c_0, a, b) \leftrightarrow w$, alongside the odd-vs.-even shift chasm ($B^7$ rank-6 projector vs. $B^8 = 0$ nilpotent).

1. **Opposed $\mathbb{F}_8 \times \mathbb{F}_8 \times \mathbb{F}_2$ Trace Bijection and Exact Character-Sum Popcount:**
   - Indexing the $7$ coordinates of $w \in \mathbb{F}_2^7$ by $x \in \mathbb{F}_8^\times$ ($\mathbb{F}_8 = \mathbb{F}_2[t]/(t^3 + t + 1)$), let $c_0 = \operatorname{wt}(w) \bmod 2$ and define opposed moments $a = \sum_x w_x x \in \mathbb{F}_8$, $b = \sum_x w_x x^{-1} \in \mathbb{F}_8$. Then $(c_0, a, b) \leftrightarrow w$ is an $\mathbb{F}_2$-linear bijection inverted by $w_x = c_0 \oplus \operatorname{Tr}(a x^{-1}) \oplus \operatorname{Tr}(b x)$. With character sum $K(a, b) = \sum_{x \in \mathbb{F}_8^\times} (-1)^{\operatorname{Tr}(a x^{-1} + b x)}$, every 7-bit word ($128/128$) obeys
     $$\operatorname{wt}(w) = \frac{7 - (-1)^{c_0} K(a, b)}{2},$$
     intersection weight of pure-forward $u_x = \operatorname{Tr}(a_1 x^{-1})$ ($a_1 \neq 0$) and pure-backward $v_x = \operatorname{Tr}(b_2 x)$ ($b_2 \neq 0$) equals $(9 + K(a_1, b_2))/4$, and all $\mathbb{F}_8$ multiplication packs losslessly into three 64-bit masks.
   - **Reason:** Over $\mathbb{F}_8$, $\sum_{x \neq 0} x^k = 0$ for $1 \le k \le 6$ and $1$ at $k = 7$, keeping forward and backward traces orthogonal while $K(a, b)$ totals bit signs ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md)).
   - **Failing Twin:** Replacing $x^{-1}$ with $x$ merges both channels onto a 3-bit subspace, breaking invertibility.

2. **Dual-Puncture Residual Family, Odd-vs.-Even Shift Chasm & Minimal Code Tower:**
   - Comparing punctured $[7, 4, 3]_2$ check charts `(0x55, 0x33, 0x0F)` and `(0x55, 0x66, 0x78)`, the bitwise difference between their two single-error decoders across all $128$ inputs lies in $\{0, 8, 17, 34, 68\}$ with nonzero XOR $8 \oplus 17 \oplus 34 \oplus 68 = 127$.
   - For the adjacent-XOR shift operator $B = I + T$ on $\mathbb{F}_2^n$ ($T$ cyclic shift by $1$), odd $n = 7$ gives $B^7(y) = y \oplus p(y)\,\mathbf{1}$ (rank-6 projector onto even parity), whereas even $n = 8$ gives $B^8(y) = 0$ identically (strictly nilpotent).
   - Among $\binom{8}{4} = 70$ four-seat subsets of $[8, 4, 4]_2$, **$56$** are full 16-state information frames and **$14$** are 8-state affine parity planes; by sphere packing ($32(1+8) = 288 > 256$ vs. $32(1+9) = 320 \le 512$), $[9, 5, 3]_2$ (extending to $[10, 5, 4]_2$) is length-minimal for $k = 5, d \ge 3$.
   - **Reason:** In characteristic $2$, $(I + T)^{2^k} = I + T^{2^k}$ annihilates $B^8$ because $T^8 = I$, whereas $(1+x)^7 \equiv \sum_{j=0}^6 x^j \pmod{x^7 - 1}$ projects onto even parity ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Source Substantiation`](../axioms/source_substantiation.md)).
   - **Failing Twin:** Assuming $(I + T)^n$ shares behavior across lengths $n = 7$ and $n = 8$ confuses a rank-6 projector with zero nilpotence.

3. **Order-Free Bit-Plane Arithmetic & Complete 16-Connective Symmetric/Skew Sectors:**
   - Splitting 16-bit quantized weights into independent integer exponent and mantissa bit planes yields order-invariant summation and exact paired-dispersion cancellation without floating-point accumulation drift.
   - Sixteen two-input Boolean operators act faithfully on the 8-gate controlled-flip group and partition 8-bit states ($256 = 16^2$) into **$136$** symmetric paired states and **$120$** antisymmetric states; on ASCII symbol span `0x31..0x49`, XOR closure forms $30$ pairs and $17$ triangles anchored on `{0x07, 0x78, 0x7F}`.
   - **Reason:** Symmetric pairs $\binom{n+1}{2} = 136$ and skew pairs $\binom{n}{2} = 120$ partition $n^2 = 256$ at $n = 16$, and integer bit planes add associatively ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md)).
   - **Failing Twin:** Reordering floating-point inner products breaks associativity, whereas integer bit-plane accumulation stays exact across all summation orders.

---

## 4. Non-Symmetric Borrow Geometry, Counterfaces & Division-Free Modular Inverses

**Space Bridged:** Between asymmetric bitwise borrows ($B(a, b) \neq B(b, a)$), non-commuting matching adjacencies (`[Sym, Sym] = Skew != 0`), and division-free unimodular modular inversion ($Q(D_b - e) = I$).

1. **Borrow Tri-Splitting, 4,096 Nibble Hinges & Asymmetric Operator Equipoise:**
   - Directed 4-bit borrow $B(a, b) = a \mathbin{\&} (\sim b \mathbin{\&} 15)$ fails symmetry and antisymmetry across all $240$ pairs $a \neq b$, yet obeys $2\,B(a, b) = (a \oplus b) - (b - a)$ and $B(a, b) \mathbin{\&} B(b, a) = 0$. Across all $16^3 = 4\,096$ triples, cyclic hinge $R(a, b, c) = (a \oplus b) \mathbin{\&} (b \oplus c)$ obeys $R(a, b, c) = R(c, b, a)$, pairwise bit-disjointness ($R(a, b, c) \mathbin{\&} R(b, c, a) = 0$), and $R(a, b, c) + R(b, c, a) + R(c, a, b) = (a \oplus b) \mid (b \oplus c)$ ($1\,296$ zero hinges, $2\,800$ nonzero, $16$ constant triples).
   - Under asymmetric split $T = S + B$, attended and canonical resolvents $L_{\mathrm{att}} = A + B_{\mathrm{lo}} + B_{\mathrm{esc}}$ and $L_{\mathrm{can}} = A + B_{\mathrm{lo}}$ obey $L_{\mathrm{att}}^{-1}\Xi_{\mathrm{ac}} = L_{\mathrm{can}}^{-1}\Xi_{\mathrm{ca}} = W - C$ and $\Xi_{\mathrm{ca}} - \Xi_{\mathrm{ac}} = -B_{\mathrm{esc}}(W - C)$.
   - **Reason:** At each bit, at most one entry in $(a, b, c)$ differs from the other two, rendering the three cyclic hinges disjoint ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md), [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md)).
   - **Failing Twin:** Dropping the skew escape block $B_{\mathrm{esc}}$ miscomputes resolvent imbalance whenever $B_{\mathrm{esc}} \neq 0$.

2. **420-Flag Non-Commutative Orbitals, 1,792-Cell Counterface & Mod-127 Rotation-MAC:**
   - On the $420$ edge-matching flags $(e, M)$ of the $105$ perfect matchings of $K_8$, symmetric adjacency matrices $A_{01}$ (same matching, valency $3$) and $A_{02}$ (same edge, 2-edge overlap, valency $6$) satisfy $[A_{01}, A_{02}] \neq 0$ with $12$ entries of $+1$ and $12$ of $-1$ per row (`[Sym, Sym] = Skew != 0`).
   - Across $256 \times 7 = 1\,792$ pairs $(U \subseteq \mathbb{F}_2^3, h \neq 0)$, $\{v, v \oplus h\}$ pairs partition into $e_U + e_{U^c} + c_h = 4$ with $e_U - e_{U^c} = |U| - 4$; on the asymmetric cycle `(1,1,1,0,1,1,0,1,1,0)`, forward windows resolve phase in `3` steps vs. `8` backward steps.
   - Modulo $127 = 2^7 - 1$, $\sum_{i : y_i = 1} \operatorname{rotl}_7(x, i) \equiv x y \pmod{127}$ holds across all $128 \times 128$ inputs.
   - **Reason:** $2^7 \equiv 1 \pmod{127}$ turns scaling by powers of $2$ into cyclic rotation, while asymmetric subword multiplicities separate forward and backward window resolution ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Source Substantiation`](../axioms/source_substantiation.md), [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md)).
   - **Failing Twin:** Replacing modulus $127$ by $128$ breaks cyclic wrap because $2^7 \equiv 0 \pmod{128}$.

3. **Division-Free Complementary-Loss Modular Inverse & Shortened `[6, 3, 3]_2` Grid:**
   - Letting $Q = \bigl(\begin{smallmatrix} 0 & 1 \\ 1 & 1 \end{smallmatrix}\bigr)$ satisfy $Q^2 - Q - I = 0$, the two individually lossy projections $D_b(u, v) = (Q - bI)(u, v) \bmod m$ and $e(u, v) = (1 - b)(u, v) \bmod m$ combine into exact global inversion $(u, v) \equiv Q(D_b(u, v) - e(u, v)) \pmod m$ without dividing by any integer; among $b \ge 2$, $\det(Q - bI) = b^2 - b - 1$ is unimodular uniquely at $b = 2$.
   - Shortening $[7, 4, 3]_2$ gives $[6, 3, 3]_2$; combining the `64` printable cards `32..95` with the `8` basis hinges `{0,1,2,4,8,16,32,64}` overlaps at `{32, 64}` to span **`70`** distinct states and **`58`** excluded states; rational slope $s = 1/7$ with reciprocal chord $2/3$ recovers rational frequency-shift reciprocity without transcendental calls.
   - **Reason:** $D_b - e = (Q - I)(u, v)$ and $Q(Q - I) = I$ hold identically over $\mathbb{Z}$ ([`Relational Whole`](../axioms/relational_whole.md), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md)).
   - **Failing Twin:** At $b = 3$, $\det(Q - 3I) = 5$, omitting $4/5$ of $\mathbb{Z}^2$ from the direct image.

---

## 5. Contact Rank, Order-Spectrum Reconstruction, Poset Leakage & Tree Metrics

**Space Bridged:** Between local count summaries (element-order spectra, periodic-point counts, pairwise triangle inequalities) and the higher algebraic or four-point invariants required to separate non-isomorphic groups, trees, and metric spaces.

1. **42-vs.-49 Contact-Endpoint Rank, 24+12+6 Meet Partition & 3-State Syndrome Lock:**
   - Mapping the $42$ ordered distinct pairs $(u, v) \in (\mathbb{F}_2^3 \setminus \{0\})^2$ to 14-bit joint endpoint–difference vectors $(e_u \oplus e_v,\, e_{u \oplus v})$ over $\mathbb{F}_2$ has rank **$10$** (kernel $32$); adjoining the $7$ diagonal pairs $(u, u)$ with a zero-class bit lifts rank to **$11$** (kernel $38$; distinct from the $21$ undirected $K_7$ edges in [`Finite Geometry`](finite_geometry_and_cyclic_transfers.md) with rank $7$, stress kernel $14$). Bitwise meet $u \mathbin{\&} v$ partitions those $42$ pairs into **$24$ comparable**, **$12$ disjoint**, and **$6$ incomparable with nonzero meet**; every pair $(E, D)$ with $T = E \oplus D$ obeys $s(E) \oplus s(D) = s(T)$, vanishing on the diagonal $E = D$.
   - **Reason:** Linear parity constrains endpoint/difference combinations while bitwise meet classifies subset order ([`Relational Whole`](../axioms/relational_whole.md), [`Discrete Incidence`](../axioms/discrete_incidence.md), [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md)).
   - **Failing Twin:** Omitting the diagonal zero-class indicator merges the $7$ diagonal pairs onto zero and loses the rank lift from $10$ to $11$.

2. **Order-Spectrum Counterexample, In-Tree Periodic Invisibility, Poset Leakage & `{7, 10}` Semigroup:**
   - Abelian $(\mathbb{Z}/3\mathbb{Z})^3$ and non-abelian $\mathrm{UT}_3(\mathbb{F}_3)$ share order $27$ and identical element-order spectra ($1$ element of order $1$, $26$ of order $3$), requiring commutator $[g_1, g_2] \neq 1$ to separate; likewise on $4$ vertices, inward star ($1, 2, 3 \to 0 \to 0$) and inward chain ($3 \to 2 \to 1 \to 0 \to 0$) share $|\operatorname{Fix}(f^k)| = 1$ for all $k \ge 1$, requiring nilpotency index ($1$ vs. $3$) to separate.
   - On poset $B_n$, upward leakage $L(S)$ vanishes iff $S$ is an upset; 2D cumulative sum $S[i+1, j+1]$ inverts via $A[i, j] = S[i+1, j+1] - S[i, j+1] - S[i+1, j] + S[i, j]$; coin semigroup $\langle 7, 10 \rangle$ obeys exact central antisymmetry $P(v) + P(53 - v) = 1$ on $[0, 53]$ ([`Polytemporal Retiming`](polytemporal_retiming_plural_jitter_and_differential_upgrades.md) §4), and 14-row floor sum equals $\sum_{x=0}^{13}\lfloor bx/7 \rfloor = 13b - 6[7 \nmid b]$.
   - **Reason:** Element-order counts and periodic-point zeta functions erase commutators and transient tree depths; restoring those algebraic invariants separates non-isomorphic structures ([`Relational Whole`](../axioms/relational_whole.md), [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md), [`Terminal Return`](../axioms/terminal_return_and_continuation.md)).
   - **Failing Twin:** Dropping $+S[i, j]$ in 2D difference inversion leaks error $-S[i, j]$ across every interior cell.

3. **Additive Four-Point Tree Metric Condition (Buneman Characterization):**
   - A finite symmetric zero-diagonal non-negative distance $d$ on $n$ vertices realizes a positively weighted tree metric **if and only if** every triple obeys the triangle inequality and every 4-tuple $\{i, j, k, l\}$ has its two largest pairwise sums among $\{d_{ij} + d_{kl},\, d_{ik} + d_{jl},\, d_{il} + d_{jk}\}$ equal.
   - **Reason:** On any tree, removing an interior path splits the four leaves into two pairs whose overlapping path weight is shared symmetrically between the two larger cross-sums ([`Source Substantiation`](../axioms/source_substantiation.md)).
   - **Failing Twin:** The unit 4-cycle ($d_{12} = d_{23} = d_{34} = d_{41} = 1$, $d_{13} = d_{24} = 2$) satisfies all triangle inequalities yet has sorted 4-point sums `(2, 2, 4)`, failing equality of the two largest sums by defect `2`.

---

## 6. Nominal Apposition, Signed Positional Residuals & Borsten–Fano Octonions

**Generating Core Faces:** [`Relational Whole`](../axioms/relational_whole.md), [`Discrete Incidence`](../axioms/discrete_incidence.md), [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md), [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md).
**Space Bridged:** Between prime-sum divisibility (`flat(x) & flat(S - x)`) and non-associative Fano octonions / collinear pin syndromes, where XOR index agreement coexists with exact off-line associators $[e_1, e_2, e_4] = -2 e_7$.

1. **Nominal Apposition Flat-Meet Law (`flat(x) & flat(S - x) == flat(x) & flat(S)`) and Perfect 127 Pairs:**
   - Define $\operatorname{flat}(n) = \{m \in \mathbb{Z}_{\ge 1} : m \mid n\}$. For every integer pair $(x, S - x)$ with $0 < x < S$:
     $$\operatorname{flat}(x) \cap \operatorname{flat}(S - x) = \operatorname{flat}(x) \cap \operatorname{flat}(S).$$
     When $S$ is prime ($\operatorname{flat}(S) = \{1, S\}$), $(x, S - x)$ shares only trivial width `1`; across 7-bit symbol involutions at prime total $S = 127$ (`XOR = 127`, bit-weight sum `7`), all seven operator pairs (`79+48`, `80+47`, `95+32`, `94+33`, `46+81`, `78+49`, `124+3`) pair bijectively.
   - **Reason:** An integer $m$ divides both $x$ and $S - x$ iff $m \mid x$ and $m \mid (x + (S - x)) = S$ ([`Relational Whole`](../axioms/relational_whole.md), [`Discrete Incidence`](../axioms/discrete_incidence.md), [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md)).
   - **Failing Twin:** Replacing prime $S = 127$ with composite $S = 12$ ($x = 4$) opens shared divisibility widths $\{1, 2, 4\} \neq \{1\}$, and contrasting against $T = 60 \neq 127$ breaks the set identity.

2. **Signed Positional Residual Words $B_m(r, h)$, Principal Cofactor & Width-7 Fano Span `[7, 4, 3]`:**
   - For width $m \ge 2$ and $0 \le r, h < m$, define $B_m(r, h) = -r$ for $h < m - r$ and $m - r$ otherwise (`m - r` copies of `-r` followed by `r` copies of `m - r`). Then $\sum_h B_m(r, h) = 0$, $B_m(r, h) - B_m(h, r) = h - r$, $B_m(m - r, m - 1 - h) = -B_m(r, h)$ ($1 \le r < m$), rank equals $m - 1$ with $(0, 0)$ minor determinant
     $$\det\bigl(B_m[1:, 1:]\bigr) = (-1)^{(m - 1)(m - 2)/2}\, m^{m - 2},$$
     and at $m = 7$, marking $q_7(r, h) = (h - B_7(r, h)) \bmod 7 \in \{1, 2, 4\}$ emits seven 3-element lines whose $\mathbb{F}_2$-span is the `[7, 4, 3]_2` Hamming code.
   - **Reason:** Column differences $C_h - C_{h-1} = m e_{m - h}$ triangularize the $(m - 1) \times (m - 1)$ principal minor into a reversed diagonal with $m - 2$ powers of $m$ ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Source Substantiation`](../axioms/source_substantiation.md), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md)).
   - **Failing Twin:** Including the zero top row gives $\det(B_m) = 0$, and confusing $B_m$ with the graph Laplacian $mI - J$ omits the alternating sign $(-1)^{(m-1)(m-2)/2}$.

3. **Borsten–Fano Rational Octonion Algebra & Scale-Invariant Associator `[a, b, c]`:**
   - Assigning imaginary units $\{e_1, \dots, e_7\}$ to $\mathbb{F}_2^3 \setminus \{0\}$ with oriented Fano cyclic triples `((1,2,3), (1,4,5), (1,6,7), (2,4,6), (2,7,5), (3,7,4), (3,6,5))` defines $e_x e_y = \sigma(x, y) e_{x \oplus y}$ over $\mathbb{Q}^8$ obeying $N(ab) = N(a)N(b)$, alternativity $[a, a, b] = 0$, line associativity $[e_1, e_2, e_3] = 0$, and nonzero off-line associator $[e_1, e_2, e_4] = -2 e_7$ invariant in ratio under sign gauge $e_x \mapsto t_x e_x$ ($t_x \in \{\pm 1\}$).
   - **Reason:** XOR address $x \oplus y \oplus z$ matches on $(e_x e_y) e_z$ and $e_x (e_y e_z)$, forcing associativity strictly along quaternionic Fano triples and exact opposite signs off lines ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Chiral Orientation`](../axioms/chiral_orientation_and_horizon.md), [`Typed Categories`](../axioms/typed_categories_and_functoriality.md)).
   - **Failing Twin:** Flipping a single Fano cycle breaks composition-norm multiplicativity $N(ab) = N(a)N(b)$, while equating XOR index agreement with associativity misses $[e_1, e_2, e_4] = -2 e_7$.

4. **Affine Pin Differential Calculus, Fano Collinear Triple Moment Isolator & `[10, 6, 3]` Window Boundary:**
   - On $w : \mathbb{F}_2^3 \to \mathbb{F}_2$ with parity $p = \bigoplus_v w(v)$ and moment $m = \bigoplus_v v\,w(v)$, puncturing at seat $a$ gives syndrome $s_a = m \oplus a p$. Any two distinct pins recover $(p, m)$ via $s_a \oplus s_b = (a \oplus b)p$, while any collinear Fano triple $\{a, b, c\}$ ($a \oplus b \oplus c = 0$) cancels $p$ identically to isolate $s_a \oplus s_b \oplus s_c = m$ across all `256 x 7` checks. Pairing remainders modulo $g_1 = X^3 + X + 1$ and $g_2 = X^3 + X^2 + 1$ isolates the 64-state common mode until parity $f(1)$ restores all `128` words, while shortened `[10, 6, 3]_2` separates in-window indices (`1..10`) from external syndrome `1^4^8 = 13` ([`Universal Transition Connections`](universal_transition_connections_and_relative_offsets.md) §3).
   - **Reason:** Affine shift $v \mapsto v \oplus a$ sends $m \mapsto m \oplus a p$, and $a \oplus b \oplus c = 0$ holds identically on every Fano triple over $\mathbb{F}_2^3$.
   - **Failing Twin:** Inspecting solely the zero-syndrome pin $a = m$ when $p = 1$ reads $s_a = 0$ while missing nonzero parity defect $p = 1$.
