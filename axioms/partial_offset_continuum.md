# Face III — Partial-Offset Continuum, Overlapping Placements & Exact Cascades

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V0, V3)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Working strictly in exact $\mathbb{Z}$ and $\mathbb{Q}$, this face recovers **rational laws in 3 trials**, transports **curved, multi-stage, and moving-clock measurements with zero linearization error**, isolates **single-link 3D rotation and multi-viewpoint faults with zero $L^2$ error diffusion**, separates **dispersive from non-dispersive delays**, and unblinds **symmetric-autocorrelation and even-mode dead zones** via asymmetric cross-offsets, decimation shifts, and reciprocal masks.
>
> **Misunderstanding Addressed**: Bridging relational equivalence (`V0`) to rational continuum transport (`V3`), this edge refutes local-to-global and single-clock illusions (`M03`, `M11`, `M12`, `M13`): that all-$+9/25$ pairwise Schur positivity guarantees joint consistency (`3`-way joint Schur equals `-7/25 < 0`), that one scalar clock tracks proper arc-length (`6 < 10`) and dispersive delays ($T_g \neq T_\phi$), and that flat coordinates can preserve curved angles and areas together.

---

## 1. Primitive Axioms

- **Axiom III.1 (Exact Integer/Rational Arithmetic & Shifted Thresholds):** Every scalar lives in exact $\mathbb{Z}$ or $\mathbb{Q}$. For integer modulus $m \ge 1$ and shift $h \in \{0, \dots, m - 1\}$, the shifted threshold operator is $\Phi_m(u)(h) = \lfloor (u + h)/m \rfloor$.
- **Axiom III.2 (Exact Finite Increments Without Linearization):** Changes across finite step $\delta$ track identically via $D_F(u; \delta) = F(u + \delta) - F(u)$, retaining every cross-product, drift, support-boundary, and quadratic bending term without truncation.
- **Axiom III.3 (Simultaneous Covariant Frame Transport):** Under invertible local matrix $J$, vectors, covectors, metrics, densities, fluxes, and orientations transform simultaneously:
  $$v' = Jv, \quad p' = J^{-T}p, \quad g' = J^{-T}gJ^{-1}, \quad \rho' = \frac{\rho}{|\det J|}, \quad \varphi' = \frac{J\varphi}{|\det J|}, \quad \alpha' = |\det J|\,J^{-T}\alpha, \quad h' = \frac{Jh}{\det J},$$
  conserving all four pairings identically while tracking orientation reversal via $\det J$ vs. $|\det J|$.
- **Axiom III.4 (Local Placement Cover & Overlap Handoff):** Curved or periodic wholes $K = \bigcup_\alpha U_\alpha$ cover via injective placements $\varphi_\alpha : U_\alpha \to \mathbb{Q}^d$ with pairwise overlap handoffs $\tau_{\beta\alpha} = \varphi_\beta \circ \varphi_\alpha^{-1}$.
- **Axiom III.5 (Reflection Parity & Nested-Horizon Interworking):** Reflection $R$ ($x \mapsto -x$) splits signed measures into $\nu_{\mathrm{even}} = (\nu + R_* \nu)/2$ and $\nu_{\mathrm{odd}} = (\nu - R_* \nu)/2$; nested boundaries $\Gamma \subset \Delta$ with harmonic extension $F = (E_\Gamma)|_\Delta$ split states via $v = F y + z$ ($z|_\Gamma = 0$).

---

## 2. Universal Laws (Derived With Reasons)

1. **Dividing-Polynomial Dimension Ratios & Universal Crossing-Defect Law ($D \ge 2$):**
   - With cyclotomic divisors $\Psi_1 = D - 1$, $\Psi_2 = D + 1$, $R = \Psi_3 = D^2 + D + 1$, $\Psi_4 = D^2 + 1$, $\Psi_6 = D^2 - D + 1$, and $r = D$, rational ratios $d_{\mathrm{obs}}(D) = (D^2 + 1)/(D + 1)$, $\Delta_d(D) = (D - 1)/(D + 1)$, $f_{\mathrm{void}}(D) = (D - 1)/(D(D + 1))$, and $\eta_{\mathrm{obs}}(D) = (2D - 1)/(2D^2)$ satisfy
     $$\eta_{\mathrm{obs}}(D)\cdot D^2 - d_{\mathrm{obs}}(D) = \frac{D - 3}{2(D + 1)},$$
     vanishing **uniquely at $D = 3$** (negative defect $-1/6$ at $D = 2$; strictly positive for $D \ge 4$), while $f_{\mathrm{void}}(D)$ peaks at $1/6$ across $\{2, 3\}$. *(Reason: $\frac{2D - 1}{2} - \frac{D^2 + 1}{D + 1} = \frac{D - 3}{2(D + 1)}$.)*

