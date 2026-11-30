# Arithmetic, Cyclotomy & Carry Transducers

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) · [`Toric Interworking`](../axioms/toric_phase_interworking.md) · Terminology: [Number Theory, Quotient & Carry](../terminology/GLOSSARY.md) (`TR11`, `TR12`, `TR19`, `TR28`) · Companion Engine: `CyclotomicTransducerAndNumberEngine` (`--audit-cyclotomic`, `--audit-monotone-mask`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Every positional numeral system invites a subtle inversion: treating digit-level rules in radix `10` or radix `2` as fundamental laws, when they are actually coordinate charts induced by integer quotients, remainders, and cyclic carry maps. Removing an arbitrary radix or fixed arity reveals the invariant partition behind it, exposing exact unit-root polynomial structure, rational vs. integral torsion separations, and mixed-radix carry commutation laws.

## 1. Bound Law, Arity Liberation & Universal Intertwiner Commutation

**Space Bridged:** Between fixed-radix / fixed-arity coordinate charts and the base-free relational fibers underneath them, showing when projections intertwine dynamics ($\pi \circ T = S \circ \pi$) and when channel zeroing uniquely identifies permutations.

1. **The Bound Law and Radix-Free Arity Liberation:**
   - Let $P$ be an ambient relational system and $B \subset P$ a bounded observation quotient via projection $\pi_B : P \to B$. Treating a fixed radix $b$ or fixed input arity $k$ as an intrinsic premise misattributes coordinate convenience to the underlying relation; releasing both reveals the exact **omission residual** $P \setminus B$ and lifts every $n$-ary relation to a multi-arity incidence fiber over arbitrary partition sizes.
   - **Reason:** A numeral radix $b$ and fixed arity $k$ act purely as coordinate charts on $\pi_B$ ([`Relational Whole`](../axioms/relational_whole.md)); changing the chart changes digit presentation while leaving both the relational fiber $\pi_B^{-1}(y)$ and the omission residual $P \setminus B$ invariant.
   - **Failing Twin:** Encoding a digit-level divisibility shortcut in one base as a universal law fails immediately under transport to a coprime base where digit symmetry breaks while the quotient fiber stays intact.

2. **Universal Intertwiner Commutation:**
   - Let dynamics $T : X \to X$ and $S : Y \to Y$ satisfy exact intertwining $\pi \circ T = S \circ \pi$ under projection $\pi : X \to Y$. Then every polynomial expression $p(T)$ and finite orbit sum commutes with $\pi$ ($\pi \circ p(T) = p(S) \circ \pi$), and the kernel fiber $\ker(\pi)$ remains $T$-invariant.
   - **Reason:** Induction on iterates yields $\pi \circ T^k = S^k \circ \pi$ for all $k \ge 0$, extending linearly to arbitrary polynomials over the coefficient ring ([`Relational Whole`](../axioms/relational_whole.md), [`Residual Closure`](../axioms/residual_closure.md)).
   - **Failing Twin:** If $\pi \circ T \neq S \circ \pi$ on even one boundary state, the single-step commutator defect $\Delta = \pi \circ T - S \circ \pi$ compounds across higher powers and breaks kernel invariance.

3. **Monotone-Mask Rank Law and Nonzero Rational Multipliers:**
   - On an open window register of length $N$, the monotone consecutive-mask operator $M_{N, g}$ of gap width $g \in \{1, \dots, N\}$ has exact rational rank $\operatorname{rank}_{\mathbb{Q}}(M_{N, g}) = N - g + 1$. On the full periodic ring, every nonzero rational multiplier $m \in \mathbb{Q} \setminus \{0\}$ preserves kernel dimension and intertwines the carry-defect equations identically.
   - **Reason:** Each window shift introduces one fresh pivot column until $N - g + 1$ independent rows span the image, leaving a $(g - 1)$-dimensional nullspace; scaling by $m \neq 0$ multiplies all minors by $m^r \neq 0$ ([`Residual Closure`](../axioms/residual_closure.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md)).
   - **Failing Twin:** Setting $m = 0$ collapses rank discontinuously, while periodic wrap-around windows of width $g$ acquire extra root-of-unity kernel vectors whenever $\gcd(g, N) > 1$.

4. **Permutation Identifiability and Directional Zeroing Closure:**
   - Across a finite labeled collection of channels shuffled by an unknown permutation $\sigma$, single-channel directional zeroing (zeroing one input while holding its complement fixed) identifies $\sigma$ uniquely in linear pass count and closes under composition.
   - **Reason:** Each isolated zeroing probe pins the unique output index whose channel residual vanishes, reconstructing a complete bijection across coordinates ([`Relational Whole`](../axioms/relational_whole.md), [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md)).
   - **Failing Twin:** Zeroing multiple channels simultaneously merges distinct permutation orbits whenever two suppressed channels carry matching aggregate weights.

---

## 2. Cyclic Multipliers, Cyclotomic Exhaustion & Unit-Root Divided Differences

**Space Bridged:** Between multiplicative unit orbits in $(\mathbb{Z}/m\mathbb{Z})^\times$ and cyclotomic factorizations $b^m - 1 = \prod_{d \mid m} \Phi_d(b)$, exposing Zsigmondy's unique $m = 6$ prime-exhaustion exception and the exact $\omega(n) \le 2$ boundary of binary divided-difference coefficients.

1. **Order-Index Transport & Cyclotomic Polynomial Division Identity:**
   - Let $m \ge 3$ be odd and $b$ coprime to $m$ ($\gcd(b, m) = 1$), with multiplicative order $L = \operatorname{ord}_m(b)$, coset count $H = \varphi(m) / L$ ($\varphi$ Euler's totient function), and primitive $n$-th roots of unity $\zeta_n^k$. Passing from base $b$ to a power $b^k$ shifts orbit length to $L_k = L / \gcd(L, k)$ and multiplies coset count by $\gcd(L, k)$, conserving $L_k H_k = \varphi(m)$.
   - For every integer $n \ge 1$, the cyclotomic polynomial $\Phi_n(X) = \prod_{\gcd(k, n) = 1} (X - \zeta_n^k)$ satisfies the exact product identity and boundary value
     $$X^n - 1 = \prod_{d \mid n} \Phi_d(X), \qquad \Phi_n(1) = \begin{cases} p & \text{if } n = p^k \text{ is a prime power } (k \ge 1), \\ 1 & \text{otherwise } (n > 1). \end{cases}$$
   - **Reason:** Subgroups of $(\mathbb{Z}/m\mathbb{Z})^\times$ partition reduced residues into equal cosets of size $L$, and divisor-sum Möbius inversion evaluates $\Phi_n(1)$ analytically ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md)).
   - **Failing Twin:** When $\gcd(b, m) > 1$, the map $r \mapsto br \bmod m$ forms a preperiodic tree rather than disjoint unit cycles, breaking $L_k H_k = \varphi(m)$.

