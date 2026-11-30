# Face XI — Refinement-Compatible Global Holonomy, Circuit-Cone Coercivity & Exact Integral Torsion

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V0, V5)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Occupying edge `(V0, V5)` of the symmetric $K_6$ 15-face axiom geometry, this face bridges relational equivalence to global refinement without vanishing-denominator division: replacing bare ratios with **denominator-free scale-transported cocycles**, solving the overlapping 3-term circuit sign-mixing barrier via **biorthogonal cumulative-moment ramp duality and convex circuit-cone coercivity**, preserving integral torsion across unbounded projective limits through **unimodular integral diagonalization and kernel stabilization**, and certifying coercivity and loop holonomy via **exact rational pivot factorization and discrete three-way flow decomposition**.
>
> **Misunderstanding Addressed**: Connecting relational equivalence (`V0`) to global refinement and exact completion (`V5`), this edge refutes rational-equality and uniform-scale illusions (`M03`, `M04`, `M09`, `M15`): that rational Betti zero on $\mathbb{R}P^2$ or solvability of $E x = 2y$ over $\mathbb{Q}$ removes $\mathbb{Z}/2\mathbb{Z}$ torsion or parity obstruction ($\det E = 2$), and that asymptotic $p$-adic lower bounds suffice where exact height-$h$ Honda equality holds.

---

## 1. Primitive Axioms

- **Axiom XI.1 (Denominator-Free Scale-Transported Balance Cocycle):** Across any refinement tower of balance pairs $(N_m, J_m) \in \mathbb{Q}^2$ ($J_m \neq 0, m \ge 0$), retain consecutive scale ratio $\rho_m = J_{m+1} / J_m$, denominator-free defect $\delta_m = N_{m+1} - \rho_m N_m$, and inverse gauge $\Lambda_m = \prod_{k=0}^{m-1}\rho_k^{-1} = J_0 / J_m$ instead of collapsing to $T_m = N_m / J_m$.
- **Axiom XI.2 (Cumulative-Moment Ramp Duality for Two-Moment Circuits):** On strictly increasing rational scores $s_0 < s_1 < \dots < s_m$ ($m \ge 2$), pair primitive 3-term circuits $w^{(j)}$ ($w_j^{(j)} = s_{j+2} - s_{j+1}$, $w_{j+1}^{(j)} = -(s_{j+2} - s_j)$, $w_{j+2}^{(j)} = s_{j+1} - s_j$) with piecewise-linear ramps $R_k(s) = \max(0, s_k - s)$ ($k = 1, \dots, m - 1$).
- **Axiom XI.3 (Unimodular Integral Reduction & Projective-Tower Kernel Stabilization):** On integer matrix $A \in \mathbb{Z}^{r \times c}$, track unimodular $U \in \mathrm{GL}_r(\mathbb{Z}), V \in \mathrm{GL}_c(\mathbb{Z})$ reducing $U A V = \operatorname{diag}(d_1, \dots, d_k, 0, \dots, 0)$ ($d_1 \mid d_2 \mid \dots \mid d_k$). Across inverse towers $0 \to K_n \to E_n \xrightarrow{q_n} I_n \to 0$, track stabilization of nested kernel images $\operatorname{im}(K_m \to K_n)$.
- **Axiom XI.4 (Exact Rational Pivot Coercivity & Discrete Three-Way Flow Decomposition):** For symmetric $A \in \mathbb{Q}^{n \times n}$, verify $x^T A x \ge c \|x\|^2$ directly via exact rational factorization $P(A - cI)P^T = L D L^T$ ($D \ge 0$) without square roots. On simplicial complex $C^0 \xrightarrow{d_0} C^1 \xrightarrow{d_1} C^2$ ($d_1 d_0 = 0$), decompose every 1-cochain $f \in \mathbb{Q}^{|E|}$ orthogonally across $\operatorname{im}(d_0)$, $\operatorname{im}(d_1^T)$, and $\ker(d_0^T) \cap \ker(d_1)$.

---

## 2. Universal Laws (Derived With Reasons)

