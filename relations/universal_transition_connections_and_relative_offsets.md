# Universal Axiom-to-Axiom Transition Connections & Relative Offsets

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Relational Whole`](../axioms/relational_whole.md) · [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) · [`Residual Closure`](../axioms/residual_closure.md) · [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) · [`Cohomology & Fiber Separation`](../axioms/cohomology_and_fiber_separation.md) · [`Certified Archimedean Completion`](../axioms/certified_archimedean_completion.md) · Terminology: [Relative Offsets, Holonomy & Transitions](../terminology/GLOSSARY.md) (`TR181–TR200`) · Companion Engine: `UniversalTransitionBridgeEngine` (`--audit-universal-transitions`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Across discrete combinatorics, algebra, continuous spectral theory, and non-Archimedean arithmetic, the laws below are not separate results standing "beyond" the fifteen Core Axiom Faces — they are the **transition connections living in the spaces between faces**. Each section names the exact seam it bridges, the misunderstanding that forms when that seam is crossed carelessly, the exact rational or integer law that governs the crossing, and the failing twin that proves the seam cannot be ignored.

## 1. Transported Incidence, Relative Occurrence Offsets & Sharp $t$-Blind Integer Trades

**Generating Core Faces:** [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Residual Closure`](../axioms/residual_closure.md) (`Face IV`).
**Space Bridged:** Between situated occurrences at one stage and observations taken at a later stage (or across marginal projections). Treating a static marginal table as if it captured all joint structure misses how fibers pull back along transitions and how invisible trades hide strictly above marginal order $t$.

1. **Incidence as a Transported Reading & Offset Determination Law:**
   - For native continuation $T_{st} : X_s \to X_t$ satisfying $T_{su} = T_{tu} \circ T_{st}$ and reading $q_{t, j} : X_t \to Y_{t, j}$ with equality kernel $\operatorname{Eq}(q_{t, j}) = \{(x, x') : q_{t, j}(x) = q_{t, j}(x')\}$, incidence transports backwards identically by pullback:
     $$E_{s; t, j} = (T_{st} \times T_{st})^{-1}\operatorname{Eq}(q_{t, j}) = \operatorname{Eq}(q_{t, j} \circ T_{st}), \qquad E_{s; u, j} = (T_{st} \times T_{st})^{-1} E_{t; u, j}.$$
   - Across permitted occurrence comparisons $L \subset \mathbb{Z}^{(X)}$, reading $A$ determines target $B$ identically **if and only if** $L \cap \ker A \subseteq \ker B$.
   - Simultaneous reading and occurrence shifts obey the symmetric midpoint expansion $A_1 x_1 - A_0 x_0 = A_0 \Delta x + \Delta A\, x_0 + \Delta A\,\Delta x = \bar{A}\Delta x + \Delta A\,\bar{x}$, while alternating interaction differences $D_S = \sum_{U \subseteq S}(-1)^{|S| - |U|} F(U)$ isolate joint coupling.
2. **Timed Shear Recruitment & Sharp $t$-Blind Integer Incidence Trade:**
   - On $\{0, 1\}^k$ (or any product $X_1 \times \dots \times X_k$), any nonzero integer offset $\delta = \delta^+ - \delta^-$ orthogonal to every $t$-coordinate marginal ($1 \le t \le k - 1$) satisfies the dimension-independent lower bound $\|\delta\|_1 \ge 2^{t + 1}$ ($\sum \delta^+ = \sum \delta^- \ge 2^t$), attained on any $(t + 1)$-dimensional binary subcube checkerboard and concentrated onto one coordinate marginal of mass $\pm 2^t$ by a single invertible $\mathrm{GL}_k(\mathbb{F}_2)$ shear without extra coordinates.
   - Simultaneously, transient 3D shear commutators $A_a B_b A_a^{-1} B_b^{-1}(x, y, z) = (x + a b z, y, z)$ feed forward into downstream map $U(x, y, z) = (x, y + c x, z)$ as $(a b z, c a b z, 0)$ without repeating the original encounter.

- **Reason:** Pushforward sums signed occurrence weights linearly along fibers, commuting kernel inclusions and Bool–Möbius interaction differences with native transitions, while slicing any $t$-blind integer trade along coordinate $t + 1$ yields two $(t - 1)$-blind slices of L1 mass at least $2^t$ each.
- **Failing Twin:** Synchronizing shear clocks ($s = t$ in $(x + t y, y)$) leaves $y$-fibers permanently collided, and comparing collapsed differences $(1, 0)$ vs. $(2, 1)$ on $x \mapsto x^2$ treats offset `1` and `3` identically after erasing basepoint placement.

---

## 2. Invariant-Type Discipline, Persistence-Under-Repair & Gauge-Invariant Sachs–Holonomy

**Generating Core Faces:** [`Residual Closure`](../axioms/residual_closure.md) (`Face IV`), [`Cohomology & Fiber Separation`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).
**Space Bridged:** Between algebraic non-splitting ($H^2$) and spectral positivity ($n_-(H) = 0$), and between discrete graph cycles and continuous complex vertex gauges. Treating every nonzero cocycle as total failure — or freezing non-tree graph edges to real numbers — discards genuine compatible forms and multi-loop holonomies.

1. **Persistence-Under-Admissible-Repair Trichotomy:**
   - Obstructions under re-sectioning divide into three distinct invariant types relative to declared compatibility requirements:
     - `REPAIRABLE`: exact 2-coboundary $\delta h$ removed by shifting section $s \mapsto s + h$;
     - `DISPLACEABLE` yet spectrally positive: nonzero class $[\omega] \neq 0 \in H^2(Q, A_\phi)$ remaining consistent unless group-homomorphic splitting is mandated (over $(\mathbb{Z}/2\mathbb{Z})^2$, Pauli matrices $X, Z$ satisfy $XZ = -ZX$ yet yield Hilbert–Schmidt Gram matrix $\frac{1}{2}\operatorname{tr}(U_a^T U_b) = I_4 \succ 0$);
     - `INCOMPATIBLE`: strictly positive negative Sylvester index $n_-(H) > 0$, invariant under all invertible congruences $P^T H P$ and directly blocking any positive-semidefinite constraint.
