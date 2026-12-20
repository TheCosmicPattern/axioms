# Rational Hilbert Orthogonality, Lax–Milgram Céa Bounds & Discrete CFL Stability

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) · [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) · [`Terminal Return`](../axioms/terminal_return_and_continuation.md) · [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) · Terminology: [Nullspace, Orthogonal Complements & Operators](../terminology/GLOSSARY.md) (`TR33`, `TR57–TR58`, `TR152–TR156`) · Companion Engine: `FunctionalAnalysisAndPDEEngine` (`--audit-analysis-and-pde`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Orthogonal projections, finite-element error bounds, and time-stepping PDE schemes are frequently written with floating-point normalization ($\|u\| = 1$), obscuring two exact structural truths: inner-product orthogonalization never requires square roots over $\mathbb{Q}$, and discrete forward time-stepping obeys sharp algebraic stability walls ($\nu \le 1$) and finite nilpotent resolvents that break discontinuously outside their coercive regime.

## 1. Square-Root-Free Rational Gram–Schmidt, Commutators & Reachability Duality

**Generating Core Faces**: [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Terminal Return`](../axioms/terminal_return_and_continuation.md) (`Face X`, Laws 1 & 2).

Let $G \in \mathbb{Q}^{n \times n}$ be a symmetric positive-definite inner-product matrix ($\langle u, v \rangle_G := u^T G v > 0$ for $u \neq 0$).

1. **Root-Free Rational Orthogonalization & Normal-Operator Commutator Guard:** Given linearly independent rational vectors $v_1, \dots, v_k \in \mathbb{Q}^n$, retaining squared norm $d_j = \langle u_j, u_j \rangle_G > 0$ without normalization produces exact rational $G$-orthogonal vectors
   $$u_i = v_i - \sum_{j < i} \frac{\langle u_j, v_i \rangle_G}{\langle u_j, u_j \rangle_G}\,u_j \in \mathbb{Q}^n, \qquad P_U = \sum_{j=1}^k \frac{u_j (u_j^T G)}{\langle u_j, u_j \rangle_G},$$
   whose idempotent projector $P_U^2 = P_U$ satisfies $(I - P_U)^T G P_U = 0$ identically over $\mathbb{Q}$. Every operator splits uniquely into symmetric plus skew parts $A = A_{\mathrm{sym}} + A_{\mathrm{skew}}$; commuting pairs $[A, B] = A B - B A = 0$ admit joint diagonalization over their rational eigenspaces, whereas $[A, B] \neq 0$ forces incompatible eigenvectors and strictly ordered composition precedence (`FIRST -> NEXT`).
2. **Pullback Degree Escape & Linear Reachability–Observability Transpose Duality:** On polynomial observables $\mathbb{Q}[x]$, Koopman composition pullback $(U f)(x) = f(T(x))$ is identically linear, yet whenever $\deg T \ge 2$ it expands degree strictly at every step ($\deg U(x^d) = d \deg T > d$) and escapes every finite-degree polynomial subspace ([`Face X`](../axioms/terminal_return_and_continuation.md)). Separately, any rational linear state system $(A, B, C)$ on $\mathbb{Q}^n$ is fully reachable iff $\mathcal{C}(A, B) = [B,\; A B,\; \dots,\; A^{n-1} B]$ has rank $n$ (otherwise exhibiting a nonzero uncontrollable dual mode $w^T \mathcal{C} = 0$), and satisfies exact transpose observability duality $\operatorname{rank}\mathcal{O}(A, C) = \operatorname{rank}\mathcal{C}(A^T, C^T)$.

- **Reason:** Keeping quadratic denominators $\langle u_j, u_j \rangle_G$ inside projections replaces unit division by exact rational fractions without radicals, while matrix transposition swaps column reachability $[B, AB, \dots]$ directly into stacked observability rows $[C; CA; \dots]$ of identical rational rank.
- **Space Bridged:** Bridges floating-point orthonormalization and exact rational $G$-orthogonal projection alongside commutator order obstructions, Koopman degree escape, and reachability–observability transpose duality.
- **Failing Twin:** Applying simultaneous eigenvectors calibrated for $A$ to a non-commuting partner $B$ ($[A, B] \neq 0$) leaves nonzero off-diagonal coupling errors proportional to $[A, B]$, and testing polynomial pullback invariance on quadratic maps ($T(x) = x^2$) breaks finite-degree subspace closure immediately.

---

## 2. Discrete Sturm–Liouville, Path Inverse Kernels & Lax–Milgram Céa Optimality

**Generating Core Faces**: [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) (`Face XI`).

Let $K \in \mathbb{Q}^{n \times n}$ be a symmetric positive-definite discrete elliptic/Galerkin stiffness matrix satisfying coercivity $v^T K v \ge \alpha \|v\|_2^2$ and continuity $|u^T K v| \le M \|u\|_2 \|v\|_2$ ($0 < \alpha \le M \in \mathbb{Q}$).

1. **Galerkin Orthogonality & Exact Rational Céa Energy Optimality:** Restricting $K u = f$ onto any subspace $V_h = \operatorname{col}(P_h) \subset \mathbb{Q}^n$ via the projected system $P_h^T K P_h \hat{u}_h = P_h^T f$ ($u_h = P_h \hat{u}_h$) enforces exact Galerkin $K$-orthogonality $w_h^T K (u - u_h) = 0$ for all $w_h \in V_h$, certifying exact **Céa energy optimality** and Euclidean quasi-optimality:
   $$\|u - u_h\|_K^2 \le \|u - w_h\|_K^2, \qquad \|u - u_h\|_2^2 \le \frac{M}{\alpha}\|u - w_h\|_2^2 \qquad \forall\, w_h \in V_h.$$
2. **Strictly Positive Discrete Path Inverse Kernel & Maximum Principle:** On a path of $N$ equal segments ($N - 1$ interior nodes) with discrete Sturm–Liouville second-difference operator $(L_{\mathrm{int}})_{ij} = 2\delta_{ij} - \delta_{|i-j|, 1}$, the exact rational inverse Green kernel has strictly positive interior entries ([`Face VI`](../axioms/sectioned_quotient_folds.md)):
   $$G_{ij} = \bigl(L_{\mathrm{int}}^{-1}\bigr)_{ij} = \frac{\min(i, j)\bigl(N - \max(i, j)\bigr)}{N} > 0 \qquad (1 \le i, j < N).$$
   Every non-negative boundary source drives strictly positive interior displacements, while zero interior forcing enforces the strict discrete maximum principle on $\{0, N\}$.

- **Reason:** Because $u - u_h$ is $K$-orthogonal to $u_h - w_h \in V_h$, Pythagoras in the $K$-norm gives $\|u - w_h\|_K^2 = \|u - u_h\|_K^2 + \|u_h - w_h\|_K^2 \ge \|u - u_h\|_K^2$; direct multiplication shows $(L_{\mathrm{int}} G)_{ij} = \delta_{ij}$ row-by-row on tent vectors.
- **Space Bridged:** Bridges continuum elliptic variational error bounds and finite rational Galerkin projections by tying $K$-orthogonality, Céa quasi-optimality, and the strictly positive path Green kernel directly to coercivity $K \succ 0$.
- **Failing Twin:** Replacing coercive stiffness $K \succ 0$ with an indefinite saddle matrix ($v^T K v < 0$ on some mode) invalidates Galerkin energy minimization ($u_h$ can lie farther in $2$-norm than competing subspace vectors), and injecting a negative interior point source breaks positivity of $L_{\mathrm{int}}^{-1} f$ at interior nodes.

---

## 3. Discrete Grönwall Bounds, Explicit Upwind CFL Stability & Nilpotent Resolvents

**Generating Core Faces**: [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`).

Time-discretization stability depends sharply on step-to-mesh proportionality and strictly causal upper/lower triangularity, rather than continuous PDE well-posedness alone.

1. **Exact Rational Discrete Grönwall Product Inequality:** Any non-negative rational sequence $(y_k)_{k \ge 0}$ obeying $y_{k+1} \le (1 + a \Delta t)\,y_k + b\,\Delta t$ ($1 + a\Delta t \ge 0$, $b \ge 0$, $\Delta t > 0 \in \mathbb{Q}$) satisfies the closed geometric rational bound
   $$y_n \le (1 + a \Delta t)^n y_0 + b \sum_{j=0}^{n-1} (1 + a \Delta t)^j \Delta t \qquad \forall\, n \ge 0.$$
2. **Explicit Upwind Courant–Friedrichs–Lewy (CFL) Wall ($\nu \le 1$ vs. $\nu > 1$):** For explicit forward-time upwind transport $u_i^{k+1} = (1 - \nu) u_i^k + \nu u_{i-1}^k$ on spatial mesh $\Delta x > 0$, time step $\Delta t > 0$, and wave speed $c > 0$ with Courant number $\nu = c \Delta t / \Delta x \in \mathbb{Q}_{>0}$:
   - When $0 \le \nu \le 1$, update weights $(1 - \nu, \nu) \ge 0$ form convex combinations summing to `1`, enforcing strict total-variation and $\ell_\infty$-norm contraction ($\|u^{k+1}\|_\infty \le \|u^k\|_\infty$, $\ell_1$-conserving on periodic grids);
   - When $\nu > 1$ (e.g., $\nu = 3/2$), $(1 - \nu) = -1/2 < 0$ inverts alternating Fourier high-frequency modes $(+1, -1)$ by multiplier $1 - 2\nu = -2$, triggering immediate exponential instability.
3. **Exact Finite Nilpotent Causal Resolvent vs. Non-Causal Singularity:** Any strictly lower-triangular $n \times n$ causal Volterra kernel $K$ satisfies $K^n = 0$ identically, yielding an exact finite rational series inverse for every step weight $\lambda \in \mathbb{Q}$ ([`Face VI`](../axioms/sectioned_quotient_folds.md)):
   $$(I - \lambda K)^{-1} = \sum_{k=0}^{n-1} \lambda^k K^k,$$
   in sharp contrast to the symmetric non-causal all-pairs average $I - \frac{1}{n} J_n$, whose constant kernel annihilates $\mathbf{1}$ ($\det = 0$).

- **Reason:** Non-negative weights $(1 - \nu, \nu) \ge 0$ make each step a stochastic convex average with spectral radius bounded by `1`; strictly lower-triangular operators shift index support strictly down each step so all $n$-step products vanish identically ($K^n = 0$).
- **Space Bridged:** Bridges continuous hyperbolic well-posedness and discrete time-stepping stability by isolating the sharp algebraic Courant wall $\nu \le 1$ and finite nilpotent causal Volterra inverses from non-causal singularities.
- **Failing Twin:** Stepping the explicit upwind transport scheme at Courant number $\nu = 3/2 > 1$ amplifies alternating chessboard waves by factor $-2$ every time step, while treating non-causal $I - \frac{1}{n} J_n$ as invertible fails at its zero eigenvalue on $\mathbf{1}$.

---

## 4. Formal Nonlinear ODE/PDE Series Transport & Discrete Harmonic Conjugates

**Generating Core Faces**: [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) (`Face XI`).

Discrete partial difference operators and nonlinear differential recurrences stay purely rational when evaluated on formal series jets or lattice stencils ([`Face VI`](../axioms/sectioned_quotient_folds.md)):

1. **Exact Nonlinear Third-Order ODE Recurrence & Inverse-Series Conservation PDE:** Expanding a solution $F(x) = \sum_{k \ge 0} a_k \frac{x^{3k+2}}{(3k+2)!}$ of the autonomous nonlinear differential equation $F''' = F F''$ gives exact positive integer coefficients
   $$a_k = \sum_{j=0}^{k-1} \binom{3k - 1}{3j + 2}\, a_j\, a_{k - 1 - j} \qquad (a_0 = 1 \implies 1, 1, 11, 375, 27\,897, 3\,817\,137, \dots).$$
   Concurrently, the compositional inverse series $G(t, y)$ solving $G - t G^r = y$ ($r \ge 2$) obeys the exact formal inviscid Burgers-type conservation PDE $\partial_t G = G^r \partial_y G$ coefficient-by-coefficient at every degree without numerical viscosity.
2. **Which lattice spacing follows from the Cauchy–Riemann equations?** Write $D_x u=u(x+1,y)-u(x-1,y)$ and define $D_y$ likewise. If $D_xu=D_yv$ and $D_yu=-D_xv$, commuting the two differences gives $(D_x^2+D_y^2)u=(D_x^2+D_y^2)v=0$. Each square reaches two lattice sites away. On a finite sample the conclusion holds at centers whose four unit-step neighbors satisfy the equations.

- **Reason:** Multiplying $x^{3j+2}/(3j+2)!$ by $x^{3(k-1-j)}/(3(k-1-j))!$ generates the binomial weight $\binom{3k-1}{3j+2}$ directly in $F F''$, differentiating $G - t G^r = y$ with respect to $t$ and $y$ yields $G_t(1 - r t G^{r-1}) = G^r$ and $G_y(1 - r t G^{r-1}) = 1$, and cross-differencing the discrete conjugate pair cancels $v$ and $u$ identically.
- **Space Bridged:** Bridges nonlinear differential recurrences, formal Burgers inverse-series transport, and discrete lattice Cauchy–Riemann pairs strictly in exact rational coefficients without numerical viscosity.
- **Failing Twin:** For $u=x^2+y^2$ the unscaled five-point difference is 4 at spacing one and 16 at spacing two. Dividing by the squared spacing gives 4 in either case. Its nonzero stride-two value excludes a conjugate satisfying both centered equations everywhere. In contrast, $u=(-1)^x$, $v=0$ satisfies both centered equations everywhere. Its unit-step difference is $-4u$ and its stride-two difference vanishes.
