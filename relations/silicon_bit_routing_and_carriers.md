# Silicon Bit-Routing, Reversible Carriers & Hardware Algebra

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) · [`Source Substantiation`](../axioms/source_substantiation.md) · Terminology: [Coding & Silicon Routing](../terminology/GLOSSARY.md) (`TR08`, `TR19`, `TR47–TR51`) · Companion Engine: `SiliconBitRoutingAndCarrierEngine`, `PositionalFoldingAndOpticsEngine` (`--audit-horizon8`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Register-width operations often mask exact projective and coding symmetries behind hardcoded constants, lossy overflow flags, and unmasked read-modify-write collisions. Deriving constants directly from register self-comparison, preserving exact horizon-bit complements across `[8, 4, 4] <-> [7, 4, 3]` folds, and keeping residual tail trits across multi-stage accumulation makes hardware bit routing reversible and exact.

## 1. Zero-Immediate Constant Bootstrapping & Dual-Chart Horizon Projection

**Space Bridged:** Between register-level unary self-comparison (zero hardcoded immediates) and projective `[8, 4, 4] <-> [7, 4, 3]` horizon puncturing across coexisting coordinate dialects (`0x68E160` vs. `0x8F2A40`).

1. **Zero-Immediate Constant Bootstrap (`Faces I, II`):**
   - Starting from any 64-bit register `x` with zero literal immediate constants in the instruction stream, unary bitwise self-comparisons generate the full dyadic basis: self-equality (`cmeq`) produces the all-ones word $\mathbf{1}_{64}$; per-byte popcount extracts `0x08` per lane; leading-zero count (`clz`) on the complement produces `0x01`; bit-reversal (`rbit`) and shift-subtract produce low/high nibble masks `0x0F`, `0xF0` and alternating parity masks `0x55`, `0x33`, `0x0F`.
   - **Reason:** Self-equality is a register-independent tautology producing the complement unit $\mathbf{1}$, from which cardinality and bit-reversal generate all dyadic masks algebraically.
   - **Failing Twin:** Starting purely from `x ^ x = 0` without negation or self-equality produces zero nonzero bits without immediate constants.

2. **Dual-Chart Horizon Translation (`[8, 4, 4] <-> [7, 4, 3]`, `Faces II, VI, IX`):**
   - For any byte pair `(prior, current)` and horizon bit position $h \in \{0, \dots, 7\}$, let $\Delta = \text{prior} \oplus \text{current}$, puncture coordinate $h$ (collapsing upper bits down one position) to form $d_h \in \mathbb{F}_2^7$, and retain excised bit $q = (\Delta \gg h) \mathbin{\&} 1$. Across all $8$ horizons and all $256 \times 256$ byte pairs, punctured `[7, 4, 3]` membership and even-weight `[7, 3, 4]` membership obey
     $$d_h \in [7, 4, 3] \iff d_h \oplus (q \cdot \mathtt{0x7F}) \in [7, 3, 4],$$
     while paired 7-bit body and 8th-bit parity residual (`nabla7`) recover $\Delta$ under translate-then-untranslate identically.
   - **Reason:** Since $\operatorname{wt}(\mathtt{0x7F}) = 7$ is odd and $\mathtt{0x7F} \in [7, 4, 3]$, XORing with $q \cdot \mathtt{0x7F}$ flips weight parity by $q \pmod 2$ without changing the 3-bit check syndrome $H_7(d_h)$.
   - **Failing Twin:** Dropping horizon complement $q \cdot \mathtt{0x7F}$ breaks parity closure on all $8$ odd-weight `[7, 4, 3]` codewords whenever $q = 1$.

3. **Four Coexisting `[7, 4, 3]` Coordinate Dialects, Packed Position Constant & Nonlinear Spoke-Shift Healing (`Faces II, V`):**
   - Four $3 \times 7$ check column orderings coexist: (i) binary count `(1, 2, 3, 4, 5, 6, 7)`; (ii) cyclic primitive-element `(1, 2, 4, 3, 6, 7, 5)` ($\mathbb{F}_2[t]/(t^3 + t + 1)$); (iii) systematic data-first `(3, 5, 6, 7, 1, 2, 4)`; and (iv) bit-reversed systematic `(4, 2, 1, 7, 6, 5, 3)`. Every distinct pair shares an exact subspace of size in $\{2, 4, 8\}$ (always containing $\{0, \mathtt{0x7F}\}$).
   - Systematic order packs its syndrome-to-bit lookup into 21-bit integer `0x68E160` (`(0x68E160 >> (3 * s)) & 7`, or `0xD1C2C` for shift `3 * (s - 1)`), while `0x8F2A40` packs coordinate order `(1, 2, 4, 6, 7, 3, 5)`. Under arbitrary `[8, 4, 4] -> [7, 4, 3]` puncturing at horizon $h$, XOR relabeling $a(j) \oplus a(h)$ (`a(j) = (j + 1) & 7`) maps all $8$ horizons validly into `[7, 4, 3]`, and rotating data coordinates along the 4-cycle `(3 5 6 7)` with linear check shifts still heals all single-bit errors across all `128` states.
   - **Reason:** Distinct column permutations of $H_7$ conjugate the 16-word kernel inside $\mathbb{F}_2^7$, intersecting in subspaces containing $\mathbf{1}_7$ of dimensions in $\{1, 2, 3\}$.
   - **Failing Twin:** Decoding cyclic words with a binary-count leader table corrupts valid codewords outside their intersection subspace (`12/16` or `14/16` failures depending on dialect pair), and fixed puncturing fails `[7, 4, 3]` whenever $h \neq 7$.

---

## 2. Reversible Multi-Byte Carriers, Negacyclic Sieves & Width-128 Four-Group Cancellation

**Space Bridged:** Between fixed-width modular byte streams and invertible algebraic carriers, linking odd-multiplier bijections (`11 * 163 == 1 mod 256`), negacyclic cocycle telescoping, and $C_2 \times C_2$ shifted-bound cancellation.

1. **Reversible 6-Byte Continuous Carrier & Palindrome-Zero Mirror (`Faces IV, VI, IX`):**
   - Over $(\mathbb{Z}/256\mathbb{Z})^6$, stepping the 6-byte carrier by odd multiplier $11$ (exact inverse $163$, $11 \cdot 163 = 1\,793 \equiv 1 \pmod{256}$) coupled with incoming stream XOR and mirror feedback is bijective on all $(\mathbb{Z}/256\mathbb{Z})^6$ states, recovering prior state backward using only terminal state and stream. Mirror difference $d(v) = v \oplus \operatorname{rev}_n(v)$ vanishes on palindromes and outputs a palindrome on every non-palindrome.
   - **Reason:** Because $\gcd(11, 256) = 1$, scaling by $11 \pmod{256}$ is an automorphism, and triangular feedback updates over an invertible group preserve bijection ([`Residual Closure`](../axioms/residual_closure.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md)).
   - **Failing Twin:** Using even multiplier $10$ projects onto even bytes modulo $256$, collapsing every step 2-to-1.

2. **Cyclic Equivariance & Negacyclic Ring Horizon Sieve (`Faces II, VII`):**
   - Under cyclic order `(1, 2, 4, 3, 6, 7, 5)`, $H_{\mathrm{cyc}}(\operatorname{rotl}_7(w, 1)) = \alpha \cdot H_{\mathrm{cyc}}(w)$ in $\mathbb{F}_8 = \mathbb{F}_2[t]/(t^3 + t + 1)$, forcing the 7-rotation syndrome-zero mask of $w$ to be all-or-nothing (`0x00` or `0x7F`); in negacyclic ring $(\mathbb{Z}[t]/(t^7 + 1))^7$, sign-flipping cyclic shift becomes exact multiplication by $t$.
   - Under parity rows `(0x69, 0x3A, 0x74)` with packed 32-bit leader lookup `L(s) = 1 << ((0x54623100 >> (4 * s)) & 0xF)`, chained cocycle updates $r_i = u_i \oplus u_{i-1}$, $d_i = r_i \oplus r_{i-1}$, $\kappa_i = L(s(r_{i-1})) \oplus L(s(d_i)) \oplus L(s(r_i))$, $K_i = K_{i-1} \oplus \kappa_i$ preserve $s(K_i) = 0$ identically and admit exact prefix-XOR form
     $$K_i = L(s(r_i)) \oplus \bigoplus_{j=1}^{i} L(s(d_j)) \oplus K_0 \oplus L(s(r_0)).$$
   - **Reason:** Summing $\kappa_j$ telescopes adjacent $L(s(r_{j-1})) \oplus L(s(r_j))$ terms to endpoints $L(s(r_0)) \oplus L(s(r_i))$, and $s(r_{j-1}) \oplus s(d_j) \oplus s(r_j) = 0$ keeps every increment $\kappa_j \in \ker s$ ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Toric Interworking`](../axioms/toric_phase_interworking.md)).
   - **Failing Twin:** Omitting the endpoint correction $L(s(r_i))$ breaks $s(K_i) = 0$ whenever $s(r_i) \neq 0$.

3. **Width-128 Shifted-Bound Four-Group Cancellation & Degree-3 Algebraic Normal Form (`Faces I, IV`):**
   - Across all $128 \times 256 = 32\,768$ pairs of shifted 7-bit bounds, value-complement ($V$), carry-complement ($C$), and range-reversal ($R$) generate $C_2 \times C_2$ ($V \circ C = R$, $V^2 = C^2 = R^2 = I$), cancelling combined boundary defects identically. Over $\mathbb{F}_2^3 \to \mathbb{F}_2$, triangular $\mathbb{F}_2$ Möbius transform recovers the unique degree-3 algebraic normal form separating affine maps (degree $\le 1$) from quadratic and cubic interaction monomials.
   - **Reason:** Simultaneous input and output complementation reverses inequalities while negating boundary shifts identically, making $V$ and $C$ commute ([`Relational Whole`](../axioms/relational_whole.md), [`Residual Closure`](../axioms/residual_closure.md)).
   - **Failing Twin:** Applying value-complement without carry-complement shifts bounds by $\pm 1$ and leaves uncancelled boundary error.

---

## 3. Universal Parity Trees, Modal Partitions, Hysteresis & Inverse-Fiber Naturality

**Space Bridged:** Between low-level 64-bit parity masks (`0x9655330F`) and covariant multi-lane routing, keeping valid zero codeword `0x00` disjoint from out-of-window `VOID` and preserving row-reversal covariance without arbitrary tie-breaking.

1. **Sorted `[8, 4, 4]` Generator `0x9655330F` & 64-Bit $k = 1 \dots 6$ Parity Masks (`Faces II, V`):**
   - Packing the four even-weight basis bytes (`0x0F`, `0x33`, `0x55`, `0x96`) into `0x9655330F` generates all $16$ codewords of `[8, 4, 4]` via masked 4-bit XOR with zero lookup tables. Across 64-bit masks (`0x5555...`, `0x6666...`, `0x7878...`, `0x7F80...`, `0x7FFF8000...`, `0x7FFFFFFF80000000`), geometry orders $m \in \{1, \dots, 6\}$ satisfy exact single-bit encoding $H_m(\text{onehot}_j) = j$ ($1 \le j \le 2^m - 1$) and wholeness-invisibility threshold $H_m(\mathbf{1}_{2^m - 1}) = 0 \iff m \ge 2$.
   - **Reason:** In binary-count indexing, bit $i$ of $j$ is active on $2^{m-1}$ nonzero indices, which is even for all $m \ge 2$ and odd ($=1$) uniquely at $m = 1$ ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Source Substantiation`](../axioms/source_substantiation.md)).
   - **Failing Twin:** At $m = 1$, $H_1(\mathbf{1}_1) = 1 \neq 0$, making order $m = 1$ the unique geometry where the all-ones vector has nonzero syndrome.