2. **Unfrozen Cyclotomic Modulus Family ($b^m - 1$) & Zsigmondy Reabsorption ($m = 6$):**
   - Freezing a single Mersenne prime modulus $2^p - 1$ obscures multi-coset divisor structure. Across the full modulus family $b^m - 1 = \prod_{d \mid m} \Phi_d(b)$ (spanning composite periods such as $2^6 - 1 = 63$, $2^8 - 1 = 255$, $2^{12} - 1 = 4\,095$, and $10^6 - 1 = 999\,999 = 3^3 \cdot 7 \cdot 11 \cdot 13 \cdot 37$ with prime sub-periods $\{7: 6,\, 13: 6,\, 37: 3,\, 11: 2,\, 3: 1\}$), every exponent $m \ge 2$ admits a primitive prime divisor $q$ with $\operatorname{ord}_q(2) = m$ **except Zsigmondy's unique exception $m = 6$**: $\Phi_6(2) = 3 = \Phi_2(2)$ introduces zero fresh primes, so the 6-cycle reabsorbs completely into lower divisor cycles via the end-around fold $x \mapsto (x \mathbin{\&} (2^m - 1)) + (x \gg m) \equiv x \pmod{2^m - 1}$.
   - **Reason:** Retaining $\prod_{d \mid m} \Phi_d(b)$ exposes primitive prime exhaustion when $\Phi_6(2)$ factors strictly into primes already generated at $m = 2$ and $m = 3$.
   - **Failing Twin:** Assuming every increment $m \ge 2$ yields a fresh primitive prime dividing $2^m - 1$ fails sharply at $m = 6$, where $2^6 - 1 = 63 = 3^2 \cdot 7$ repeats primes from $m = 2$ and $m = 3$.