2. **General Gauge-Invariant Sachs–Harary–Holonomy Determinant (No Real-Edge Privilege):**
   - For any Hermitian graph Gram matrix $G_\Gamma$ with unit diagonal and arbitrary complex edge weights $g_e = G_{uv} \in \mathbb{Q}[i]$ ($\overline{g_{uv}} = g_{vu}$, unequal magnitudes and arbitrary phases across **every** edge), local vertex rephasings $G \mapsto D G D^\dagger$ leave $\det G_\Gamma$ invariant identically via exact Sachs cycle-cover expansion (summing over disjoint union covers $\mathcal{C}$ of 2-cycles $\mathcal{C}_{K_2}$ and oriented cycles $\vec{C} \in \mathcal{C}_{\ge 3}$ of length $\ell(C)$):
     $$\det G_\Gamma = \sum_{\mathcal{C}} (-1)^{|\mathcal{C}_{K_2}|} \prod_{e \in \mathcal{C}_{K_2}} |g_e|^2 \prod_{\vec{C} \in \mathcal{C}_{\ge 3}} (-1)^{\ell(C)-1}\,2\operatorname{Re}\!\left(\prod_{e \in C} g_e\right).$$
     On cycles $C_n$ ($n \ge 3$) with arbitrary weights and holonomy, $\det G_{C_n} = P_{\mathrm{match}}(C_n) - 2(-1)^n \operatorname{Re}(\prod_{e \in C_n} g_e)$ ($P_{\mathrm{match}}$ matching-defect polynomial); specializing to uniform edge magnitude $|g_e| = r$ and loop holonomy $\theta = \sum \phi_e$ recovers the Chebyshev-of-first-kind law $\det G_{C_n}(r, \theta) = 2 r^n [T_n(1/(2r)) - (-1)^n \cos\theta]$, locking the all-phases-admissible 3-cycle ceiling at $r_* = 1/2$ ($\det G_3(1/2, \pi) = 0$, refuting the false $1/\sqrt{3}$ guess at $\det G_3(4/7, \pi) = -121/343 < 0$, and fixing threshold $\cos\theta \ge 22/27$ at $r = 3/4$).

- **Reason:** Permutation cycle decompositions split into edge pairs $|g_e|^2$ and oriented length-$\ge 3$ cycles paired with their conjugates, cancelling all vertex gauges $D$ cleanly around every closed loop.
- **Failing Twin:** Freezing chordal or non-tree edges to real phases distorts multi-loop holonomies on $K_4$, and inferring indefinite Gram eigenvalues from $XZ = -ZX$ confuses cohomology obstruction with Sylvester signature.

---

## 3. Universal $k$-Pin Bézout–Vandermonde Functor & Fano Collinear Triple Moment Isolator