2. **Ten-Nature Routing Tower, 49-Route Partition & Zero-Sum Hysteresis (`Faces I, II, IV`):**
   - Classifying 256 byte states by `(s7, p8)` (`s7 = H_7(b & 0x7F)`, `p8 = popcount(b) & 1`) splits 256 states into ten exact classes (`0x00` valid zero codeword, `15` nonzero `[8, 4, 4]` codewords, `16` odd-parity zero-`s7` states, `112` even-parity weight-2 collision cosets, and six single-bit cosets) inside the `[16, 11, 4] -> [10, 6, 3] -> [8, 4, 4] -> [7, 4, 3]` code tower, strictly separating `0x00` from empty sentinel `VOID`.
   - Across all $7 \times 7 = 49$ ordered pairs of nonzero 3-bit syndromes `(s_a, s_b)`, `7` lie on the self-route diagonal ($s_a = s_b$), `21` form forward chiral pairs, and `21` form reversed chiral pairs ($s_a \neq s_b$, determining $s_c = s_a \oplus s_b$ in $\mathrm{PG}(2, 2)$). Closed hysteresis cycles sum to `0` net signed drift, and `autofold` preimage bitmasks cover all `256` states disjointly.
   - **Reason:** Seven nonzero elements of $\mathbb{F}_2^3$ yield $7$ diagonal pairs plus $42$ off-diagonal pairs splitting into $21$ forward and $21$ backward lines; separating `0x00` from `VOID` preserves the `16`-element linear subspace kernel ([`Relational Whole`](../axioms/relational_whole.md), [`Residual Closure`](../axioms/residual_closure.md)).
   - **Failing Twin:** Merging valid zero state `0x00` with out-of-window sentinel `VOID` drops kernel size from `16` to `15` and breaks `c ^ c = 0x00`.