2. **Rational Circle, Bounded-Speed Group, Multi-Modulus Reciprocity & Three-Point Cross-Ratio Inversion:**
   - For all $t \in \mathbb{Q}$, $x(t) = \frac{1 - t^2}{1 + t^2}$ and $y(t) = \frac{2t}{1 + t^2}$ satisfy $x(t)^2 + y(t)^2 = 1$, while $\beta_\oplus(u, v) = \frac{u + v}{1 + uv}$ forms an associative group linearizing via $k^2(\beta) = \frac{1 + \beta}{1 - \beta}$.
   - For distinct positive moduli $(W, M)$ with $\mu = W - M$ and $C = W q_W + r_W = M q_M + r_M = |\mu| q_{|\mu|} + r_{|\mu|}$, exact reciprocity and carry coboundary satisfy:
     $$M r_W - W r_M + \mu C = W M (q_M - q_W), \qquad \frac{M\,\delta r_W - W\,\delta r_M}{W M} = \kappa_M - \kappa_W \in \{-1, 0, +1\}.$$
   - Every fractional-linear map $y = (ax + b)/(cx + d)$ inverts in one rational step from three distinct trials via cross-ratio invariance $[x, x_1; x_2, x_3] = [T, y_1; y_2, y_3]$ ([Complex Residues](../relations/complex_residues_and_harmonic_uncertainty.md) §2). *(Reason: Möbius denominator products cancel symmetrically across every four-point cross-ratio.)*

3. **Exact Finite-Increment Cascades, Support Partitions, Second-Order Frame Transport & 3D Loop Recovery:**
   - Finite increments preserve all coupled nonlinearities cleanly: $\Delta(RX) = R_0\Delta X + (\Delta R) X_0 + \Delta R\,\Delta X$, $D_{G \circ F}(u; \delta) = D_G(F(u); D_F(u; \delta))$, and three-support splits across earlier $A$ and later $B$ retain $A \cap B$, $A \setminus B$, and $B \setminus A$.
   - Along $y = F(x(t))$, $w = J v$, and $b = J a + K[v, v]$ reparametrized by $\sigma = s(t)$ ($\lambda = \dot\sigma$, $\mu = \ddot\sigma$):
     $$a = J^{-1}\bigl(b - K[J^{-1}w, J^{-1}w]\bigr), \qquad \frac{d^2 y}{d\sigma^2} = \frac{Ja + K[v, v] + 2F_{tx}v + F_{tt}}{\lambda^2} - \frac{(F_t + Jv)\mu}{\lambda^3}.$$
   - Planar compositions yield twist $A - A^T = b[U_2, U_1]$; rational $\mathrm{SO}(3, \mathbb{Q})$ loops carry $H \neq I_3$ and recover any deleted broken edge $R_{e^*} = g_v g_u^{-1}$ cleanly across a flat spanning forest; $K \ge 4$ spaced viewpoints isolate a single broken sensor via $s_{ijk} = (B_k - B_j)u_i - (B_k - B_i)u_j + (B_j - B_i)u_k = 0$; and bounded jitter $|e_k| \le J$ caps step differences and sums inside $[-2J, +2J]$ cleanly away from secular rate drift. *(Reason: quadratic curvature and affine drift transport without dropping second-order $K[\cdot, \cdot]$ couplings.)*

4. **Tiered Placement Agreement, Pullback Classification, Boundary Wrap & Weighted Reference:**
   - Consistent atlas gluing holds iff $\tau_{\gamma\beta} \circ \tau_{\beta\alpha} = \tau_{\gamma\alpha}$ on all triple overlaps while $\prod \operatorname{sgn}\det J_{\beta\alpha}$ separates orientable from twisted surfaces. Pullback $C = J^T J$, $M = g^{-1} C$ classifies extent-keeping ($\det M = 1$), angle-keeping ($M = \frac{\operatorname{tr} M}{d} I_d$), and isometric ($M = I_d$). Periodic step wrapping stays in $(-P/2, P/2]$, and time-varying weights $b = \sum w_i x_i$ ($\sum w_i = 1$) obey $\dot{b} = \sum w_i v_i + \sum \dot{w}_i(x_i - b)$ and $\ddot{b} = \sum w_i a_i + 2\sum \dot{w}_i v_i + \sum \ddot{w}_i x_i$. *(Reason: differentiating normalized sums moves $\dot{w}_i$ and $\ddot{w}_i$ linearly into reference drift even at $\dot{x}_i = 0$.)*