**Generating Core Faces:** [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`), [`Cohomology & Fiber Separation`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).
**Space Bridged:** Between single-site local checks and global moment/parity reconstruction across $\mathbb{Q}[X]$ and $\mathbb{F}_2^3$. A single zero-syndrome pin ($s_a = 0$ at $a = m$) can hide a global parity fault (`p = 1`) completely; two transverse pins or a collinear Fano triple expose it unconditionally.

1. **Universal $k$-Pin Bézout–Vandermonde Functor:**
   - On degree-$< N$ polynomials, pin evaluation $J_a(P) = (X - a)P$ (`S - aI` on moment streams $r^{(a)} = (S - aI)m$) obeys two-pin recovery $(b - a)m = r^{(a)} - r^{(b)}$ and cross-incidence $Q_{aa} + Q_{bb} - Q_{ab} - Q_{ba} = (a - b)^2 Q$. Across any $k \ge 2$ distinct pins $a_1, \dots, a_k \in \mathbb{Q}$, $(P_1, \dots, P_k) \mapsto \sum_{j=1}^k J_{a_j}(P_j)$ surjects onto degree-$\le N$ polynomials ($\operatorname{rank} = N + 1$) with kernel dimension $(k - 1)N - 1$.
2. **Hamming `[8, 4, 4]` Pin Calculus, Fano Collinear Triple Moment Isolator & `[10, 6, 3]` Window Boundary:**
   - For $w : \mathbb{F}_2^3 \to \mathbb{F}_2$ with parity $p = \bigoplus_v w(v)$ and vector moment $m = \bigoplus_v v\,w(v)$, puncturing at seat $a$ produces `[7, 4, 3]_2` syndrome $s_a = m \oplus a p$. Any two distinct pins determine $(p, m)$ via $s_a \oplus s_b = (a \oplus b)p$, while on every collinear Fano triple $\{a, b, c\}$ ($a \oplus b \oplus c = 0$), XORing all three syndromes isolates $m$ independently of $p$:
     $$s_a \oplus s_b \oplus s_c = m \qquad (\forall w \in \mathbb{F}_2^8,\ \forall \{a,b,c\}\text{ collinear}).$$
     Over $X^7 - 1 = (X + 1)g_1 g_2$, cyclic CRT remainders $(f \bmod g_1, f \bmod g_2)$ isolate the 64-state common mode until parity $f(1)$ restores all 128 states; on shortened `[10, 6, 3]_2` (`64` words, extended `[11, 6, 4]_2`), syndrome `1 ^ 4 ^ 8 = 13` steps outside in-window seats `{1..10}` with complement XOR shift `11`.

- **Reason:** Distinct monic linear factors $(X - a_j)$ are coprime in $\mathbb{Q}[X]$ while intersecting along multiples of $(X - a)(X - b)$, and $\mathbb{F}_2^3$ affine relabeling shifts $m \mapsto A m \oplus b p$ while fixing collinear triples $a \oplus b \oplus c = 0$.
- **Failing Twin:** Inspecting solely the unique zero-syndrome pin $a = m$ when $p = 1$ returns $s_a = 0$ while missing nonzero parity defect across all seven other coordinates.

---

## 4. Complete Discrete Spectral Inertia, Singular-Boundary Obstruction & Laguerre–Hankel Bridge

**Generating Core Faces:** [`Residual Closure`](../axioms/residual_closure.md) (`Face IV`), [`Cohomology & Fiber Separation`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).
**Space Bridged:** Between finite-order local derivative positivity ($L_m \ge 0$ or uncoupled diagonal blocks) and global spectral reality (negative Hankel inertia). Low-order Laguerre checks can stay blind to arbitrary order $m^*(k) \sim k - \sqrt{k}/2$ while fixed $2 \times 2$ Hermite blocks catch every off-real pair immediately.

1. **Complete Discrete Spectral Inertia, Shift Interlacing & Singular-Boundary Cross-Coupling:**
   - For any conjugation-invariant atomic measure with countable compact support accumulating solely at `0` and $\sum |w_j| < \infty$ (coincident atoms summed), analytic continuation of the Cauchy transform off support pins asymptotic negative Sylvester index $\sup_N n_-(H_N)$ identically to
     $$\sup_N n_-(H_N) = \#\{\text{negative-weight real atoms}\} + \#\{\text{nonreal conjugate pairs}\},$$
     where each complex pair emits a trace-$0$ $2 \times 2$ block $\bigl(\begin{smallmatrix} 2a & -2b \\ -2b & -2a \end{smallmatrix}\bigr)$ of eigenvalues $\pm 2|w|$. Shifted Hankel matrix $H_N^{(s+2)}$ embeds as a principal submatrix inside $H_{N+1}^{(s)}$, enforcing interlacing $n_-(H_{N+1}^{(s)}) - 1 \le n_-(H_N^{(s+2)}) \le n_-(H_{N+1}^{(s)})$, while odd shifts $s \mapsto s + 1$ flip sign only on negative real atoms. For full signed updates ($H_+ \succ 0$), $n_-(H_+ - V V^T) = \#\{\lambda(V^T H_+^{-1} V) > 1\}$; under Euclidean polynomial division $P = R + A U$, splitting $H_N$ into $H_k, H_{N-k}^{(A^2)}$ and cross-coupling $C$ shows any nonzero $C$ touching $\ker H_k$ forces indefiniteness despite semidefinite diagonal blocks ($\nu = -2\delta_1 + \delta_2 + \delta_3$ gives $H_1 = [0] \succeq 0$, $H_1^{(z^2)} = [11] \succ 0$, yet cross-coupling $C = [3]$ yields $\det H_2 = -9 < 0$).
2. **Exact Laguerre–Turán $\leftrightarrow$ Pinned Hankel Newton Bridge & Infinite Blindness Ladder:**
   - Setting $L_m(P)(x) = (-1)^m [t^{2m}]\,P(x + t) P(x - t)$ and reciprocal squares $y_k(x) = (x - r_k)^{-2}$ bridges elementary symmetric sums $e_m$ directly to pinned Hankel power sums $s_n(x) = \sum y_k(x)^n$:
     $$\frac{L_m(P)(x)}{P(x)^2} = e_m\bigl(y_1(x), \dots, y_d(x)\bigr), \qquad m\,e_m(y) = \sum_{j=1}^m (-1)^{j-1} e_{m-j}(y)\,s_j(x).$$
     On even twin $F(x) = (x^2 - 1)(x^4 + 4)$, $L_1(F) > 0$ globally on $\mathbb{R}$, $L_2(F)(1) = -151 < 0$, yet higher tiers $L_3 \dots L_6 > 0$ return positive; on $P_k(x) = x^k(x^2 + 1)$, exact closed form $L_m(P_k)(x)$ stays nonnegative through level $m = k$ for $1 \le k \le 6$, attains double-root tangency $(6x^2 - 1)^2$ at $k = 7$, opens a negative interval $(9x^2 - 1)(5x^2 - 1)$ at $k = 8$, and pushes first Laguerre failure threshold $m^*(k) \sim k - \sqrt{k}/2 \to \infty$, while $2 \times 2$ Hermite catches every $P_k$ at fixed order $N = 2$ ($\det H_2 = -2(k + 2) < 0$).

- **Reason:** Countable compact support leaves a connected complement where vanishing analytic moments extinguish all orthogonal complement vectors, while finite symmetric window $e_m$ regains positivity at high $m$ where signed Hankel eigenvalues stay permanently negative.
- **Failing Twin:** Checking $H_1 = [0] \succeq 0$ and $H_1^{(z^2)} = [11] \succ 0$ independently falsely certifies $-2\delta_1 + \delta_2 + \delta_3$ despite $\det H_2 = -9 < 0$, and truncating Laguerre verification at $L_1 \ge 0$ accepts $F(x) = (x^2 - 1)(x^4 + 4)$ and all $P_k(x)$.

---

## 5. Two-Site Jacobi Schur Cuts & Zero-Square-Root Monic Bond-Flux Self-Energy Bridge

**Generating Core Faces:** [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Residual Closure`](../axioms/residual_closure.md) (`Face IV`), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) (`Face XI`).
**Space Bridged:** Between eliminated interior lattice sites ($M$) and observable boundary resolvents ($G_{\{m,n\},\{m,n\}}$). Interior sites do not disappear upon elimination — they reappear as off-diagonal Schur transmission $T_{mn} = -\beta_{m+1}\beta_n g_{M, LR}(z)$ and rational monic bond flux $f_n(a)$.