3. **Binary Coefficient Classifier for Unit-Root Divided Differences:**
   - Define the integer divided-difference polynomial at $X = 1$, letting $\omega(n)$ denote the count of distinct prime factors of $n$:
     $$Q_n(X) = \frac{\Phi_n(X) - \Phi_n(1)}{X - 1} \in \mathbb{Z}[X].$$
   - Every coefficient of $Q_n(X)$ lies in $\{0, 1\}$ **if and only if** $n = 1$, $n = 2^a$, or $\omega(n) = 2$. For distinct odd primes $n = pq$, the support of $Q_{pq}(X)$ equals the numerical-semigroup gap set of $\langle p, q \rangle$ with exact support count $\varphi(pq)/2 = (p - 1)(q - 1)/2$.
   - **Reason:** For $\omega(n) = 2$, $\Phi_{pq}(X)$ expands strictly with alternating coefficients $\pm 1$, so cumulative partial sums (the coefficients of $Q_n$) remain inside $\{0, 1\}$ ([`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md), [`Cohomology & Fiber Separation`](../axioms/cohomology_and_fiber_separation.md)).
   - **Failing Twin:** At the smallest three-prime integer $n = 30 = 2 \cdot 3 \cdot 5$, $Q_{30}(X)$ escapes binary confinement to $[-1, 2]$; at the smallest odd three-prime product $n = 105 = 3 \cdot 5 \cdot 7$, coefficients span $[-3, 4]$.

4. **Odd-Index Doubling Signed-Block Law:**
   - For every integer $n = 3^a p^b$ with prime $p > 3$ and exponents $a, b \ge 1$, the doubled-index difference $Q_n(X) - Q_{2n}(X)$ has every coefficient strictly in $\{-2, 0, +2\}$ (attaining both $+2$ and $-2$).
   - **Reason:** Because $\Phi_{2n}(X) = \Phi_n(-X)$ for odd $n$, subtracting $Q_{2n}$ cancels even-indexed cancellations and doubles only parity-flipping block transitions when $\omega(n) = 2$ ([`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md)).
   - **Failing Twin:** At $n = 105 = 3 \cdot 5 \cdot 7$ ($\omega(n) = 3$), $Q_{105}(X) - Q_{210}(X)$ breaks out of $\{-2, 0, +2\}$.

