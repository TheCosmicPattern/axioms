# Spectral, Boundary-Response & Physical-Invariance Laws

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) · [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) · [`Certified Completion`](../axioms/certified_archimedean_completion.md) · Terminology: [Operators & Spectra](../terminology/GLOSSARY.md) (`TR10`, `TR33`, `TR44`) · Companion Engine: `BoundarySpectralAndPhysicalResponseEngine`, `ConstructiveLoewnerAndJacobiEngine` (`--audit-loewner-jacobi`, `--audit-lumping-refine`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Spectral, boundary, and finite-moment observables frequently look positive or regular inside low-order truncations while concealing negative global minors, reflection-blind eigenmodes, or rank-1 noise bias. Retaining interior block self-energies, butterfly minor identities, square-root-free Jacobi bond fluxes, and rectangular Marchenko–Pastur bulk edges prevents truncated boundary tests from masquerading as global positivity.

## 1. Discrete-to-Continuous Operators, Cycle Pseudodeterminants & Boundary Triples

1. **Operator Commutation vs. Inversion Symmetry, Cycle Pseudodeterminant & Phase-Index Limit:**
   - On a directed $L$-cycle with shift $U$, coordinate reversal $I$ conjugates shift forward-to-backward ($I U I^{-1} = U^{-1}$), whereas complement parity $J$ commutes ($J U = U J$). The cycle second-difference operator $H_L = 2I - U - U^{-1}$ has nonzero-eigenvalue product (pseudodeterminant)
     $$\det\nolimits'(H_L) = \prod_{k=1}^{L-1} \left(2 - 2\cos\frac{2\pi k}{L}\right) = L^2,$$
     matching total rooted spanning trees $L \cdot L = L^2$ ($L$ root picks $\times$ $L$ edge deletions). Across rational harmonic partial sums, the renormalized phase-index gap $\Delta(n) = (3n + 2) / ((n + 1)(n + 2)) < 3/n$ approaches the continuum monotonically with zero floating-point rounding.
2. **Universal Cyclic Block Monodromy & Arborescence Equalizer:**
   - Placing any $d \times d$ transfer matrix $A_p$ on the closing edge of a length-$L$ directed cycle gives an $Ld \times Ld$ companion block operator $C_L(A_p)$ obeying $\det(I_{Ld} - t\, C_L(A_p)) = \det(I_d - t^L A_p)$, raised to power $c$ across $c$ disjoint copies. On a 4-module tetrad with 6-block monodromy, stacked-chord arborescences equalize boundary transfer while skew apertures fix cokernel dimension.
3. **Dithered Residual Decode Criterion & Local Positivity Wall:**
   - For linear map $L : V \to W$, baseline $F_0 \in V$, observation $b \in W$, and dither subspace $D \subseteq V$, a **unique** dither adjustment $r \in D$ solving $L(F_0 + r) = b$ exists iff $b - L(F_0) \in L(D)$ and $D \cap \ker(L) = \{0\}$ (explicitly $r = D(L D)^{-1}(b - L F_0)$). On the 3-cycle, virtual complement kernel $M_3 = J_3 - I_3$ carries negative eigenvalue $-1$ on $(1, -1, 0)^T$, barring naive complement averaging.
4. **Complete-Graph Pseudoinverse, Block Self-Energy & Rank-1 Determinant Shift:**
   - On $K_6$ with Laplacian $L_6 = 6 I_6 - J_6 = 6 P_\perp$ ($P_\perp = I_6 - \frac{1}{6} J_6$), exact pseudoinverse $G_{K_6} = \frac{1}{6} P_\perp$ obeys $L_6 G_{K_6} = P_\perp$. For block operator $B = \bigl(\begin{smallmatrix} B_{ii} & B_{iJ} \\ B_{Ji} & B_{JJ} \end{smallmatrix}\bigr)$ with invertible interior $B_{JJ}$, eliminating interior modes yields boundary self-energy $F_i = B_{ii} - B_{iJ} B_{JJ}^{-1} B_{Ji}$ and $\det(B) = \det(B_{JJ})\det(F_i)$; under rank-1 update $M + u v^T$, $\det(M + u v^T) = \det(M)(1 + v^T M^{-1} u)$.
5. **Hypocoercive Observability Rank & Boundary Quotient Torsion:**
   - With dissipation $S \ge 0$ and skew transport $K$, persistent nullspace $\bigcap_{j \ge 0} \ker(S K^j)$ vanishes iff stacked observability matrix $[S; S K; \dots; S K^{n-1}]$ has rank $n$ (at $S = \operatorname{diag}(1, 0)$, $K = \bigl(\begin{smallmatrix} 0 & -1 \\ 1 & 0 \end{smallmatrix}\bigr)$ gives rank $2$ vs. $K = 0$ rank $1$). On the 6-cycle $A_6$ with sensor $C = e_0^T$, reflection symmetry caps rank at $4 < 6$; adjoining chord $(1 \leftrightarrow 3)$ restores rank **$6$**. Modulo-$n$ multiplication by $m$ has kernel order $\gcd(m, n)$ (first torsion $\mathbb{Z}/\gcd(m, n)\mathbb{Z}$), and non-divisible remainder reductions fail commutativity (`(20 mod 12) mod 18 = 8 != 2 = (20 mod 18) mod 12`).

- **Reason:** Factoring $(z^L - 1)/(z - 1)$ at $z = 1$ yields $L$ and squares to $L^2$; block-row elimination along $(L - 1)$ identity edges collapses $C_L(A_p)$ to the closing edge; Schur factoring $B_{ii} - B_{iJ} B_{JJ}^{-1} B_{Ji}$ captures boundary–interior coupling; and chord $(1 \leftrightarrow 3)$ mixes reflection-antisymmetric modes orthogonal to $e_0^T$ ([`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md), [`Terminal Return`](../axioms/terminal_return_and_continuation.md), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md)).
- **Space Bridged:** Bridges discrete cycle pseudodeterminants, interior-eliminated Schur self-energies, and hypocoercive observability rank so reflection-blind modes and modulo-$n$ torsion fibers stay explicit across boundary reductions.
- **Failing Twin:** Cutting one cycle edge drops spanning-tree count from $L$ to $1$, allowing $D \cap \ker(L) \neq \{0\}$ makes $L D$ singular, dropping $-B_{iJ} B_{JJ}^{-1} B_{Ji}$ mispredicts $\det(B)$, and removing chord $(1 \leftrightarrow 3)$ drops observability rank on $A_6$ from $6$ to $4$.

---

## 2. Moment-Cone Positivity, Shifted Determinant Butterflies & Exact Countermodels

1. **Shifted Moment-Determinant Butterfly & Parallel-Sum Completion-of-Squares Energy:**
   - With shifted $n \times n$ Hankel determinant $\Delta_{n, s} = \det(\mu_{s + i + j})_{0 \le i, j < n}$ ($\Delta_{0, s} = 1$), every consecutive size/shift obeys the exact butterfly relation $\Delta_{n, s}\,\Delta_{n, s+2} - \Delta_{n, s+1}^2 = \Delta_{n+1, s}\,\Delta_{n-1, s+2}$. Across positive definite $A, A_1 > 0$,
     $$\bigl(y^T A^{-1} y + y_1^T A_1^{-1} y_1\bigr) - (y + y_1)^T (A + A_1)^{-1} (y + y_1) = (A^{-1} y - A_1^{-1} y_1)^T (A^{-1} + A_1^{-1})^{-1} (A^{-1} y - A_1^{-1} y_1) \ge 0.$$
2. **Four Exact Rational Positivity-Barrier Countermodels:**
   - *Off-line conjugate pair*: $\frac{2x + 4}{x^2 + 4x + 5}$ (poles $-2 \pm i$) has positive moments $(\mu_0, \mu_1, \mu_2) = (\frac{4}{5}, \frac{6}{25}, \frac{4}{125}) > 0$ yet violates $2 \times 2$ minor positivity: $\mu_0 \mu_2 - \mu_1^2 = -\frac{4}{125} < 0$.
   - *Positive series losing log-positivity*: $F(x) = \frac{10\cosh\sqrt{x} + \cosh(2\sqrt{x})}{11}$ has positive power-series terms yet $4 \times 4$ shifted minor $-23\,901\,841 / 38\,253\,067\,776\,000 < 0$, and log-derivative moments $(\mu_1, \mu_2, \mu_3) = (\frac{151}{726}, \frac{15\,607}{159\,720}, \frac{476\,953}{10\,541\,520})$ break $2 \times 2$ positivity: $\mu_1 \mu_3 - \mu_2^2 = -\frac{87\,077}{632\,491\,200} < 0$.
   - *Cubic shifted weight failing twin*: Given positive 4-tuple $g = (g_0, g_1, g_2, g_3) = (1, 1, \frac{3}{4}, \frac{9}{32})$, quadratics $T_1 = g_1^2 - g_0 g_2 = \frac{1}{4} > 0$, $T_2 = g_2^2 - g_1 g_3 = \frac{9}{32} > 0$, and cubic discriminant $4 T_1 T_2 - (g_1 g_2 - g_0 g_3)^2 = \frac{63}{1024} > 0$ all pass, yet shifted combination $g_2 T_1 - T_2 = -\frac{3}{32} < 0$.
   - *Entrywise reciprocal failure*: $3 \times 3$ matrix $Z_2$ with rows $(1, \frac{1}{2}, \frac{1}{3}; \frac{1}{2}, 1, \frac{1}{2}; \frac{1}{3}, \frac{1}{2}, 1)$ has positive leading minors $(1, \frac{3}{4}, \frac{5}{9})$, while its entrywise inverse $S_2$ has $2 \times 2$ minor $1 - 4 = -3 < 0$.

- **Reason:** Lewis Carroll / Dodgson condensation on corners $\{0, n\}$ yields the butterfly identity, $(A^{-1} + A_1^{-1})^{-1} = A(A + A_1)^{-1} A_1$ yields completion of squares, and nonlinear maps (logarithmic derivatives, entrywise reciprocals) exit the positive-semidefinite cone even when leading moments are positive ([`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md), [`Toric Interworking`](../axioms/toric_phase_interworking.md), [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md)).
- **Space Bridged:** Bridges positive low-order moment truncations and global positive-semidefinite cones through shifted Hankel butterfly determinants and parallel-sum energy gaps, separating genuine Stieltjes spectra from off-line or reciprocal countermodels.
- **Failing Twin:** Inferring cone membership from positive leading moments $\mu_0, \mu_1, \mu_2$ (or $T_1, T_2 > 0$) accepts all four countermodels falsely, and substituting $y - y_1$ for $A^{-1} y - A_1^{-1} y_1$ fails whenever $A \neq A_1$.

---

## 3. Helical Mode Cancellation, Emergent Equipoise & Truncation Obstructions

1. **Truncation Null-Interaction Countermodel on the 3-Torus $\mathbb{T}^3$:**
   - Below cutoff $N \ge 1$, divergence-free modes $k = (N, 0, 0), a = (0, 1, 1)$ ($k \cdot a = 0$) and $\ell = (0, N, 0), b = (1, 0, 0)$ ($\ell \cdot b = 0$) sit inside the ball $|k|^2 = |\ell|^2 = N^2$, yet their advection interaction lands at wavevector $m = k + \ell = (N, N, 0)$ ($|m|^2 = 2 N^2 > N^2$) with solenoidal output
     $$P_m\bigl((a \cdot \ell)b + (b \cdot k)a\bigr) = P_m\bigl(N(1, 1, 1)\bigr) = (0, 0, N) \neq 0,$$
     nonvanishing in exact continuum dynamics yet zeroed out by radial cutoff $P_{\le N}$.
2. **Native $C_6 = \mathbb{Z}/3\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ Helical Split & Emergent Equipoise:**
   - Restricting 3-cycle shift $U_3$ to the zero-sum plane $\mathbf{1}^\perp = \{x + y + z = 0\}$ and setting $D_3 = U_3 - U_3^{-1}$ produces $D_3^2 v = -3 v$ for all $v \in \mathbf{1}^\perp$ and exact isotropic frame equipoise between cosine and sine channels for every $\kappa, F \in \mathbf{1}^\perp$:
     $$\sum_{r=0}^2 \langle U_3^r \kappa, F \rangle^2 = \frac{1}{3}\sum_{r=0}^2 \langle U_3^r \kappa, D_3 F \rangle^2 = \frac{3}{2} \|\kappa\|^2 \|F\|^2.$$

- **Reason:** The sphere $|k| \le N$ is not closed under mode addition ($N \sqrt{2} > N$), while $U_3$ acts as an exact $120^\circ$ rotation on the 2-plane $\mathbf{1}^\perp$ ([`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md), [`Toric Interworking`](../axioms/toric_phase_interworking.md), [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md)).
- **Space Bridged:** Bridges radially truncated spectral Galerkin balls $|k| \le N$ and exact continuum triad advection on $\mathbb{T}^3$ alongside native $C_6$ helical frame equipoise on $\mathbf{1}^\perp$.
- **Failing Twin:** Truncating bilinear forms strictly inside $|k| \le N$ reports zero interaction on orthogonal sphere-boundary modes $(a, b)$, and taking $\kappa, F$ off $\mathbf{1}^\perp$ adds an invariant $\mathbf{1}$-component breaking $D_3^2 = -3I$ and the $\frac{3}{2}$ balance.

---

## 4. Susceptibility Separation, Chain Lumping Refinement & Physical Chart Jets

1. **Symmetric–Antisymmetric $H$-Sector Equality, Susceptibility Matrix & Variance Ceiling:**
   - On check-parity sector $H$, symmetric and antisymmetric marginal occupation densities match across truncated windows; weights `(1, 2, 3, 4)` on `(0, 0), (0, 1), (1, 0), (1, 1)` ($Z = 10$) yield exact integer-scaled covariance $Z^2 \operatorname{Cov} = \bigl(\begin{smallmatrix} 21 & -2 \\ -2 & 24 \end{smallmatrix}\bigr)$ ($\det = 500 > 0$), while single-occupancy thermal variance obeys $4 q(1 - q) = 1 - (2q - 1)^2 \le 1$ ($q \in [0, 1]$).
2. **Second-Order Susceptibility Separation, Ring-Cavity Jitter & Probe Degeneracy:**
   - Rational susceptibilities $\chi_2(s) = (s + 2)/(s^2 + 5s + 5)$ and $\chi_8(s) = (s + 8)/(s^2 + \frac{25}{2} s + 20)$ match at steady state $\chi(0) = \frac{2}{5}$ yet split at $s = 1$ by $\frac{3}{11} - \frac{18}{67} = \frac{3}{737}$. In a ring cavity of reflectivity $r = \frac{1}{2}$ with $\pm \frac{\pi}{2}$ phase jitter, correlated round-trip phase gives $\sum (-r^2)^k = \frac{1}{1 + r^2} = \frac{4}{5}$, whereas independent per-round-trip phase jitter averages to `1`. Multi-species probe trace $I(U) = -(J_{\mathrm{tot}} + S_e) + (\sum J_i / W_i)U$ cannot distinguish `{(10, 10); S_e = 2}`, `{(8, 8); S_e = 4}`, and `{(2, 4), (3, 10), (5, 25); S_e = 2}` (all yield intercept `-12` and slope `1`).
3. **Transition-Chain Lumping Shattering Under a Single Broken Arc:**
   - On the 128-state 7-cube $\mathbb{F}_2^7$, the `8` syndrome cosets of `[7, 4, 3]_2` form an exact lumpable quotient for uniform 7-neighbor walks; removing one directed arc `(0 -> 1)` propagates exact row-sum distinguishability through all distance shells via `8 -> 9 -> 16 -> 37 -> 72 -> 107 -> 128`, collapsing lumping down to individual states.
4. **Second-Order Jet Composition, Barycenter Scale & Character-Dithered Bands:**
   - Nonlinear coordinate jet $w = J v$, $b = J a + K[v, v]$ composes via $(L, M) \circ (J, K) = (L J,\; L K[\cdot, \cdot] + M[J\cdot, J\cdot])$ and requires parallelogram curvature check $d(v_A + v_B) + d(v_A - v_B) = 2 d(v_A) + 2 d(v_B)$ ($d(v) = K[v, v]$). Post-classical barycenter weights $E_i = \mu_i(1 + (v_i^2 - \mu_j / r_{ij})/(2 c^2))$ break homogeneous mass scaling $(\mu_1, \mu_2) \mapsto (2\mu_1, 2\mu_2)$ via quadratic $- \mu_i \mu_j / (2 c^2 r_{ij})$. Over $\mathbb{F}_2^3$ with signed character diagonals $D_p = \operatorname{diag}(\chi_p(a))$, exact character dither isolates off-diagonal XOR band $d$: $\frac{1}{8}\sum_{p \in \mathbb{F}_2^3} \chi_p(d)\, D_p \Gamma D_p = ([a \oplus b = d]\,\Gamma_{a,b})$.

- **Reason:** Steady state $s = 0$ and single-slope intercepts compress multi-pole dynamics into lossy quotients; breaking one arc in the symmetric 7-cube distinguishes every vertex by walk shell; and exact second-order jet composition, parallelogram closure, and Walsh character orthogonality retain nonlinear and off-diagonal fibers ([`Relational Whole`](../axioms/relational_whole.md), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md), [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md)).
- **Space Bridged:** Bridges steady-state susceptibility quotients and full dynamical/nonlinear charts by showing how finite-frequency poles, a single broken 7-cube arc, second-order jets, and Walsh character bands reopen degenerate fibers.
- **Failing Twin:** Confusing independent with correlated cavity jitter mispredicts transmission by `1/5` (`1` vs. `4/5`), leaving all 7-cube edges intact freezes quotient size at `8`, and perturbing $d(v_A - v_B)$ by `+1` breaks parallelogram curvature immediately.

---

## 5. Constructive Jacobi Bond-Flux, Two-Site Schur Cuts & Rational Loewner–Pick Positivity

1. **Square-Root-Free Monic Jacobi Bond-Flux Chain, Stieltjes Sum & Sturm Timing (`K = z_n + g_n + t_n`):**
   - For symmetric discrete measure $\mu = \sum_{j=1}^M \frac{w_j}{2}(\delta_{+x_j} + \delta_{-x_j})$ ($x_1 > \dots > x_M > 0, w_j > 0, \sum w_j = 1$), monic polynomials $p_{n+1}(t) = t p_n(t) - b_n p_{n-1}(t)$ ($h_n = \sum w_j p_n(x_j)^2, b_n = h_n / h_{n-1}$) terminate at $p_{2M}(t) = \prod_{j=1}^M (t^2 - x_j^2)$ ($h_{2M} = 0$). With flux $f_k(a) = a p_k(a) p_{k-1}(a) / h_{k-1}$ and second-kind polynomials $q_k^{(2)}(t)$ ($q_0^{(2)} = 0, q_1^{(2)} = h_0$), the chain satisfies exact conservation without square roots:
     $$f_k(a) + f_{k+1}(a) = \frac{a^2 p_k(a)^2}{h_k}, \qquad \sum_{k=1}^n \frac{1}{f_k(a)} = \frac{q_n^{(2)}(a)}{a p_n(a)}, \qquad K(a) = z_n(a) + g_n(a) + t_n(a) = 2M,$$
     where remaining tail capacity $t_n = 2M - n$ prevents premature truncation loss.
2. **Exact Rational Loewner–Pick Sylvester Positivity & Finite-Sample Truncation Boundary:**
   - For distinct nodes $x_1, \dots, x_n$ and values $(f(x_i), f'(x_i))$, the divided-difference Loewner matrix $L_{ij} = \frac{f(x_i) - f(x_j)}{x_i - x_j}$ ($L_{ii} = f'(x_i)$) is positive semidefinite over $\mathbb{Q}$ for Pick/Herglotz functions ($f(x) = x - \frac{1}{x+1} - \frac{1}{x+2}$), whereas non-Pick functions fail immediately (`-1` leading minor on $f_{\mathrm{bad}}(x) = -x$). Yet finite-$N$ minor positivity on sampled nodes never certifies global off-sample strip positivity without explicit remainder certification ([`Certified Completion`](../axioms/certified_archimedean_completion.md)).
3. **Two-Site Jacobi Schur Cuts & Monic Bond-Flux Self-Energy Bridge:**
   - Excising sites $m < n$ decomposes a symmetric tridiagonal Jacobi chain into $(J_L, J_M, J_R)$ with exact $2 \times 2$ Schur matrix $\mathcal{D}_{m, n}(z)$ satisfying $\mathcal{D}_{m, n}(z)^{-1} = G_{\{m, n\}, \{m, n\}}(z)$ and coupled inertia $N_J(a) = N_L(a) + N_M(a) + N_R(a) + n_-(\mathcal{D}_{m, n}(a))$. With rational couplings $\beta_n^2 = b_n = h_n / h_{n-1} \in \mathbb{Q}$, left self-energies $g_L^{(n)}(a) = p_{n-1}(a)/p_n(a)$ satisfy $\frac{a p_n(a)^2}{h_n}\beta_n^2 g_L^{(n)}(a) = f_n(a)$ and $1/D_n(a) = \sum_j \frac{w_j}{2}\frac{p_n(x_j)^2}{h_n}(\frac{1}{a - x_j} + \frac{1}{a + x_j})$ identically ([`Universal Transition Connections`](universal_transition_connections_and_relative_offsets.md) §5).

- **Reason:** Casorati identity $q_k^{(2)} p_{k-1} - q_{k-1}^{(2)} p_k = h_{k-1}$ telescopes $\sum 1/f_k$ over $\mathbb{Q}$, block Gaussian elimination transports exact resolvents and inertias through $\mathcal{D}_{m, n}$ without square roots, and dividing Pick quotients by $z - w$ turns Cauchy poles into positive semidefinite outer products ([`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md), [`Certified Completion`](../axioms/certified_archimedean_completion.md)).
- **Space Bridged:** Bridges finite monic Jacobi recurrences, two-site Schur inertia cuts, and rational Loewner–Pick matrices over $\mathbb{Q}$ while keeping tail capacity $t_n = 2M - n$ explicit between sampled nodes and global strip positivity.
- **Failing Twin:** Truncating $n < 2M$ without $t_n$ undercounts modes ($z_n + g_n < 2M$), dropping off-diagonal transmission $T_{mn} = -\beta_{m+1}\beta_n g_{M, LR}$ corrupts both $G_{mn}$ and inertia $N_J(a)$, and evaluating Loewner differences on $f_{\mathrm{bad}}(x) = -x$ produces leading minor `-1 < 0`.

---

## 6. Rectangular Singular-Value Spike Shrinkage & Three-Port Homodyne Coherence

1. **Rectangular Singular-Value Spike Inversion & Square-Aspect Bias:**
   - Given a noisy $M \times N$ rank-1 signal matrix with true spike power $\theta^2 > \sigma^2 \sqrt{M N}$ above noise variance $\sigma^2$, the Marchenko–Pastur bulk spectral edges stand at $\lambda_\pm^2 = \sigma^2(\sqrt{N} \pm \sqrt{M})^2$ and observed squared singular value at $y^2 = (\theta^2 + \sigma^2 M)(\theta^2 + \sigma^2 N)/\theta^2$. Over exact $\mathbb{Q}$, polynomial discriminant $D(y) = (y^2 - \lambda_+^2)(y^2 - \lambda_-^2) = (\theta^2 - \frac{\sigma^4 M N}{\theta^2})^2$ determines optimal rank-1 shrinkage weight $\eta^2 = D(y) / y^2$ with zero square roots.
2. **Balanced Homodyne Port-Sum Gain Self-Calibration & Three-Port Coherence Loop:**
   - When balanced optical homodyne arms carry mismatched detector gains $(1 + \varepsilon, 1 - \varepsilon)$, difference and sum outputs mix linearly as $D_{\mathrm{meas}} = D + \varepsilon S$ and $S_{\mathrm{meas}} = S + \varepsilon D$. Two known calibration states `(0, 1)` recover exact gain imbalance $\varepsilon = (S_{\mathrm{meas}}(0) - S_{\mathrm{meas}}(1)) / (D_{\mathrm{meas}}(0) - D_{\mathrm{meas}}(1))$ and true unmixed signal $D = (D_{\mathrm{meas}} - \varepsilon S_{\mathrm{meas}}) / (1 - \varepsilon^2)$. Across three optical ports $(i, j, k)$, loop closure $\Gamma_{ij}\Gamma_{jk} - \Gamma_{jj}\Gamma_{ik} = 0$ exposes rank-2 thermal mixtures passing every pairwise 2-port positivity bound $|\Gamma_{ij}|^2 \le \Gamma_{ii}\Gamma_{jj}$.

- **Reason:** Factoring $D(y) = (y^2 - \lambda_+^2)(y^2 - \lambda_-^2)$ uses both upper and lower bulk edges to isolate true signal-to-noise deflation purely rationally; port sum retention turns arm gain mismatch into an exact linear $2 \times 2$ inversion; and 3-port loop products detect rank $> 1$ coherence hidden from 2-port minors ([`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md), [`Paired Evidence`](../axioms/paired_evidence_and_exclusion.md)).
- **Space Bridged:** Bridges rectangular random-matrix spike deflation and balanced optical homodyne ports by keeping lower bulk edge $\lambda_-^2$, sum channel $S_{\mathrm{meas}}$, and 3-port loop closure $\Gamma_{ij}\Gamma_{jk} - \Gamma_{jj}\Gamma_{ik}$ uncollapsed.
- **Failing Twin:** Applying the square-aspect formula ($\lambda_-^2 = 0$) to rectangular $M \neq N$ data injects positive singular-value bias $\lambda_-^2(y^2 - \lambda_+^2)/y^2 > 0$, and testing only 2-port bounds $|\Gamma_{ij}|^2 \le \Gamma_{ii}\Gamma_{jj}$ admits rank-2 incoherent mixtures invisibly.