1. **Two-Site Jacobi Schur Cut & Exact Two-Site Inertia:**
   - Excising interior sites $m < n$ from a symmetric tridiagonal Jacobi matrix $J$ (diagonal sites $b_k$, bond couplings $\beta_k$, total eigenstate resolvent $G(z) = (zI - J)^{-1}$) decomposes $J$ into left ($L$), interior bridge ($M$), and right ($R$) blocks with boundary self-energies $g_L, g_R, g_{M, LL}, g_{M, LR}, g_{M, RR}$ and exact $2 \times 2$ Schur complement
     $$\mathcal{D}_{m, n}(z) = \begin{pmatrix} z - b_m - \beta_m^2 g_L(z) - \beta_{m+1}^2 g_{M, LL}(z) & -\beta_{m+1}\beta_n\, g_{M, LR}(z) \\ -\beta_{m+1}\beta_n\, g_{M, LR}(z) & z - b_n - \beta_n^2 g_{M, RR}(z) - \beta_{n+1}^2 g_R(z) \end{pmatrix}$$
     obeying $\mathcal{D}_{m, n}(z)^{-1} = G_{\{m, n\}, \{m, n\}}(z)$ over $\mathbb{Q}$, exact inertia decomposition $N_J(a) = N_L(a) + N_M(a) + N_R(a) + n_-(\mathcal{D}_{m, n}(a))$, and site participation weight $p_n(\lambda) = 1 / D_n'(\lambda)$ via continued-fraction recursion $g_n^+ = (z - b_{n+1} - \beta_{n+2}^2 g_{n+1}^+)^{-1}$ (companion in [`Spectral Boundary`](spectral_boundary_and_physical_responses.md) §5).
2. **Zero-Square-Root Monic Bond-Flux $\leftrightarrow$ Site-Cut Bridge:**
   - Expressing couplings rationally via $\beta_n^2 = b_n = h_n / h_{n-1} \in \mathbb{Q}$ eliminates square roots identically: left resolvents equal monic orthogonal ratios $g_L^{(n)}(a) = p_{n-1}(a) / p_n(a)$, mapping weighted self-energy directly onto bond flux $f_n(a)$ and site-cut inverse $1/D_n(a)$ directly onto spectral measure weights:
     $$\frac{a\, p_n(a)^2}{h_n}\,\beta_n^2 g_L^{(n)}(a) = \frac{a\, p_n(a) p_{n-1}(a)}{h_{n-1}} = f_n(a), \qquad \frac{1}{D_n(a)} = \sum_{j=1}^M \frac{w_j}{2}\frac{p_n(x_j)^2}{h_n}\left(\frac{1}{a - x_j} + \frac{1}{a + x_j}\right).$$

- **Reason:** Block Gaussian elimination preserves both $(zI - J)$ determinants and Sylvester inertia indices through rational Schur complements $\mathcal{D}_{m, n}$ using squared couplings $\beta_k^2 \in \mathbb{Q}$ cleanly.
- **Failing Twin:** Dropping off-diagonal transmission $T_{mn} = -\beta_{m+1}\beta_n g_{M, LR}$ corrupts both $G_{mn}$ and coupled two-site inertia whenever bridge $M$ is nonempty.

---

## 6. Collective Heat-Flow Conserved Tower ($I_3 \dots I_6$), Cross-Cluster Coproduct & Hermite Unfolding

**Generating Core Faces:** [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Certified Completion`](../axioms/certified_archimedean_completion.md) (`Face XIII`).
**Space Bridged:** Between colliding individual root trajectories (where pairwise $(a - b)^{-1}$ terms blow up) and smooth symmetric power sums (where singularities cancel identically into conserved invariants $I_3 \dots I_6$ and the cross-cluster polynomial coproduct).

1. **All-Pairs Triple Cancellation, Linearized ODE & Exact Conserved Tower:**
   - Under backward heat flow $\partial_\tau F = -\partial_{xx} F$ on monic degree-$n$ polynomials $F(x, \tau) = \sum_{j=0}^n (-1)^j e_j(\tau) x^{n-j}$ with roots $x_1, \dots, x_n$ and mean $\bar{x}$, pair squared half-gaps $g_{ij} = (x_j - x_i)^2 / 4$ evolve via $g_{ij}' = 2 - 4 g_{ij} R_{ij}$ where $R_{ij}$ is the peer pair-interaction kernel summing identically to $-3/4$ over every ordered triple $(a < b < c)$, fixing $\frac{d}{d\tau}\sum_{i<j} g_{ij} = n^2(n - 1)/2$ and driving normalized roots toward Hermite equilibrium $z_*$ ($\|z(s) - z_*\| \le e^{-n(n-1)s}\|z(0) - z_*\|$). Because elementary symmetric coefficients satisfy linear ODE $e_j'(\tau) = -(n - j + 2)(n - j + 1)e_{j-2}(\tau)$, centered power sums $\mu_k = \sum (x_i - \bar{x})^k$ ($\mu_2' = 2n(n - 1)$) build four collision-regular polynomial invariants:
     $$I_3 = \mu_3, \quad I_4 = \mu_4 - \frac{2n - 3}{n(n - 1)}\mu_2^2, \quad I_5 = \mu_5 - \frac{5(n - 2)}{n(n - 1)}\mu_2 \mu_3, \quad I_6 = \mu_6 - \frac{3(2n - 5)}{n(n - 1)}I_4\mu_2 - \frac{(2n - 5)(2n - 3) + n(n - 1)}{n^2(n - 1)^2}\mu_2^3.$$
2. **All-Order Cross-Cluster Coproduct, Contour Transport & $m$-Fold Hermite Unfolding:**
   - Across any disjoint zero split $A \sqcup B$ with cluster power sums $p_r(A) = \sum_{a \in A} a^r$, singular terms $(a - b)^{-1}$ cancel identically at every order $k \ge 1$ into a polynomial coproduct
     $$2k \sum_{a \in A,\, b \in B}\left(\frac{a^{k-1}}{a - b} + \frac{b^{k-1}}{b - a}\right) = 2k \sum_{r=0}^{k-2} p_r(A)\,p_{k - 2 - r}(B).$$
     Along zero-avoiding contour $\Gamma$, log-derivative $U = F_z / F$ transports exterior residue $R(z)$ via $p_k'(\Gamma) = \frac{k}{2\pi i}\oint_\Gamma z^{k-1}(U_z + U^2)\,dz$; $m$-fold root collisions satisfy scaled Hermite unfolding $h^{-m/2} F(x_* + \sqrt{h}y, \tau_* + h) \to c H_m(y/2)$; and scalar comparison bounds $R_- \le R(\tau) \le R_+$ across $[0, s_*]$ bracket exact closure time via $s_*(R_-) \le s_* \le s_*(R_+)$ where $s_*(R) = -\log(1 - 2 R g_0)/(4R)$ from initial gap $g_0$.

- **Reason:** Normalizing $I_4 / \mu_2^2$ and $I_6 / \mu_2^3$ extracts invariant Hermite cumulants while Newton identities cancel pairwise denominator singularities cleanly at collisions.
- **Failing Twin:** Perturbing a single root velocity breaks $-3/4$ triple cancellation so $dI_4/d\tau \neq 0$, and freezing $R = R_0$ without comparison bounds omits interior remainder $-4\int e^{-4\int R}(R - R_0) g_0\,ds$.

---

## 7. Collatz Midy Reflection, Rhin-Free Scope-$r$ Descent, Same-Count Trade & Fair Tree

**Generating Core Faces:** [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`), [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md) (`Face IX`), [`Terminal Return`](../axioms/terminal_return_and_continuation.md) (`Face X`).
**Space Bridged:** Between finite parity-word scope bounds (`10 -> 01` swap ceilings and half-period Midy reflection) and probabilistic vs. deterministic long-run behavior (showing why almost-sure absorption on the fair $C/G$-tree fails uniform integrability and never proves deterministic $C$-only convergence).