5. **Sixth-Power Prime-Support Law & Projective Divisor Contacts:**
   - Letting $\omega(k)$ denote distinct prime count and $\tau(k)$ denote positive divisor count, every integer base $b \ge 2$ satisfies the exact inclusion–exclusion identity
     $$\omega(b^6 - 1) = \omega(b - 1) + \omega(b + 1) + \omega(b^2 + b + 1) + \omega(b^2 - b + 1) - (b \bmod 2) - [3 \nmid b],$$
     attaining $2$ at $b = 2$, $3$ at $b = 3$, and at least $4$ for all $b \ge 4$.
   - Across projective-space sizes $N = (q^r - 1)/(q - 1)$ with $q \ge 2, r \ge 2$, the divisor-contact equation $N - r = \tau(q^r - q)$ holds uniquely at $(q, r) \in \{(2, 3), (13, 2), (25, 2)\}$; the rank-2 specialization $\tau(n(n+1)) = n$ holds uniquely at $n \in \{12, 24\}$; and the direct-power deficit $E(q, r) = q^r - 1 - r - \tau(q^r - 2)$ vanishes strictly at $\{(2, 3), (3, 1), (4, 1)\}$ while taking negative value $-1$ uniquely at $(2, 2)$.
   - **Reason:** Pairwise greatest common divisors among $\{b - 1, b + 1, b^2 + b + 1, b^2 - b + 1\}$ lie strictly in $\{1, 2, 3\}$, while divisor counts grow subpolynomially against $q^r$ ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md)).
   - **Failing Twin:** Omitting the parity term $(b \bmod 2)$ or ternary indicator $[3 \nmid b]$ double-counts shared primes $2$ and $3$ on odd or $3$-indivisible bases.

6. **First Full-Period Prime Product Law, Void Reflection & Quadratic-Character Orbit Switch:**
   - Let $3 = \ell_1 < \ell_2 < \dots < \ell_k = P$ be consecutive odd primes. Across one full modulus $M = \prod_{j=1}^k \ell_j$, the number of bases $b \in \{0, \dots, M - 1\}$ whose first full-period prime is $P$ equals
     $$C(P) = \varphi(P - 1) \prod_{3 \le \ell < P} \bigl(\ell - \varphi(\ell - 1)\bigr).$$
   - For $2 \le p < b$ with $\gcd(b, p) = 1$, the $b - p + 1$ void digits omitted by $\{\lfloor br / p \rfloor : 1 \le r < p\}$ are characterized exactly by $0 \le (dp \bmod b) \le b - p$, closed under reflection $d \mapsto (b - 1) - d$ with fixed center $(b - 1)/2$ iff $b$ is odd and $b - p$ is even.
   - For odd prime $p$ with $\gcd(b, p) = 1$, coset index $H = (p - 1)/\operatorname{ord}_p(b)$ is even iff $b$ is a quadratic residue mod $p$ (constant quadratic character along orbits) and odd iff character alternates strictly. For odd $q \ge 3$, $x = 2^{(q+1)/2}$ solves $x^2 \equiv 2 \pmod{2^q - 1}$ with $\operatorname{ord}_{2^q - 1}(2) = q$ (more generally $X = 2^e$ solves $X^d \equiv 2 \pmod{2^n - 1}$ when $ed \equiv 1 \pmod n$), and for full-period pairs $(b, p)$, discrete-log seam jumps $j_k = \operatorname{ind}_b(1 + k^{-1} \bmod p)$ ($1 \le k \le p - 2$) are distinct with $\sum j_k \equiv (p - 1)/2 \pmod{p - 1}$.
   - **Reason:** Coprime-moduli remainder maps factor independent prime conditions, multiplication by $p$ inverts floor voids onto residue intervals, and subgroup index parity in $(\mathbb{Z}/p\mathbb{Z})^\times$ tracks quadratic character ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md), [`Cohomology & Fiber Separation`](../axioms/cohomology_and_fiber_separation.md)).
   - **Failing Twin:** Whenever $p \mid b$, the multiplicative order modulo $p$ vanishes and the non-trivial floor-void interval collapses.

---

## 3. Prime-Power Cocycle Injectivity, Successor-Graph Determinants & Window Attainment

**Space Bridged:** Between rational invertibility ($\det \neq 0$ over $\mathbb{Q}$) and integral lattice attainment ($\mathbb{Z}^n$), showing where primitive 6th roots open composite kernels and where $\det = 1,295 \neq 0$ still admits zero integer solutions.