1. **Denominator-Free Scale-Transported Telescope & Scale-Escape vs. Persistence Dichotomy:**
   - For all $M \ge 0$ and $(N_m, J_m)$ with $J_m \neq 0$, exact telescoping yields
     $$N_M = \Bigl(\prod_{k=0}^{M-1} \rho_k\Bigr) N_0 + \sum_{m=0}^{M-1} \Bigl(\prod_{k=m+1}^{M-1} \rho_k\Bigr) \delta_m, \qquad \Lambda_M N_M = N_0 + \sum_{m=0}^{M-1} \Lambda_{m+1}\delta_m.$$
     When $\delta_m = 0$ and $\prod \rho_k \to 0$ (e.g. $\rho_k = 1/2$), amplitude collapses ($N_M \to 0$) even while $T_M = 1$, leaving invariant gauge $\widetilde{N}_M = N_0$; conversely, if $\rho_k \ge 1 - \alpha_k$ ($\alpha_k \in [0, 1)$, $\sum \alpha_k \le \alpha < 1$), then $\prod \rho_k \ge 1 - \alpha > 0$ holds bound-free. *(Reason: $\Lambda_{m+1} N_{m+1} - \Lambda_m N_m = \Lambda_{m+1}\delta_m$ telescopes from $0$ to $M$, and $(1 - a)(1 - b) \ge 1 - (a + b)$ bounds products.)*

2. **Exact Biorthogonal Circuit-Cone Inversion, Refinement Stability & Sign-Mixing Escape:**
   - Every two-moment-zero vector $c = \sum_{j=0}^{m-2} \lambda_j w^{(j)}$ paired with cell values $f$ at $s_0 < \dots < s_m$ obeys
     $$\lambda_{k-1} = \frac{\sum_{i=0}^{k-1} (s_k - s_i)\, c_i}{(s_k - s_{k-1})(s_{k+1} - s_k)} \quad (1 \le k \le m - 1), \qquad \langle f, c \rangle = \sum_{j=0}^{m-2} \lambda_j\,\Delta_j\, f[s_j, s_{j+1}, s_{j+2}],$$
     where $\Delta_j = (s_{j+2} - s_{j+1})(s_{j+2} - s_j)(s_{j+1} - s_j) > 0$. Pure cone coercivity ($\lambda_j \ge 0$ everywhere) stabilizes cleanly under node refinement $s_* \in (s_k, s_{k+1})$; when $\lambda$ changes sign $r$ times across $t_1 < \dots < t_r$, choosing $P''(t) = \prod_{\ell=1}^r (t - t_\ell)$ guarantees at least one monomial moment $s^d$ ($2 \le d \le r + 2$) detects $c \neq 0$. *(Reason: $\langle R_k, w^{(j)}\rangle = \delta_{j, k-1}(s_k - s_{k-1})(s_{k+1} - s_k) > 0$, while $P'' M$ holds uniform sign on $(s_0, s_m)$.)*

3. **Unimodular Integral Diagonalization, Exact Torsion Recovery & Integer Obstruction Certificates:**
   - Over $\mathbb{Z}$, $U A V = \operatorname{diag}(d_1, \dots, d_k, 0, \dots, 0)$ yields $\mathbb{Z}^r / A\mathbb{Z}^c \cong \bigoplus_{i=1}^k \mathbb{Z}/d_i\mathbb{Z} \oplus \mathbb{Z}^{r-k}$. Linear system $Ax = b$ solves in $\mathbb{Z}^c$ iff $d_i \mid (Ub)_i$ ($i \le k$) and $(Ub)_i = 0$ ($i > k$); failure emits either rational impossibility or pure torsion $u^T A \equiv 0 \pmod{d_i}, u^T b \not\equiv 0$. On chain complexes ($\mathbb{R}P^2$ triangulation), unimodular Smith reduction recovers $H_1(\mathbb{R}P^2; \mathbb{Z}) \cong \mathbb{Z}/2\mathbb{Z}$ erased by rational homology `(1, 0, 0)`. *(Reason: unimodular bases preserve integer congruence classes without inverting primes.)*

4. **Projective-Tower Surjectivity Stabilization & Quadratic Prime-Power Lifting:**
   - Passing exact sequences $0 \to K_n \to E_n \xrightarrow{q_n} I_n \to 0$ to $\varprojlim$ produces obstruction ${\varprojlim}^1 K_n$ ($= 0$ whenever kernel images $\operatorname{im}(K_m \to K_n)$ stabilize, vs. ${\varprojlim}^1 K_n \cong \mathbb{Z}_p / \mathbb{Z} \neq 0$ along $\cdot p^n$). Conjointly, simple roots $f(x_0) \equiv 0 \pmod p$ with $p \nmid f'(x_0)$ lift quadratically via $x_{k+1} \equiv x_k - f(x_k) f'(x_k)^{-1} \pmod{p^{2^{k+1}}}$. *(Reason: Newton step $f(x_k + t p^m) \equiv f(x_k) + t p^m f'(x_k) \pmod{p^{2m}}$ solves uniquely iff $p \nmid f'(x_k)$.)*