1. **Rhin-Free Scope-$r$ Descent, Same-Count Trade & Sharpness Boundary:**
   - For generalized shortcut $T_q(x) = (3^e x + q e)/2$ and binary word $w$ of length $L$ with $k$ odd steps, write $W = 2^L$, $M = 3^k$, $\mu = W - M$, carry integer $C_w = \sum 2^i 3^h$, and $B = q C_w$. Adjacent swap `10 -> 01` at index $i$ with suffix odd count $h$ adds exact $\Delta B = q\,2^i 3^h$, bounding $C_w \le 2^{L - k}(3^k - 2^k) < W M / 2^k$ attained uniquely on $0^{L - k} 1^k$. Every contracting word ($W > M$) obeys positive normalized offset $t_r \ge 0$ ($\Delta_r \ge 0$) at scope $r \ge 2$ across all odd $1 \le q \le 2^{(r - 2)L + k}$ with no transcendence bounds; sharpest scope-2 failure arrives immediately past the threshold (`w = 0011`, $2^k = 4$: $t_2 = -1 < 0$ at $q = 17$, recovering $t_3 = 3 > 0$ at scope `3`). Prepending a genuine even vs. odd digit gives $2 T_{p0s}(x) - T_{ps}(x) = B_s / W_s$ vs. $2 T_{p1s}(x) - 3 T_{ps}(x) = (q M_s - B_s)/W_s$.
2. **Commuting Phase/Scope Lattice, Collatz Midy Theorem & Complementary Fair-Tree Non-Uniform Integrability:**
   - Phase rotation $j \mapsto j + 1$ ($t_{j+1, r} \equiv (3^{e_j}/2) t_{j, r}$) and scope shift $r \mapsto r + 1$ ($t_{j, r+1} \equiv W^{-1} t_{j, r}$) commute modulo $|\mu|$ and preserve reduced denominator $d = |\mu|/\gcd(|\mu|, q C)$. Whenever $2m = \operatorname{ord}_d(W)$ is even with $W^m \equiv -1 \pmod d$, the **Collatz Midy Theorem** pairs half-period scope offsets and base-$W$ digit complements:
     $$t_r + t_{r + m} = \mu, \qquad d_r + d_{r + m} = W - 1 \qquad (\forall\, W^r > q C).$$
     Under integer complement $J(x) = -1 - x$ ($G_q = J C_q J$ for $C_q(x) = (3x + q)/2$ or even $x/2$), $C_q(x) + G_q(x) = 2x + (q - 1)(x \bmod 2 - 1/2)$; the fair mixed $C/G$-tree preserves expected sum $2^L x$ on all $2^L$ timed cylinders while absorbing almost surely at `0` ($x \ge 0$) or `-1` ($x \le -1$), demonstrating failed uniform integrability cleanly without proving classical $C$-only convergence ([`Collatz Affine Transport`](collatz_affine_transport_and_carry_order.md)).

- **Reason:** Moving `1 -> 0` leftward concentrates powers of `3` earliest on $0^{L - k} 1^k$, while $W^m \equiv -1 \pmod d$ reflects $-q C W^{-r} \pmod \mu$ directly onto $\mu - t_r$.
- **Failing Twin:** Applying scope-2 bound $q \le 2^k$ to `w = 0011` at $q = 17 > 4$ breaks at scope `2` ($t_2 = -1 < 0$), and extrapolating almost-sure mixed-tree stopping to deterministic $C$-only orbits mistakes measure-one random behavior for a measure-zero itinerary.

---

## 8. Universal Multiplicative-Tile Density Indicator, Collision Cancellation & $3^k$ `OFF` Idempotents