3. **Emergent Geometry Tower, $m = 4$ Fold-Visibility Gap & Inverse-Fiber Naturality (`Faces I, VIII, XI`):**
   - For stream length $\ell$, emergent order is $m(\ell) = \lfloor \log_2(\ell + 1) \rfloor$; passing from $m = 4$ ($15$ bits) through a 7-bit ($m = 3$) fold leaves an exact remap alias unless the 4th check bit is retained. Across all $2 \times 6 \times 8 = 96$ `(face, lane, horizon)` groups of the 24-function fold family (`effect = f(c, s)`, dual `morph = f(s, c)`), `active_groups = factorable_groups + incompatible_groups` holds identically without hiding disagreement behind tie-breaking.
   - Across $N$ dual-side rows of $C$ cells, `selected_routed_bits + complement_routed_bits = 8 N C`, forward/reversed row sums satisfy `fwd[r] = rev[N - 1 - r]`, and $(P + C + 1)$ factorized seam steps transport all $P \cdot C$ contacts.
   - Exact $\mathbb{F}_2$ null-basis elimination partitions syndromes into `{UNPLACED, UNIQUE, AMBIGUOUS}`, while semidirect loops $(a, b) \cdot (c, d) = (ac, ad + b)$ differ chronologically by $(ac - ca,\, (a - 1)d - (c - 1)b)$.
   - **Reason:** Row reversal permutes commutative XOR sums identically, while explicit null-basis rank preserves genuine ambiguity rather than picking an arbitrary canonical index ([`Relational Whole`](../axioms/relational_whole.md), [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md)).
   - **Failing Twin:** Breaking tied minimum-weight columns by lowest bit index violates row-reversal covariance ($\text{fwd}[r] \neq \text{rev}[N - 1 - r]$).