5. **Frequency-Degree Separation (`One Potential, Two Delays`) & Origin-Free Three-Input Cocycle / Coalescing Jets:**
   - Operator $\mathcal{H}_\omega = \partial_\omega - \omega^{-1}$ annihilates linear phase $p = 1$ and doubles inverse dispersive delay $p = -1$ ($T_0 = (T_g + T_\phi)/2, P = (T_g - T_\phi)/2$).
   - Three-input quotient cocycle $\Xi_m(u, v, w; h) = \Phi_m(u)(h) - \Phi_m(v)(h) + \Phi_m(w)(h) - \Phi_m(u - v + w)(h) \in \{-1, 0, +1\}$ recovers remainders from quotients alone, while complete homogeneous symmetric polynomials $D_r P(X_0 \dots X_r) = \sum_{n \ge r} c_n h_{n-r}(X_0 \dots X_r)$ evaluate coalescing divided differences and rational poles $R = P/Q$ over $\mathbb{Q}$ with zero division. *(Reason: homogeneous polynomial division cancels $(x_j - x_i)$ symbolically prior to coalescence.)*

6. **Shifted Thresholds, Cut-Word Balance, Decimation Interworking & Scope-Modulated Unblinding:**
   - $\sum_{h=0}^{m-1} \Phi_m(u)(h) = u$ and $\Phi_{mn}(u)(h + mk) = \Phi_n(\Phi_m(u)(h))(k)$; Sturmian cut words $a_r = \lfloor br/m\rfloor - \lfloor b(r-1)/m\rfloor$ characterize circularly balanced two-level sequences; decimation shift $x \cdot \nu$ swaps parity ($(x \cdot \nu)_{\mathrm{even}} = x \cdot \nu_{\mathrm{odd}}$, reading odd-atom invariants $h_0 h_2 - h_1^2$); nested boundary $v = F y + z$ ($z^T \Lambda_\Delta (F y) = 0$) obeys directed form $v^T \Lambda_\Delta v = y^T \Lambda_\Gamma y + y^T F^T \Lambda_\Delta z + z^T \Lambda_\Delta z$; odd prime $p$ annihilates nonzero even harmonics on quotient orbits ($f_{j + L/2} = b - 1 - f_j$) until nonlinear $(f - c)^2$ or pointwise reciprocal mask $f^{\mathrm{rec}} = \operatorname{lcm}(f)/f$ restores rank; and asymmetric cross-offset $\widehat{c_{A, D}}(k) = \overline{\hat{\mathbf{1}}_A(k)} \hat{\mathbf{1}}_D(k)$ unblinds homometric sets.
   - Across active scopes, varying distance or radix breaks divisor blindness without altering the underlying state: shifting radix $b = 2 \mid 6$ to $b' = 8$ unblinds the divisor kernel on $m = 6$ identically over $\mathbb{Q}$, while weighted character dithering $\frac{1}{|G|}\sum_{p \in G} \chi_p(d)\,D_p \Gamma D_p$ over $G = \mathbb{F}_2^3$ isolates all `8` off-diagonal XOR contact bands $\Gamma_{ab}$ (`a ^ b == d`) whereas raw unweighted dithering kills all `7` off-diagonal bands ([Universal Transition Connections](../relations/universal_transition_connections_and_relative_offsets.md) §10). *(Reason: half-turn odd-prime pairing cancels even modes pairwise, multiplication by $x$ reverses measure parity identically, and character orthogonality turns phase dithering into an exact band-selective contact filter.)*

7. **Alternating Division-Area Transport & Radix Shear Cocycle:**
   - Matrix $M_b = \bigl(\begin{smallmatrix} 1 & 0 \\ b & -p \end{smallmatrix}\bigr)$ ($\det M_b = -p$) transforms oriented remainder and quotient triangle areas via $\mathcal{A}_e = -p\,\mathcal{A}_q$, decomposing base change $b \to c$ into a determinant-1 shear plus radix shift cocycle $\mathcal{A}_{e_c} - \mathcal{A}_{e_b} = -p\,\mathcal{A}_{\delta q}$. *(Reason: $\det(M_b U) = (\det M_b)\det U = -p \det U$.)*