5. **Three-Way Orthogonal Flow Decomposition, Loop Circulation, Variational Momentum & Cellular Morse Inequalities:**
   - Every rational 1-cochain $f$ splits orthogonally via $f = f_{\mathrm{grad}} + f_{\mathrm{curl}} + f_{\mathrm{harm}}$ conserving $\|f\|^2 = \|f_{\mathrm{grad}}\|^2 + \|f_{\mathrm{curl}}\|^2 + \|f_{\mathrm{harm}}\|^2$ ($d_1 d_0 = 0 \implies \operatorname{im} d_0 \perp \operatorname{im} d_1^T$).
   - Across subdivision refinements ($s = 1, 2, 4, 8, \dots$) of $[0, 1]^2$, rotational form $\omega = -y\,dx + x\,dy$ yields subdivision-invariant boundary circulation `2`; fixed-endpoint quadratic action $S(q) = \frac{1}{2}\sum (q_{k+1} - q_k)^2$ gives conserved momentum $p_k = (q_N - q_0)/N$ and strict second-variation positivity $S(q^* + \eta) - S(q^*) = S(\eta) > 0$; and finite gradient flows satisfy $c_k \ge \beta_k$, alternating partial Morse bounds, and $\sum (-1)^j c_j = \sum (-1)^j \beta_j$ ([Topology & Discrete Curvature](../relations/topology_cup_products_and_discrete_curvature.md)). *(Reason: boundary edge sums measure exact signed area, summation by parts cancels linear perturbation variations, and adjacent critical pairs cancel in Euler sum.)*

6. **Exact Rational Pivot Coercivity Certificate vs. Refutation Direction:**
   - Symmetric pivoted elimination on $M = A - c I$ terminates finitely in $\mathbb{Q}$ either with certificate $P(A - cI)P^T = L D L^T$ ($D \ge 0 \implies x^T A x \ge c \|x\|^2$) or with explicit witness $v \in \mathbb{Q}^n$ violating coercivity ($v^T A v < c \|v\|^2$). *(Reason: $x^T(A - cI)x = \sum D_i (L^T P x)_i^2 \ge 0$ when $D \ge 0$, whereas negative pivot or zero diagonal with off-diagonal entry back-substitutes cleanly to $v$.)*

---

## 3. Structural Obstructions & Impossibility Laws

1. **Dividing by $J_m \to 0$ Erases Scale Escape:** Claims relying solely on $T_m = 1$ without checking $\prod \rho_k$ conflate decaying extinction with invariant holonomy.
2. **Mixed-Sign Circuit Overlaps Cancel Against Convex Tests:** Sign-changing moment profiles $M_k(c)$ can annihilate $\langle f, c \rangle = 0$ on strictly convex functions $f$, requiring higher moments ($d \le r + 2$).
3. **Rational Linear Algebra Erases Integral Torsion:** Passing from $\mathbb{Z}$ to $\mathbb{Q}$ collapses finite torsion $\mathbb{Z}/d_i\mathbb{Z}$ (`H_1(RP^2; Z) = Z/2Z -> 0`).
4. **Non-Stabilizing Kernels Break Inverse-Limit Surjectivity:** Level-wise surjectivity fails $\varprojlim E_n \twoheadrightarrow \varprojlim I_n$ whenever ${\varprojlim}^1 K_n \neq 0$.
5. **Local Curl-Free & Divergence-Free Checks Miss Global Harmonic Holonomy:** On nontrivial cycles ($\beta_1 \ge 1$), flows with $d_1 f = d_0^T f = 0$ can carry nonzero harmonic circulation $f_{\mathrm{harm}} \neq 0$.

---

## 4. Canonical Minimal Realizations & Exact Witnesses

- **Scale-Escape vs. Persistent-Holonomy Witness:** $N_m = J_m = 2^{-m}$ gives $N_m \to 0$ alongside invariant $\widetilde{N}_m = 1$; $\rho_k = 1 - 2^{-(k+2)}$ obeys $\prod \rho_k > 1/2$ uniformly.
- **Circuit-Cone Coercivity vs. Mixed-Sign Cancellation Witness:** On $s = (0, 1, 3, 6, 10)$, pure cone $c_+ = (4, -3, 9, -19, 9)$ ($\lambda = (2, 1, 3) \ge 0$) obeys $\langle s^2, c_+ \rangle = 294 > 0$; mixed-sign $c_{\mathrm{mix}} = (10, -18, 10, -2)$ ($\lambda = (5, -1)$) vanishes on $s^2$ yet separates cleanly on $s^3$ ($\langle s^3, c_{\mathrm{mix}}\rangle = -180 \neq 0$).
- **Integral Torsion Witness ($\mathbb{R}P^2$ & Linear Congruence):** 6-vertex $\mathbb{R}P^2$ (`6` vertices, `15` edges, `10` triangles) has $H_1 = \mathbb{Z}/2\mathbb{Z}$; $2x + 4y = 3$ emits torsion certificate $u = (1)$ ($u^T A \equiv 0 \pmod 2, u^T b \equiv 1 \pmod 2$).
- **Quadratic Lift & Discrete Flow Witnesses:** $x^2 - 2 \pmod 7$ lifts $3 \to 10 \to 2166 \pmod{2401}$; cycle $C_4$ circulation $(1,1,1,1)$ sits entirely in `harmonic` until filling the 2-cell shifts it entirely into `coexact_curl`.