**Generating Core Faces:** [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md) (`Face VIII`).
**Space Bridged:** Between local finite-prime Euler filters (including ramified zero states `c_j = 0`) and global Dirichlet density across arithmetic progressions. Naive linear character masks falsely excite ramified zeros, and finite missing-generator tiles force progression zeros that contradict Li–Radziwiłł nonvanishing under RH.

1. **Universal Fixed-Tile Exclusion Under RH & Exact `{0, 1}` Indicator Theorem:**
   - For any finite mixed prime tile $(S_{\mathrm{full}}, S_{\mathrm{sqf}})$ with missing-generator Dirichlet coefficients $c_S(k)$ and inverse convolution $c_S * d_S = \delta_1$, unique factorization confines $d_S(k) \in \{0, 1\}$ ($d_S(k) = 1$ iff $v_p(k) = 0$ on $S_{\mathrm{full}}$ and $v_p(k)$ is even on $S_{\mathrm{sqf}}$) with natural density
     $$\delta(\mathcal{M}_S) = \prod_{p \in S_{\mathrm{full}}} \frac{p - 1}{p} \cdot \prod_{p \in S_{\mathrm{sqf}}} \frac{p}{p + 1}.$$
     Expressing spectral measure $\eta = \sum_{k \ge 1} d_S(k) (D_k)_* \eta_S$ ($D_k$ dilation pushforward by $k$) over $\mathcal{M}_S$, which contains all $\varphi(Q)$ reduced progressions $\{a + nQ\}$ ($Q = \prod_{p \in S_{\mathrm{full}} \cup S_{\mathrm{sqf}}} p$), positivity of $\eta_S$ under RH would force a complete progression of critical-line zeros, contradicting Li–Radziwiłł nonvanishing unconditionally across all finite tiles without assuming ordinate-ratio irrationality and pinpointing negative atoms below the first nonvanishing height ($S_{\mathrm{full}} = \{2\}$ on $\eta = \{1, 3, 5\}$ cancels $\eta_S(3) = \eta_S(5) = 0$ before hitting $\eta_S(7) = \eta_S(9) = -1 < 0$).
2. **$3^k$ Ramified-`OFF`-Aware Character Idempotent Partition:**
   - In finite-prime Dirichlet characters allowing out-of-scope ramification (`c_j = 0`, the ramified `OFF` state distinct from unit phases $\pm 1$), each three-valued tuple $c \in \{-1, 0, +1\}^k$ is resolved completely by orthogonal polynomials $e_{+1}(c) = (c^2 + c)/2$, $e_{-1}(c) = (c^2 - c)/2$, and $e_0(c) = 1 - c^2$, generating all $3^k$ pairwise orthogonal idempotents summing to `1` and preserving midpoint offsets across ramification switches.

- **Reason:** Pairwise coprime omitted prime and prime-square generators produce square-free/square-even inverse indicators cleanly without repeating factorizations, while quadratic idempotents isolate ramified `0` coordinates before forming products.
- **Failing Twin:** Expanding $(1 + \chi_1)(1 - \chi_2)$ without quadratic $c^2$ annihilators assigns weight `+1` to ramified state $(0, 0)$ instead of `0`.

---

## 9. Exact Height-$h$ Honda Formal-Group $p$-adic Valuation Equality, Vertical Radius & Compact-FIP Guard

**Generating Core Faces:** [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) (`Face XI`), [`Certified Completion`](../axioms/certified_archimedean_completion.md) (`Face XIII`).
**Space Bridged:** Between ultrametric $p$-adic formal-group coefficients (where base-$p$ shift invariance locks exact equality with zero digit-sum loss) and Archimedean analytic/topological limits (where both ambient compactness and relative closedness are required to prevent limit escape points).

1. **Exact Height-$h$ Honda $p$-adic Valuation Equality & Mod-$p^{p^h - 1}$ Reduction:**
   - For prime $p$, formal group height $h \ge 1$, Honda formal logarithm $l_h(X) = X + \sum_{j \ge 1} X^{p^{hj}}/p^j$, compositional inverse $U_h(z) = l_h^{-1}(z) = \sum_{a \ge 1} u_a z^a$, and $q = p^h - 1$, divided-power coefficients $c_a = a!\, u_a$ vanish unless $a = 1 + m q$, stay exact integers for all $m \ge 0$, suffer **zero** base-$p$ Legendre digit-sum loss ($s_p(m p^h) = s_p(m)$), and obey exact valuation equality and unit congruence modulo $p^{p^h - 1}$:
     $$v_p\bigl(a!\,[z^a]U_h(z)\bigr) = m\,\frac{p^h - p}{p - 1}, \qquad \frac{c_{1 + m q}}{p^{m(p^h - p)/(p - 1)}} \equiv \frac{(-1)^m (m p^h)!}{m!\,p^{m(p^h - 1)/(p - 1)}} \pmod{p^{p^h - 1}}.$$