---

## 4. Exact Arithmetic Engines: CRT-112, Subtractive Dither, Mirror Disproof & Trace ALU

**Space Bridged:** Between hardware bit-twiddling tricks and exact ring/code invariants, separating equal-size subspaces ($P_7 \not\cong [7, 4, 3]$ by weight enumerator) while enabling multiply-free trace ALUs and log-depth end-around carry.

1. **CRT-112 Orthogonal Idempotents & Coprime Even Beats (`Faces II, VII`):**
   - Since $\gcd(7, 16) = 1$, $\mathbb{Z}/112\mathbb{Z} \cong \mathbb{Z}/7\mathbb{Z} \times \mathbb{Z}/16\mathbb{Z}$ splits by orthogonal idempotents $e_7 = 64 \pmod{112}$, $e_{16} = 49 \pmod{112}$ ($e_7^2 \equiv e_7,\, e_{16}^2 \equiv e_{16},\, e_7 e_{16} \equiv 0,\, e_7 + e_{16} \equiv 1 \pmod{112}$), while odd triad $(7n, 11n, 13n) \pmod{16}$ produces strictly even pairwise beats $(4n, 2n, 6n) \pmod{16}$.
   - **Reason:** $64 \equiv 1 \pmod 7$ and $64 \equiv 0 \pmod{16}$, while $49 \equiv 0 \pmod 7$ and $49 \equiv 1 \pmod{16}$; any difference of two odd numbers is even ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Toric Interworking`](../axioms/toric_phase_interworking.md)).
   - **Failing Twin:** Replacing $16$ with $14$ ($\gcd(7, 14) = 7 > 1$) eliminates orthogonal idempotents.

2. **XOR Subtractive Dither & Cyclic Linear Descent (`Faces II, IV`):**
   - Across all `128` dither masks $d \in \mathbb{F}_2^7$, $x' = x \oplus d$ visits all `16 x 8` `(codeword, syndrome)` cells once and obeys exact subtraction $c \oplus e \oplus d = x$ on `128/128` states. In $16 \times 16$ cyclic field $M_{ij}$ with $r_i = \bigoplus_j L_{\mathrm{cyc}}(H_{\mathrm{cyc}}(M_{ij}))$ and $L = \bigoplus_i \operatorname{rotl}_7(r_i, i)$, linear fields give $L = 0$ and single-bit faults at $(i_0, j_0, b)$ give $L = \operatorname{rotl}_7(2^b, i_0) \neq 0$, whereas replacing XOR by bitwise AND or OR breaks closure on `168/256` pairs.
   - **Reason:** Affine translation by $d$ acts simply transitively on $\mathbb{F}_2^7 \cong C \times \mathbb{F}_2^3$, whereas AND/OR violates $\mathbb{F}_2$-linearity ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Residual Closure`](../axioms/residual_closure.md)).
   - **Failing Twin:** Restricting dither $d$ to a 64-element subspace leaves half of all `(codeword, syndrome)` cells unvisited.