1. **Prime-Power Class-One Cocycle Rational Injectivity vs. Composite Singularity:**
   - Consider the $m \times m$ cyclic circulant operator $C_m(a)$ over $\mathbb{Q}^m$ with alternating class-one symbol $a = (1, -1, 1, 0, \dots, 0)$ (symbol polynomial $\Phi_6(z) = 1 - z + z^2$). For every prime power $m = p^k \ge 3$ (and every $m$ with $6 \nmid m$), $\det C_m(a) \neq 0$, so $C_m(a)$ is rationally injective.
   - **Reason:** Eigenvalues of $C_m(a)$ are $\Phi_6(\zeta_m^j)$, vanishing precisely when a primitive $6$-th root of unity is an $m$-th root of unity, i.e. $6 \mid m$ ([`Residual Closure`](../axioms/residual_closure.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md)).
   - **Failing Twin:** At $m = 6$, $\det C_6(a) = 0$ with nonzero kernel vector $v = (1, 0, -1, -1, 0, 1)^T$ satisfying $C_6(a) v = 0$.

2. **Successor-Graph Determinant Law:**
   - Let $f : \{1, \dots, n\} \to \{1, \dots, n\}$ be any functional directed graph with adjacency matrix $T_{ij} = \delta_{f(i), j}$, directed cycle set $\mathcal{C}$, and weights $b_1, \dots, b_n$. Then
     $$\det\bigl(\operatorname{diag}(b_1, \dots, b_n) - T\bigr) = \left(\prod_{x \notin \mathcal{C}} b_x\right) \prod_{C \in \mathcal{C}} \left(\prod_{x \in C} b_x - 1\right).$$
   - **Reason:** Topological ordering places transient nodes before cycles, yielding a block-triangular matrix with scalar pivots $b_x$ on transients and cyclic bidiagonal cycle blocks ([`Residual Closure`](../axioms/residual_closure.md), [`Terminal Return`](../axioms/terminal_return_and_continuation.md)).
   - **Failing Twin:** Redirecting one cycle edge to enter a transient tree replaces its factor $(\prod_{x \in C} b_x - 1)$ with $\prod_{x \in C} b_x$.

3. **Cyclic-Window Rational-vs.-Integer Attainment Separation:**
   - Letting $P_4$ denote the $4 \times 4$ cyclic shift permutation matrix, $(6I - P_4) x = (1, 1, 1, 1)^T$ admits the unique rational vector $x = (\frac{1}{5}, \frac{1}{5}, \frac{1}{5}, \frac{1}{5})^T \in \mathbb{Q}^4$ yet has an empty integer solution set in $\mathbb{Z}^4$, even though $\det(6I - P_4) = 6^4 - 1 = 1\,295 \neq 0$.
   - **Reason:** Summing rows gives $5\sum x_i = 4$, which lies outside $5\mathbb{Z}$; nonzero determinant guarantees $\mathbb{Q}$-invertibility without unimodular $\mathbb{Z}$-surjectivity ([`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md)).
   - **Failing Twin:** Replacing right-hand vector $(1, 1, 1, 1)^T$ with $(5, 5, 5, 5)^T$ lands inside the integer image and restores $x = (1, 1, 1, 1)^T \in \mathbb{Z}^4$.

---

## 4. Zero-Multiply Carry Transducers, Order-$N$ Projectors & Full 16-Address Inverses

**Space Bridged:** Between sparse carry-shift automata and exact integer linear algebra, replacing multiplication with bounded carry matrices, orthogonal Ramanujan divisor projectors, and unimodular ($\det = \pm 1$) transition inverses.

1. **Two-Sided Carry-Shift Matrix, Zero-Multiply Profile & Nested Widths:**
   - For odd multiplier $u$ and shift indeterminate $z$, the Laurent-polynomial carry-shift operator $U_u(z)$ encodes carry propagation across periodic digit windows via sparse integer matrix transitions with zero multiplication instructions. Carry profiles of base-$b$ multiplication by $u$ stay bounded in $\{0, \dots, u - 1\}$, and nested widths refine by block summation.
   - **Reason:** Carry emission is an integer floor quotient coupled by shift operator $z$, turning carry recursion into sparse integer linear algebra ([`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md)).
   - **Failing Twin:** Dropping the wrap-around shift edge breaks periodic invariance and injects a cumulative carry deficit at the top digit place.