2. **Uniform Vertical Taylor Radius, Reciprocal Jensen Equivalence & Compact-FIP Closure Guard:**
   - Setting $F(s) = (-\zeta'/\zeta - (s - 1)^{-1})/(s(s - 1))$ cancels $(s - 1)^{-2}, (s - 1)^{-1}$ singularities at $s = 1$, leaving a simple pole of residue $\log(2\pi)$ at $s = 0$ and uniform vertical Taylor convergence radius $(\sigma - \beta_*)^{-1}$ ($\beta_* = \sup \operatorname{Re}\rho$) across every vertical line $\sigma > 1$. Scaled reciprocal Jensen polynomials $J_n(z) = \sum_{k=0}^n \frac{(n)_k}{n^k} a_k z^k \to F(z)$ ($(n)_k$ falling factorial) require zero prior root knowledge and hold all real roots iff all zeros of $F$ are real. Globally, finite-intersection chains guarantee nonempty limit intersection only when ambient carrier $B$ is compact and every nested slice $A_i$ is closed relative to $B$.

- **Reason:** Multiplication by $p^h$ leaves base-$p$ digit sum $s_p$ invariant, pinning the $j = 1$ Lagrange term at minimal valuation $m(p^h - p)/(p - 1)$ while every $j \ge 2$ term rises by at least $p^h - 1 \ge 1$, locking valuation and mod-$p^{p^h - 1}$ unit by ultrametric dominance.
- **Failing Twin:** Deforming the $j = 2$ formal-log denominator at $(p = 2, h = 2)$ from $2^2$ to $2^6$ breaks $j = 1$ dominance at $a = 16$ ($v_2(c_{16})$ drops `10 -> 9`), and dropping compactness or closedness permits $B = (0, 1], A_n = (0, 1/n]$ with nonempty finite meets yet empty intersection.

---

## 10. Scope-Calibrated Modularity, Distance Modulation & Character-Dithered Contact Interactions

**Generating Core Faces:** [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Source Substantiation`](../axioms/source_substantiation.md) (`Face V`), [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md) (`Face VIII`), [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md) (`Face IX`), [`Terminal Return`](../axioms/terminal_return_and_continuation.md) (`Face X`).
**Space Bridged:** Between static finite boundaries and the active continuum of emerging scopes where presence (`attained fibers`) and exclusion (`anti-incidence, carries, and blind fibers`) co-generate one another, showing how distance/stride modulation and character dithering over primal fields bring contact interactions through at each modularity.

1. **Presence–Exclusion Co-Generation Across Coprime Scopes:**
   - Across any coprime aperture $(b, m)$ with source-emitted word $c_{m, b}(a) = \lceil m(a + 1)/b \rceil - \lceil m a / b \rceil \in \{0, 1\}$, support overlap $C(d) = |S \cap (S - d)|$ and null persistence $N_2(d) = |N \cap (N - d)|$ satisfy $C(d) - (2m - b) = N_2(d)$ at every displacement $d \in \{0, \dots, b - 1\}$ (verified across `(7, 4), (10, 7), (12, 7), (15, 11)`). At `(10, 7)`, minimum nonzero Hamming distance $2(m - C(d)) = 2$ occurs strictly at $d \in \{3, 7\}$, bringing through the single 10-cycle contact graph without imposing an external metric.
2. **Distance/Stride Modulation & Character-Dithered Contact Isolation:**
   - On the 10-phase 7-bit chirotope embedding, half-turn stride $h = 5$ collapses all `128` states into `1` blind fiber (`8,128` unresolved pairs), whereas stepping stride by `1` to $h = 4$ or $h = 6$ splits all **`128 / 128`** singleton contact classes. Likewise, divisor-blind base `b = 2 | 6` annihilates `c = (1, 0, -1, 1, 0, -1)` identically until sheared base $b' = b + 6h$ (`b' = 8`) recovers all `6 / 6` coordinates over $\mathbb{Q}$.
   - Over $\mathbb{F}_2^3$ with signed character diagonals $D_p = \operatorname{diag}(\chi_p(a))$, character-dithered averaging $\frac{1}{8}\sum_{p \in \mathbb{F}_2^3} \chi_p(d)\, D_p \Gamma D_p$ isolates every off-diagonal XOR contact band $[a \oplus b = d]\,\Gamma_{a,b}$ across all `8 / 8` bands $d \in \{0, \dots, 7\}$.
3. **Scope-Calibrated Projective Modularity & `K -> K'` Leader-Exit Indicator:**
   - Across binary projective rungs $k \in \{1, 2, 3, 4\}$ ($N_k = 2^k - 1 \in \{1, 3, 7, 15\}$), tight packing $|C_k|(1 + N_k) = 2^{N_k}$ calibrates each scope to its exact width. On $k = 3$ (`[7, 4, 3]`, $0..127$), all `7 / 7` nonzero syndromes have in-bounds leaders $2^{s-1} < 128$; lifting into a 10-bit slice ($0..1023$) of $k = 4$ (`[15, 11, 3]`) hits syndrome `1 ^ 4 ^ 8 = 13` whose ambient leader `2^12 = 4096 >= 1024` exits the slice, turning `K -> K'` overflow into an exact indicator of scope misalignment.

- **Reason:** Inclusion–exclusion ties attained support $C(d)$ directly to excluded persistence $N_2(d)$; shifting stride off half-turn $h = m$ removes $v_2 = 0$ degeneracy; Walsh character orthogonality cancels all $a \oplus b \neq d$ entries; and checking leader bounds under $K \hookrightarrow K'$ detects scope exits before silent wrap corruption.
- **Failing Twin:** Evaluating the 10-phase chirotope strictly at $h = 5$ leaves all `128` states collapsed into `1` fiber, omitting $\chi_p(d)$ from character dithering annihilates all `7` off-diagonal contact bands ($a \neq b$) to `0`, and applying `[7, 4, 3]` in-bounds leader assumptions to a 10-bit `[15, 11, 3]` slice produces out-of-scope leader `4096 >= 1024`.

---

## 11. All-Phase Cocycles, Overlap Defect, Unbounded Tessellation & Three-Axis Complement Separation

**Generating Core Faces:** [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Residual Closure`](../axioms/residual_closure.md) (`Face IV`), [`Certified Completion`](../axioms/certified_archimedean_completion.md) (`Face XIII`), [`Typed Categories`](../axioms/typed_categories_and_functoriality.md) (`Face XV`).
**Space Bridged:** Between a scalar residual strength (`S(f)`), overlapping non-nested scopes (`Q_A, Q_B`), unbounded decimal/rational repeating fractions (`1/p`, Dalzell polynomial division), and distinct negation axes (`Containment` / `Distinction` / `Relation`). Treating all readings as a single scalar norm, one commuting projection lattice, or one Boolean complement loses stabilizer period order, `1/p` carry bonds, transcendental arctan remainders, and self-consistent eversion.

1. **All-Phase Translation Cocycle, Stabilizer Metric & Non-Commuting Settling:**
   - Under unitary translations $U_g$ of a finite abelian group $G$, phase shifts $C_g(f) = f - U_g f$ obey the exact 1-cocycle identity $C_{g+h}(f) = C_g(f) + U_g C_h(f)$, signed placement transport $U_g f - U_h f = U_g C_{h-g}(f)$, and average distance conservation $|G|^{-1} \sum_g \|C_g(f)\|^2 = 2\|(I - Q_G)f\|^2$, embedding the quotient $G / K$ ($K = \mathrm{Stab}_G(f)$) isometrically by $d_f(g+K, h+K) = \|C_{h-g}(f)\|$. For genuinely non-commuting involutions $V_j = I - 2 u_j u_j^T$ ($[V_1, V_2] \neq 0$, eigenvalues $\delta = 16/25$, $\Lambda = 34/25$ on $F^\perp$), settling step $I - \eta L$ contracts energy geometrically for $0 < \eta < 2/\Lambda$ while remaining invertible over $\mathbb{Q}$.
2. **Overlapping Scope Hilbert–Schmidt Defect & Non-Commuting Contraction:**
   - For overlapping partitions $A, B$ with finest common coarsening $C$, the squared Hilbert–Schmidt defect $D(A, B) = \|Q_A Q_B - Q_C\|_{\mathrm{HS}}^2 = \sum_c \sum_{a,b \subset c} (W_{ab} - W_a W_b / W_c)^2 / (W_a W_b)$ vanishes iff $[Q_A, Q_B] = 0$, decomposing compatible scenes into five orthogonal projections while forcing non-commuting contraction $(Q_A Q_B)^k - Q_C = (R_A R_B)^k$ with exact telescoping energy ledger $\|y_0\|^2 - \|y_k\|^2 = \sum_{j < k} \|y_j - y_{j+1}\|^2$.
3. **Carry Metric, `1/p` Unbounded Tessellation, Dalzell Rational Bridge & Mersenne Rotate-XOR Fold:**
   - Centered carry vectors satisfy $\langle e_m(u), e_m(v)\rangle = \min(a,b) - ab/m$ and $\|e_m(u) - e_m(v)\|^2 = E_m(u - v)$ (Euclidean metric $d(m-d)/m$, not $\min(d, m-d)^2$). A bare fraction $r_0 / q$ ($\gcd(b, q) = 1$) carries three coupled periodic streams: vinculum remainders $r_{k+1} = b r_k \bmod q$, digits $q_k = \lfloor b r_k / q \rfloor$, and period $L = \operatorname{ord}_q(b)$, containing its own complement $q - r_0$ iff $\exists j,\; b^j \equiv -1 \pmod{q / \gcd(r_0, q)}$ (`1/7` satisfies it while even-period `1/21` fails). Dividing $x^{4n}(1 - x)^{4n} = (1 + x^2) Q_n(x) + (-4)^n$ over $\mathbb{Q}[x]$ separates the rational quotient ($\int_0^1 Q_1 = 22/7$) from the constant remainder $(-4)^n$ mapped via $\arctan(1) = \pi/4$ to alternating rational bounds on $\pi$. Binary word concatenation of arbitrary bit-width $w$ closes under rotated Mersenne XOR folding $F_w^\oplus(a \| b) = \operatorname{rotl}_w(F_w^\oplus(a), |b|) \oplus F_w^\oplus(b)$.
4. **Three-Axis Complement Separation, Height-Independent Rational Eversion, $\ker(+)$, $C_9$ Eigenspaces & Collatz Rotation:**
   - Separating `Containment` ($K \setminus H$), `Distinction` (quotient residual $r = x - s(q(x))$), and `Relation` (eversion $V = 2Q - I$) dissolves finite self-reference conflations; reciprocal ratio $R = d^2/(A^2 + b^2)$ yields height-independent rational eversion $\frac{1 + R}{1 - R} = 1 + 2\frac{R}{1 - R} = \cosh(2a) > 1$ for every $d \neq 0$. Two-place addition quotients $\ker(+) = \mathrm{im}(P_-)$, reconstructing $(a, b)$ strictly when paired with $a - b$; base-10 $9$-complement $C_9(d) = 9 - d$ splits cleanly into antisymmetric $(-1)$ eigenspace $\{0, 3, 6, 9\}$ (matching the `(7, 10)` gap triad plus zero origin) and symmetric $(+1)$ eigenspace $\{1, 2, 4, 5, 7, 8\}$; and contracting parity-word rotation satisfies exact $2 B' = 3^e B + e\mu$ (preserving $\gcd(\mu, B)$ while shifting carry energy $E_\mu(B)$, e.g. `40/13 -> 36/13` on `(0, 0, 0, 1)`).

- **Reason:** All-phase cocycles, Dalzell polynomial remainders, and three-axis complement separation retain the exact subgroup, carry, and arctan residues that scalar energies, naive projections, or collapsed complements erase.
- **Failing Twin:** Confusing equal scalar residual norm on `(0, 1, 0, 1)` vs. `(0, 1, 1, 0)` misses distinct stabilizer periods (`2` vs. `1`); taking step $\eta = 1/\Lambda$ or $\eta > 2/\Lambda$ breaks invertibility or blows up settling energy; equating `22/7 = pi` drops the Dalzell remainder `(-4)^n`; even-period `1/21` splits from its complement (`10^3 = 13 != -1 mod 21`); unrotated plain XOR violates bit-length placement concat; and rotating `(0, 0, 0, 1)` leaves $\gcd = 1$ unchanged while shifting carry energy from `40/13` to `36/13`.