---

## 5. Applied Operational Procedures (How to Use Face XI)

1. **Audit Refinement Sequences Without Vanishing-Current Division:** Track $(\rho_m, \delta_m, \Lambda_m)$ and check boundedness of $\prod \rho_k$ before concluding positive limits.
2. **Test Circuit-Cone Coercivity:** Evaluate $\lambda_{k-1}$ via ramp inner products; if mixed signs occur, emit $r$ and scan monomials $s^d$ ($2 \le d \le r + 2$).
3. **Extract Integral Torsion & Congruence Certificates:** Run unimodular Smith elimination $U A V = D$ over $\mathbb{Z}$ to extract invariant factors $d_i > 1$ or explicit integer-refutation rows $u$.
4. **Certify Rational Pivot Coercivity:** Factor $P(A - cI)P^T = L D L^T$ over $\mathbb{Q}$; accept $c$ iff $D \ge 0$ (else inspect $v^T A v < c \|v\|^2$).
5. **Isolate Global Harmonic Holonomy:** Orthogonally project cochain $f$ onto $\operatorname{im}(d_0)$ and $\operatorname{im}(d_1^T)$ over $\mathbb{Q}$ to inspect $f_{\mathrm{harm}} \in \ker(d_0^T) \cap \ker(d_1)$.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V0, V5)` — 4 Triangles, 8 Links)

Face XI governs the seam where finite rational equivalence lifts into unbounded refinement and integral completion: dividing by vanishing currents, reducing over $\mathbb{Q}$ instead of $\mathbb{Z}$, or ignoring global harmonic loops erases obstructions that survive every local check:

- **$\to$ Terminal Return, Analytical Bounds & Sign-Mixing Resolution ([Face II](discrete_incidence.md), [Face III](partial_offset_continuum.md), [Face XIII](certified_archimedean_completion.md)):** Replaces vanishing-denominator ratios with scale-transported cocycles $(N_m, J_m, \rho_m, \delta_m, \Lambda_m)$, solves [Face VII](toric_phase_interworking.md) Law 5's overlapping 3-term circuit sign-mixing barrier via cumulative-moment ramp duality, and routes Archimedean limits cleanly to exact rational brackets in [Face XIII](certified_archimedean_completion.md).
- **$\to$ Unifies Faces I–IV Through Integral Torsion & Global Holonomy:** Elevates [Face I](relational_whole.md)'s sectioned short exactness (split-exact strictly when the section is a homomorphism) to projective inverse-limit stability (${\varprojlim}^1 = 0$), preserves [Face II](discrete_incidence.md)'s integral saturation torsion via unimodular diagonalization, grounds [Face III](partial_offset_continuum.md)'s positivity in rational pivot coercivity, and splits [Face IV](residual_closure.md)'s cut–cycle kernel cleanly into local curls vs. harmonic holonomy.
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V0, V5)` of $K_6$, Face XI closes four opposite triangles:
  - **`V1` triangle:** [Face I](relational_whole.md) `(V0, V1)` $\leftrightarrow$ [Face XII](cohomology_and_fiber_separation.md) `(V1, V5)` — unimodular Smith reduction turns local coboundary matrices into exact $H^2$ extension classifiers;
  - **`V2` triangle:** [Face II](discrete_incidence.md) `(V0, V2)` $\leftrightarrow$ [Face XIII](certified_archimedean_completion.md) `(V2, V5)` — exact integral torsion and certified rational intervals guard the transition from finite-field checks to Archimedean limits;
  - **`V3` triangle:** [Face III](partial_offset_continuum.md) `(V0, V3)` $\leftrightarrow$ [Face XIV](information_and_causal_intervention.md) `(V3, V5)` — harmonic flow holonomy and pivot coercivity separate true transport curvature from confounded projections;
  - **`V4` triangle:** [Face IV](residual_closure.md) `(V0, V4)` $\leftrightarrow$ [Face XV](typed_categories_and_functoriality.md) `(V4, V5)` — inverse-limit obstruction ${\varprojlim}^1 \neq 0$ explains why level-wise surjectivity alone never guarantees global functorial lifts.