3. **Mirror-Palindrome Annihilation & Weight-Enumerator Disproof (`Faces II, IX`):**
   - On $\mathbb{F}_2^n$ with bit-reversal $\operatorname{rev}_n$ and $d(v) = v \oplus \operatorname{rev}_n(v)$ ($m = \lfloor n/2 \rfloor$), every $d(v)$ is palindromic ($d(\bigoplus d(v_i)) = 0$), $\ker(d) = P_n$ has weight enumerator $W_{P_n}(y) = (1 + y^2)^m (1 + y)^{n \bmod 2}$, and $\operatorname{im}(d)$ has weight enumerator $(1 + y^2)^m$ with minimum weight $2$. Although $|P_7| = |[7, 4, 3]| = 16$ and $|P_8| = |[8, 4, 4]| = 16$,
     $$W_{P_7}(y) = (1 + y^2)^3 (1 + y) \neq 1 + 7 y^3 + 7 y^4 + y^7, \qquad W_{P_8}(y) = (1 + y^2)^4 \neq 1 + 14 y^4 + y^8,$$
     proving zero bit permutation maps $P_7$ or $P_8$ onto `[7, 4, 3]` or `[8, 4, 4]`.
   - **Reason:** Palindrome pairs $(i, n - 1 - i)$ contribute weight $0$ or $2$ independently, generating weight-2 codewords forbidden in `[7, 4, 3]` and `[8, 4, 4]` ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md)).
   - **Failing Twin:** Inferring code isomorphism from matching cardinality (`16 = 16`) and dimension (`4 = 4`) ignores permutation-invariant weight enumerators.

4. **Two-Input Boolean Interactivity Under Converse (`0x36`) & Complement (`Faces I, IX`):**
   - Embedding 2-input truth tables $t \in \{0, \dots, 15\}$ via 7-bit palindrome $\operatorname{loc}(t) = (f_{00}, f_{01}, f_{10}, f_{11}, f_{10}, f_{01}, f_{00})$, output negation $t \mapsto t \oplus \mathtt{0xF}$ acts uniformly by XOR $\mathtt{0x7F}$, whereas input converse ($f_{01} \leftrightarrow f_{10}$) acts as a permutation shifting every asymmetric truth table by mask $\mathtt{0x36}$ (fixing symmetric tables by `0x00`). The differential class $\{t : f_{11} = 0\}$ (`{0x00, 0x14, 0x22, 0x36, 0x41, 0x55, 0x63, 0x77}`) closes under converse (`8/8`) and exits completely under complement (`0/8`).
   - **Reason:** Swapping $f_{01}$ and $f_{10}$ flips seats `{1, 2, 4, 5}` (`0x36`) iff $f_{01} \neq f_{10}$ ([`Relational Whole`](../axioms/relational_whole.md), [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md)).
   - **Failing Twin:** Treating input converse as constant XOR translation `0x36` across all 16 truth tables fails on all symmetric tables where `f_01 == f_10`.