2. **Divisor-Sum Character Weights, Binomial Inversion & Order-$N$ Projectors:**
   - Letting $\mu$ denote the Möbius function and $g = \gcd(q, n)$, Ramanujan's divisor-sum weights $c_q(n) = \sum_{\gcd(a, q) = 1} \zeta_q^{an} = \mu(q / g)\,\varphi(q) / \varphi(q / g)$ are exact integers forming orthogonal projectors across divisor sectors of $N$.
   - Lower-triangular Pascal matrices $P_{ij} = \binom{i}{j}$ and $\tilde{P}_{ij} = (-1)^{i-j} \binom{i}{j}$ satisfy $P \tilde{P} = I$ over $\mathbb{Z}$; reduced modulo $2$, $P \bmod 2$ is an exact involution ($(P \bmod 2)^2 = I$ over $\mathbb{F}_2$).
   - **Reason:** Character orthogonality over $(\mathbb{Z}/q\mathbb{Z})^\times$ yields exact integer weights, and $(I + \Delta)(I + \Delta)^{-1} = I$ inverts finite differences universally ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md), [`Cohomology & Fiber Separation`](../axioms/cohomology_and_fiber_separation.md)).
   - **Failing Twin:** Omitting the factor $\mu(q / g)$ breaks orthogonality across divisor sectors whenever $N$ is composite.

3. **Cyclic-Number Kaprekar Relation, Digit Convolution & Centered Morph:**
   - Letting $W = 142\,857 = (10^6 - 1)/7$ and $Q = 999\,999 = 10^6 - 1$, scalar Kaprekar self-reproduction obeys $W^2 = W + 20\,408\,Q$. Meanwhile, digit vector $w = (1, 4, 2, 8, 5, 7)$ factors via circular convolution $f = g * h$ ($\det F_h = 96\,525$) with autocorrelation $[159, 110, 133, 84, 133, 110]$ (sidelobe margin $26$), while centered remainder morph $\beta = (1, 3, 2, -1, -3, -2)$ satisfies $\sum \beta_i = 0$, $\sum \beta_i^2 = 28$, $3\beta_i \equiv \beta_{i+1} \pmod 7$, and $2\beta_i \equiv \beta_{i+2} \pmod 7$.
   - **Reason:** Since $10^k \bmod 7$ visits all nonzero residues with $10^3 \equiv -1 \pmod 7$, half-period sums equal $9$, locking the circulant spectrum and autocorrelation margin ([`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md), [`Chiral Orientation`](../axioms/chiral_orientation_and_horizon.md)).
   - **Failing Twin:** Permuting the final digits to $(1, 4, 2, 8, 7, 5)$ breaks half-period complementarity and alters the autocorrelation margin away from $26$.

4. **Full 16-Address and 6-Actor Unimodular Inverses:**
   - Integer coupling operators on the 16-address binary incidence frame and 6-actor cyclic transition lattice satisfy $\det M = \pm 1$, yielding exact integer inverses $M^{-1}$ with zero denominator growth across arbitrarily deep compositions.
   - **Reason:** Unimodularity ($\det M = \pm 1$) is necessary and sufficient for $M^{-1}$ to have integer entries ([`Source Substantiation`](../axioms/source_substantiation.md), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md)).
   - **Failing Twin:** Perturbing a single entry so $|\det M| \ge 2$ forces denominators into $M^{-1}$ and opens a nontrivial torsion cokernel $\mathbb{Z}/|\det M|\mathbb{Z}$.

---

## 5. Complement Complexes, Mixed-Radix Telescopes, Carry Towers & Orbit Fibers

**Space Bridged:** Between fixed-radix digit arithmetic and zero-divisor-safe ring algebra, tracking the exact discrete product rule under radix changes ($\Delta \beta \neq 0$), odd-modulus carry-complement towers, and division-free polynomial divided differences.

1. **Reflection-Displacement Algebra, Excess-3 Conjugacy & Mixed-Radix Wall Telescope:**
   - Complement reflection $C_w(x) = w - x$ about wall $w$ composes pairwise into pure translation $C_{w_2}(C_{w_1}(x)) = x + (w_2 - w_1)$ and triply into shifted reflection $C_{w_3}(C_{w_2}(C_{w_1}(x))) = C_{w_3 - w_2 + w_1}(x)$. On decimal digits $d \in \{0, \dots, 9\}$, excess-3 encoding conjugates 4-bit complementation directly to 9's complement: $15 - (d + 3) = (9 - d) + 3$, paired with carry-free majority-five predicate $\mathrm{ge5}(d) = d_3 \mid (d_2 \mathbin{\&} (d_1 \mid d_0))$ over binary bits $(d_3, d_2, d_1, d_0)$.
   - Across any mixed-radix tuple $(\beta_1, \dots, \beta_k)$ with place weights $w_i = \prod_{j > i} \beta_j$ and $B = \prod \beta_j$, per-place complements $d_i' = (\beta_i - 1) - d_i$ satisfy $\sum w_i d_i' = B - 1 - \sum w_i d_i$. Under dynamic radix change $\Delta \beta = \beta_1 - \beta_0$, carry-coupled words $W = D + L_\beta(K)$ obey the exact discrete product rule
     $$\Delta W = \Delta D + L_{\beta_0}(\Delta K) + \operatorname{diag}(\Delta \beta)\, K_{\text{new}}.$$
   - **Reason:** Telescoping $\sum w_i(\beta_i - 1) = B - 1$ holds for every finite product of radices, and $\Delta(XY) = (\Delta X) Y_{\text{new}} + X_{\text{old}} (\Delta Y)$ holds universally ([`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md); silicon prefix carry cross-linked in [`Silicon Bit Routing`](silicon_bit_routing_and_carriers.md) §4).
   - **Failing Twin:** Applying constant-radix differencing during a radix change omits $\operatorname{diag}(\Delta \beta) K_{\text{new}}$ and leaks carry error whenever $\Delta \beta \neq 0$.