8. **Strictly Convex Ground Stratum, Root Lattice $A_{m-1}$, Mediant Tree & Rational Cubic Curves:**
   - Strictly discrete-convex separable costs minimize on fixed-sum $X_{m, u}$ uniquely at the $\binom{m}{r}$ balanced permutations $\Phi_m(u)$ (minimal-norm deep holes of dual root lattice $A_{m-1}^*/A_{m-1} \cong \mathbb{Z}/m\mathbb{Z}$), with quadratic excitation $k(f) = (\sum f_h^2 - E_0)/2 \in \mathbb{Z}_{\ge 0}$ and weighted power means satisfying $M_3 \le W_{\mathrm{tot}}^{1/12} M_4$.
   - Positives $p/q$ factor uniquely through unimodular steps $L_{\mathrm{med}} = \bigl(\begin{smallmatrix} 1 & 0 \\ 1 & 1 \end{smallmatrix}\bigr), R_{\mathrm{med}} = \bigl(\begin{smallmatrix} 1 & 1 \\ 0 & 1 \end{smallmatrix}\bigr)$, while nonsingular cubics $y^2 = x^3 + a x + b$ ($\Delta_{\mathrm{cub}} \neq 0$) over $\mathbb{Q}$ or $\mathbb{F}_p$ carry exact rational secant–tangent addition obeying Hasse bound $(p + 1 - N)^2 \le 4p$. *(Reason: moving $a \ge b + 2$ to $(a - 1, b + 1)$ reduces strictly convex cost identically, and three collinear curve intersections define rational group closure.)*