5. **Log-Depth End-Around Carry, Pair Packing & Authoritative Hardware Cross-Links (`Faces II, VI`):**
   - For cyclic addition modulo $2^n - 1$ with $g_0 = a \mathbin{\&} b$, $p_0 = a \oplus b$, and $S = \lceil \log_2 n \rceil$ doubling rounds $g_{s+1} = g_s \mid (p_s \mathbin{\&} \operatorname{rotl}_n(g_s, 2^s))$, $p_{s+1} = p_s \mathbin{\&} \operatorname{rotl}_n(p_s, 2^s)$, the sum $(a \oplus b) \oplus \operatorname{rotl}_n(g_S, 1)$ computes exact ones'-complement addition across all $2^{2n}$ pairs, keeping $-0 = 2^n - 1$ distinct from $+0 = 0$.
   - For any byte pair $(u, v)$, $(h, k) = (u \mathbin{\&} v,\, u \oplus v)$ packs losslessly into 8 bits via low-$\operatorname{wt}(\neg k)$ $\mathrm{PEXT}(h, \neg k)$ and high-$\operatorname{wt}(k)$ $\mathrm{PEXT}(u, k)$ across all $65\,536$ pairs (`PEXT` parallel bit extract). (The unified 16-crossing mask operator `CROSS` lives in [`Scene Presentation & Standards`](scene_presentation_and_standards.md) §4, and excess-3 decimal conjugacy with `ge5(d)` lives in [`Arithmetic & Cyclotomy`](arithmetic_cyclotomy_and_transducers.md) §5.)
   - **Reason:** Cyclic carries wrapping to their originating coordinate encounter $p_i = 0$ and halt without double counting; $\operatorname{wt}(\neg k) + \operatorname{wt}(k) = 8$ conserves packed width ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md)).
   - **Failing Twin:** Stopping at $S = 2$ doubling rounds on width $n = 6$ ($2^2 < 6$) fails on `(a = 1, b = 63)` where a length-5 carry chain wraps around.

6. **Non-Reconstructing Trace ALU, Chiral 7-Bit Multiplier & 8x Dot Product (`Faces II, VI`):**
   - Encoding $w \in \mathbb{F}_2^7$ via $(s, t, a) \in \mathbb{F}_8^2 \times \mathbb{F}_2$ ($w_j = \operatorname{Tr}(s \alpha^j) \oplus a \oplus [\alpha^j = t]$) yields bit weight without reconstructing $w$: $w_0(s, t) = 4[s \neq 0] + [t \neq 0](1 - 2\operatorname{Tr}(s t))$, $\operatorname{wt}(s, t, a) = a(7 - w_0) + (1 - a) w_0$ (`128/128`).
   - Writing $a = c_a + s_a 2^{p_a}$ and $b = c_b + s_b 2^{p_b}$ ($c_a, c_b \in [7, 4, 3]$, $s_a, s_b \in \{-1, 0, +1\}$) yields multiply-free $a \cdot b = c_a c_b + s_b(c_a \ll p_b) + s_a(b \ll p_a)$ (`16,384/16,384`), while $\operatorname{dot}_7(a, w) = 7 - 2\operatorname{wt}(a \oplus w)$ compresses 128-row tables `8x` down to 16 codewords via single-bit delta $\pm 2$.
   - **Reason:** Flipping single error bit $e$ switches one coordinate of $a \oplus c$, shifting the $\pm 1$ inner product by $\mp 2$ ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md)).
   - **Failing Twin:** Dropping the sign bit $s_a$ fails whenever bit $p_a$ of $a$ equals $0$ (half of all non-codewords).

---

## 5. Transverse Error Protection, Exact Accumulation & Reflected Block Folding

**Space Bridged:** Between finite-precision hardware registers (BF16 exponents, ARM64 `cneg -2^63`, modulo wrap jumps) and exact algebraic protection (`GF(16)` cubic syndromes, `(M, h, tau)` tail trits, and continuous reflected block folding).