2. **Universal Odd-Modulus Carry-Complement Tower & Zero-Lift Witness:**
   - For odd modulus $m = 2h + 1$, complementary subsets $S$ and $S^c = \{0, \dots, m - 1\} \setminus S$ can emit **identical** raw floor-digit vectors $U_S = U_{S^c}$, yet their exact carry vectors satisfy $c_S + c_{S^c} = (h - 1)\mathbf{1}$ once the zero-residue indicator $x_0 = \mathbf{1}_{0 \in S}$ (witness section $A = B x_0$) is retained (witness at $m = 9, b = 2, p = 6, S = \{1, 8, 2, 7\}$: $U_S = U_{S^c} = (2,2,2,2,2,2)$, while $c_S = (2,\dots,2)$ and $c_{S^c} = (1,\dots,1)$ sum to $h - 1 = 3$).
   - **Reason:** Raw floor emission deletes the $r = 0$ contribution, whereas full cyclic balance retains offset $x_0$ separating $S$ from $S^c$ ([`Relational Whole`](../axioms/relational_whole.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md)).
   - **Failing Twin:** Discarding the $r = 0$ witness collapses $S$ and $S^c$ onto indistinguishable raw emissions.

3. **Half-Period No-Cascade Pairing & Parameter Recovery From Unordered Digits:**
   - Whenever $\gcd(b, m) = 1$, $L = \operatorname{ord}_m(b) = 2h$ is even, and $b^h \equiv -1 \pmod m$, the repeating base-$b$ digits of $1/m$ satisfy exact carry-free pairing $d_j + d_{j+h} = b - 1$ ($0 \le j < h$), allowing the unordered digit multiset alone to recover $b = \min(d) + \max(d) + 1$ and $L = 2\sum d_j / (b - 1)$.
   - **Reason:** Since $b^h r \equiv -r \pmod m$, remainders pair as $(r, m - r)$, forcing $\lfloor br/m \rfloor + \lfloor b(m - r)/m \rfloor = b - 1$ ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md)).
   - **Failing Twin:** At $(m = 21, b = 10)$, period $L = 6$ is even yet $10^3 \equiv 13 \not\equiv -1 \pmod{21}$, so $1/21 = \overline{047619}$ breaks half-period pairing ($0 + 6 = 6 \neq 9$).