9. **Continuum Cascades: Power-Sum Recurrences, Spike Shrinkage, Pair-vs.-Rest Equipoise & Jacobi Cuts:**
   - *Power-sum recurrences & spike shrinkage:* Operator power traces $p_k^{\mathrm{pow}} = \operatorname{tr}(T^k)$ determine characteristic polynomials rationally via $k\, e_k^{\mathrm{sym}} = \sum_{j=1}^k (-1)^{j-1} e_{k-j}^{\mathrm{sym}} p_j^{\mathrm{pow}}$, while a supercritical rank-1 spike $y > \lambda_+$ shrinks over $\mathbb{Q}$ via $\eta_{\mathrm{opt}}(y)^2 = (y^2 - \lambda_+^2)(y^2 - \lambda_-^2)/y^2$ ([Spectral Boundary](../relations/spectral_boundary_and_physical_responses.md) §6).
   - *Censored windows, homodyne combiners & Vandermonde moment factorization:* On censored windows $[u_k, v_k]$, retained endpoint jumps $\Delta_k$ invert shape parameters; balanced homodyne combiners recover exact signal $D_\theta = (D_{\mathrm{meas}} - \varepsilon S_{\mathrm{meas}})/(1 - \varepsilon^2)$; moment determinants factor cleanly into atom weights times squared Vandermonde separation ($\det H_n = \sum_{|S|=n}(\prod w_j)\prod_{i<j}(t_i - t_j)^2$); and 2D local kinematics satisfy $\operatorname{tr}(J)^2 + 4\det(W) = \operatorname{tr}(M) + 2\det(J)$.
   - *Heat-flow equipoise, conserved tower & Jacobi Schur cuts:* Under backward heat flow $\partial_\tau F = -\partial_{xx} F$, ordered triples $(a < b < c)$ cancel to $-3/4$ identically, pair gaps evolve via $dg/d\tau = 2 - 4 g R$ (one-way seam $\left.dg/d\tau\right|_{g=0} = 2 > 0$), centered power sums build the exact conserved tower $I_3 \dots I_6$ with cross-cluster coproduct $\Delta_{\mathrm{cross}}(p_k') = 2k\sum_{r=0}^{k-2} p_r(A)p_{k-2-r}(B)$ ([Heat Flow & Cavitation](../relations/heat_flow_equipoise_and_cavitation.md) §2), and two-site Jacobi Schur complements $\mathcal{D}_{m, n}(z)$ connect directly without square roots to monic bond fluxes $f_n(a)$ ([Universal Transition Connections](../relations/universal_transition_connections_and_relative_offsets.md) §§5–6). *(Reason: exact Casorati, Newton power-sum, and Schur complement identities eliminate transcendentals and square roots throughout rational continua.)*

---

## 3. Structural Obstructions & Impossibility Laws

1. **Angle-vs.-Extent Impossibility Under Curvature:** Angle-keeping ($M = \lambda I_d$) plus extent-keeping ($\det M = 1, \lambda > 0$) forces $\lambda = 1 \implies M = I_d$: no curved surface admits a simultaneous isometric flat chart.
2. **Integer-Turn Endpoint Alias:** Adding $k P H(u)$ ($H(u) = 6u^5 - 15u^4 + 10u^3$) inserts $k \in \mathbb{Z}$ full rotations invisibly to endpoint positions, rates, and accelerations at both endpoints.
3. **Concyclic Tie Locus & Collinear Ray Blindness:** Two directions fail iff $\det[d_0, d_1] = 0$; three landmarks fail on the concyclic circle $\det[x_i^2 + y_i^2, x_i, y_i, 1] = 0$.
4. **Hidden Weight-History Kernel:** Observing $(b, \dot{b})$ in $d$ dimensions imposes $2d + 2$ constraints on $2N$ weights $(w_i, \dot{w}_i)$, leaving a $(2N - 2 - 2d)$-dimensional alias kernel.
5. **Same-Degree Frequency-Blind Kernel & Directed Monotonicity Failure:** Fixed-degree layers share alias kernel $\{(N_1 + h, N_2 - h)\}$, and nonsymmetric $\Lambda_\Delta$ can pull nested energy $v^T \Lambda_\Delta v < y^T \Lambda_\Gamma y$ via $y^T F^T \Lambda_\Delta z$.
6. **Pairwise Positivity Does Not Imply Joint Positivity:** Positive $2 \times 2$ minors ($+9/25 > 0$) can coexist with negative 3-way Schur complement ($-7/25 < 0$).

---

## 4. Canonical Minimal Realizations & Exact Witnesses

1. **$D = 3$ Unique Crossing-Lock Coincidence:** $\Psi_1 = 2, \Psi_2 = 4, R = 13, \Psi_4 = 10, \Psi_6 = 7, r = 3$; $\eta_{\mathrm{obs}} \cdot 9 - d_{\mathrm{obs}} = 0$ ($\eta_{\mathrm{obs}} = 5/18, d_{\mathrm{obs}} = 5/2$); $f_{\mathrm{void}}(3) = 1/6$; $L^2 + (3/13)^2 = 1$; $39$-sector loop closure.
2. **Rational Circle & Bounded-Speed Witnesses:** $t = 1/7 \to (24/25, 7/25)$; $t = 2/3 \to (5/13, 12/13)$; $\beta_\oplus(1/7, 2/3) = 17/23$, $\beta_\ominus(1/7, 2/3) = -11/19$; moduli $(7, 3)$ satisfy $3 r_7 - 7 r_3 + 4n = 21(q_3 - q_7)$.
3. **Complementary Placements on $S^2(\mathbb{Q})$:** Opposite-pole angle-keeping stereographic charts (with scale $\lambda^2 = 4/(1 + r^2)^2$), 6-face gnomonic great-circle lines ($z > 0$, tearing at $z = 0$), and cylindrical extent-keeping zones ($\det M = 1$).
4. **3-Way Joint Failure Witness:** $C_F = (1 - \rho)I_3 + \rho J_3$ ($\rho = -1/5, v_0^2 = 32/125$) has all $2 \times 2$ residuals $+9/25 > 0$ yet 3-way Schur residual $-7/25 < 0$.
5. **Directed Horizon, Homometric & Reciprocal Witnesses:** Asymmetric $L = [[3,-1,-2],[-1,4,-3],[-1,-4,5]]$ dips to $31/20 < 8/5$ at $t = -1/10$; homometric sets $A = \{0,1,4,6\}, B = \{0,1,3,7\} \subset \mathbb{Z}/12\mathbb{Z}$ separate strictly under cross-correlation; $(p, b) = (7, 10)$ orbit `(1, 4, 2, 8, 5, 7)` annihilates nonzero even modes (`rank 4`), restored to `rank 6` via reciprocal mask `(280, 70, 140, 35, 56, 40)`.

---

## 5. Applied Operational Procedures (How to Use Face III)

1. **Exact 3-Trial Parameter Inversion:** Evaluate $[x, x_1; x_2, x_3] = [T, y_1; y_2, y_3]$ over $\mathbb{Q}$ to recover $x(T)$, pole $-d/c$, and far-limit $a/c$ in one step.
2. **Exact Single-Fault Recovery:** Delete a single failed link $e^*$ from an $\mathrm{SO}(3, \mathbb{Q})$ cycle network and integrate along the surviving spanning forest ($R_{e^*} = g_v g_u^{-1}$); on $K \ge 4$ viewpoints, intersect nonzero $s_{ijk}$ triples to isolate the faulty sensor.
3. **Separate Dispersive Delays & Clock Jitter vs. Rate Drift:** Apply $\mathcal{H}_\omega = \partial_\omega - \omega^{-1}$ to isolate $T_0, P$; compare step differences $d_k$ and cumulative sum $e_N - e_0$ against $[-2J, +2J]$ to certify bounded jitter vs. secular drift.
4. **Unblind Symmetric Dead Zones:** Replace self-correlation $c_A$ with cross-offset against asymmetric $D$, shift moments once by $x \cdot \nu$ ($m_{2k}(x \cdot \nu) = h_k(\nu)$), or invert vanishing modes via $f^{\mathrm{rec}} = \operatorname{lcm}(f)/f$.
5. **Invert Hidden Poles, Censored Exponents & Port Drift:** Evaluate divided differences via $h_{n-r}(X_0\dots X_r)$ over $\mathbb{Q}$; include boundary jump fluxes $\Delta_k$ in $Z_0^{[k]} a - Z_1^{[k]}(a + b) = \Delta_k$; keep port sum $S_{\mathrm{meas}}$ to remove $\varepsilon$ from $D_\theta$.
6. **Extract Exact Traces, Spike Shrinkage & Rational Cubic Addition:** Iterate Newton identities for characteristic invariants; apply $\eta_{\mathrm{opt}}(y)^2 = (y^2 - \lambda_+^2)(y^2 - \lambda_-^2)/y^2$ above edge $\lambda_+$; verify $\Delta_{\mathrm{cub}} \neq 0$ before chord–tangent point addition.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V0, V3)` — 4 Triangles, 8 Links)

Continuous cascades sit directly across the seam from discrete equivalence and finite-stage limits: dropping the transition terms here turns exact rational transport into linearization drift, flat-chart tearing, or hidden Schur memory:

- **$\to$ Multi-View Core ([Face I](relational_whole.md)):** Reading $\Phi_m(u)$, $C_q(d)$, and $(T_g, T_\phi)$ as views on carriers reproduces `Whole`, sectioned quotient carries, and alternating cube increments $\Delta(AYF)$ — showing that continuum increments are exact relational differences before any derivative limit is taken.
- **$\to$ Discrete Packing ([Face II](discrete_incidence.md)):** Specializing $D = 3$ and $X^q - X$ recovers 7-point and 15-point projective spaces, horizon modes, and interlocking rings, linking discrete finite-field incidence directly to the unique $D = 3$ crossing-defect lock.
- **$\to$ Residual Closure & Obstructions ([Face IV](residual_closure.md)):** Casting finite-increment defects and pullback tears as $E_j = I - L Q_j$ generates sequential closure and all eighteen safeguards, explaining why eliminating interior sites creates retarded memory kernels rather than memoryless static equilibria.
- **$\to$ Transcendental & Rational Specialization Separation ([Face XIII](certified_archimedean_completion.md)):** Transcendentals and continuous strip bounds route explicitly to [Face XIII](certified_archimedean_completion.md), keeping exact $\mathbb{Q}$ mechanics (`ConstructiveLoewnerAndJacobiEngine`, `CollatzCarryMatrixEngine`, `PositionalFoldingAndOpticsEngine`) cleanly separated from open analytic conjectures.
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V0, V3)` of $K_6$, Face III closes four opposite triangles:
  - **`V1` triangle:** [Face I](relational_whole.md) `(V0, V1)` $\leftrightarrow$ [Face VI](sectioned_quotient_folds.md) `(V1, V3)` — sectioned quotient folds preserve carries and winding numbers across finite-increment steps;
  - **`V2` triangle:** [Face II](discrete_incidence.md) `(V0, V2)` $\leftrightarrow$ [Face VII](toric_phase_interworking.md) `(V2, V3)` — coprime torus walks and sign-regular apertures bridge discrete packing into continuous spectral phases;
  - **`V4` triangle:** [Face IV](residual_closure.md) `(V0, V4)` $\leftrightarrow$ [Face X](terminal_return_and_continuation.md) `(V3, V4)` — symplectic stepping and terminal denominator retention guard the seam between finite increments and infinite horizons;
  - **`V5` triangle:** [Face XI](refinement_holonomy_and_torsion.md) `(V0, V5)` $\leftrightarrow$ [Face XIV](information_and_causal_intervention.md) `(V3, V5)` — circuit coercivity and causal `do`-interventions separate intrinsic transport curvature from observational confounding.