1. **Transverse $\mathbb{F}_{16}$ Cubic Non-Collision Law (`Faces II, IV`):**
   - Over $\mathbb{F}_{16} = \mathbb{F}_2[x]/(x^4 + x + 1)$, every distinct triple $\{a, b, c\}$ satisfies $(a \oplus b \oplus c)^3 \oplus a^3 \oplus b^3 \oplus c^3 = (a \oplus b)(b \oplus c)(c \oplus a) \neq 0$ (`0/560` collisions). Pairing position XOR $P_1 = \bigoplus_k p_k k$ with cubic syndrome $P_3 = \bigoplus_k p_k k^3$ separates `560/560` weight-3 same-bit flips from single-bit faults, while seed `0xA5` in the 8-bit check polynomial catches all-zero wipes and partner corruption.
   - **Reason:** Characteristic-2 expansion cancels all mixed squares pairwise except $(a+b)(b+c)(c+a) \neq 0$ ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Residual Closure`](../axioms/residual_closure.md)).
   - **Failing Twin:** Omitting $P_3$ aliases every 3-bit burst at $(a, b, c)$ onto single bit $a \oplus b \oplus c$, triggering silent 4-weight miscorrection (`560/560`).

2. **BF16 Winding Prism, Residual-Closed Infinitesimal Tail & Silicon Overflow Traps (`Faces III, VI, VIII`):**
   - When BF16 block exponents span at most $32$ values `[min_exp, min_exp + 31]`, pivot `base_r = min_exp + 8` splits every exponent into 2-bit winding $w = \lfloor(\text{exp} - \text{base\_r})/8\rfloor + 1 \in \{0..3\}$ and 3-bit residual $\delta \in \{0..7\}$ (`8x` compression `8192 B -> 1024 B`, bit-identical to 128-bit exact sums). Retaining $(M, h, \tau)$ with mantissa $M$, half-ULP $h \in \{0, 1\}$, and tail sign $\tau \in \{-1, 0, +1\}$ separates $1 + 2^{-41} + 2^{-45}$, tie $1 + 2^{-41}$, and $1 + 2^{-41} - 2^{-45}$ with zero ULP error, while $(A \mathbin{\&} E) \mid (Q \mathbin{\&} \neg E) = Q \oplus ((A \oplus Q) \mathbin{\&} E)$ linearizes conditional bit insert.
   - Two register traps require explicit integer guards: two's-complement negation of $-2^{63}$ (`cneg` self-fixed point wraps to $-2^{63}$) and float-to-integer conversions that write only zero flags while clearing overflow flags (for pair-doubling $\Sigma\Delta$ quantizer $2\times$ DC gain, see [`Polytemporal Retiming`](polytemporal_retiming_plural_jitter_and_differential_upgrades.md) §4).
   - **Reason:** Centering pivot at `min_exp + 8` covers $[-8, +23]$ in 4 tiers while tail trit $\tau$ preserves strict rounding order across every half-ULP tie ([`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md), [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md)).
   - **Failing Twin:** Dropping tail trit $\tau$ merges $1 + 2^{-41} + 2^{-45}$ with exact tie $1 + 2^{-41}$ (`1-ULP` drift), and shifting `min_exp` by $+1$ overflows top winding tier $w = 3$.

3. **Reflected Even/Odd Block Folding & Routed Near/Far Phase Lenses:**
   - Splitting position $p = k L_0 + r$ ($0 \le r < L_0$) with block parity $w = k \mathbin{\&} 1$, reflected coordinate $p_{\mathrm{folded}} = r$ ($w = 0$) or $L_0 - 1 - r$ ($w = 1$) caps unit steps at $|p_{\mathrm{folded}}(p+1) - p_{\mathrm{folded}}(p)| \le 1$, eliminating modulo jumps of size $L_0 - 1$. Keeping the identity lens inside near-field distances $\Delta = t - s \le L$ and routing octave-scaled plane winding only across $\Delta > L$ preserves exact short-range geometry while stabilizing extended spans.
   - **Reason:** Odd-block reflection aligns endpoints at block seams ($L_0 - 1$ meets $L_0 - 1$), turning discontinuous wraps into continuous triangular folds ([`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md)).
   - **Failing Twin:** Applying ordinary wrap $p \bmod L_0$ injects discontinuous boundary jumps of size $L_0 - 1$ at every multiple $k L_0$, while imposing distant octave scaling onto $\Delta \le L$ distorts local phase geometry.