4. **Cyclic-Orbit Census, 7-Syndrome Target Recurrence, Mixed-Radix Contrast & Unit-Root Count:**
   - Cyclic orbits of $n$-tuples over $r$ symbols number $B(n, r) = \frac{1}{n} \sum_{d \mid n} \varphi(d) r^{n/d}$; 7-syndrome affine target fibers $c_0(a) = 28 \cdot 4^a - 42 \cdot 2^a + 21$ ($7, 49, 301, 1477, \dots$) satisfy $c_0(a + 2) - 6 c_0(a + 1) + 8 c_0(a) = 63$.
   - Over $\mathbb{Z}/B\mathbb{Z}$, the nonzero-residue indicator has constant non-principal character ratio $1/(B - 1)$; unit-group $k$-th root count $\Delta_n^{\mathrm{roots}}(k) = |\{x \in (\mathbb{Z}/n\mathbb{Z})^\times : x^k \equiv 1 \pmod n\}|$ factors multiplicatively across prime powers (equaling $\gcd(k, \varphi(p^a))$ for odd $p$); and root lattices $A_{m-1} = \{x \in \mathbb{Z}^m : \sum x_i = 0\}$ convolve norm shells across blocks ($A_2$ has $6$ norm-$2$ roots and $6$ norm-$6$ vectors; $A_1 \times A_1$ has $4$ norm-$2$ and $4$ norm-$4$).
   - **Reason:** Group-action orbit counting, inclusion–exclusion over linear subspaces, character orthogonality, and lattice-shell quadratic forms all reduce to exact integer sums ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Toric Interworking`](../axioms/toric_phase_interworking.md), [`Cohomology & Fiber Separation`](../axioms/cohomology_and_fiber_separation.md)).
   - **Failing Twin:** Applying odd-prime formulas to $2^3 = 8$ forgets $(\mathbb{Z}/8\mathbb{Z})^\times \cong C_2 \times C_2$ and predicts $\Delta_{24}^{\mathrm{roots}}(2) = 4$ instead of exact $8$.

5. **Ring-General Divided Differences & Zero-Divisor-Safe Set Inversion:**
   - Over any commutative ring $R$ (including zero-divisor rings like $\mathbb{Z}/12\mathbb{Z}$), polynomial divided differences $[a, b]P$ and $[a, b, c]P$ are defined algebraically by exact polynomial quotient expansion without dividing by $(b - a)$, so
     $$P(x) = P(a) + (x - a)[a, b]P + (x - a)(x - b)[a, b, c]P + c_3(x - a)(x - b)(x - c)$$
     holds even when $b - a$ is a zero divisor (e.g., $a = 1, b = 7$ in $\mathbb{Z}/12\mathbb{Z}$). Similarly, subset upward-sum $Z(f)(S) = \sum_{T \subseteq S} f(T)$ inverts via $f(S) = \sum_{T \subseteq S} (-1)^{|S \setminus T|} Z(f)(T)$ in any ring without dividing by $2^n$.
   - **Reason:** Both polynomial division by monic $(X - a)$ and alternating subset inversion use only integer coefficients $\pm 1$ ([`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md)).
   - **Failing Twin:** Computing $(P(b) - P(a))/(b - a)$ numerically fails or becomes multivalued whenever $b - a$ is a zero divisor in $R$.
