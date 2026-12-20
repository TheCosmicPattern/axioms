# Alexandroff $T_0$ Separation, Simplicial Cup Pairings & Discrete Gauss–Bonnet

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Residual Closure`](../axioms/residual_closure.md) · [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) · [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) · Terminology: [Cycle Periods, Harmonic Components & Torsion](../terminology/GLOSSARY.md) (`TR43`, `TR44`, `TR154`) · Companion Engine: `TopologyAndDifferentialGeometryEngine` (`--audit-topology-and-curvature`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Topology and discrete differential geometry invite one pervasive misconception: that additive rank counts such as Betti numbers ($\beta_0, \beta_1, \beta_2$) characterize a space completely. In truth, rational Betti numbers erase finite integral torsion ($\mathbb{Z}/2\mathbb{Z}$), erase multiplicative cohomology cup structure separating a torus from a wedge of spheres and circles, and omit sign-sensitive Christoffel symmetry and subdivision-invariant circulation. Each layer below restores those missing invariants in exact $\mathbb{Z}/\mathbb{Q}$ arithmetic.

## 1. Finite Alexandroff $T_0$ Topologies vs. Collapsed Preorders

**Generating Core Faces**: [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).

1. **Order–Topology Bijection on Finite Sets:** On any finite carrier $X$, every reflexive and transitive relation ($\le$, a preorder) generates a unique Alexandroff topology whose open sets are the upward-closed sets $U \subseteq X$ ($x \in U \text{ and } x \le y \implies y \in U$), with interior operator equal to the greatest upset inside $S$ and closure equal to its downward saturation.
2. **Exact Separation Identity ($T_0 \iff$ Anti-Symmetry):** An Alexandroff space obeys $T_0$ separation (for every $x \neq y$, some open set contains one without the other) **if and only if** its underlying preorder is anti-symmetric ($x \le y \text{ and } y \le x \implies x = y$), i.e., a genuine partial order. Whenever an indistinguishable pair $x \le y \le x$ ($x \neq y$) coexists inside a non-$T_0$ preorder, every open upper set treats $x$ and $y$ identically, while passing to the strict condensation poset quotients out those indiscrete cycles.

- **Reason:** Minimal open neighborhood of $x$ is its principal up-set $\uparrow\! x = \{z : x \le z\}$, so $\uparrow\! x = \uparrow\! y$ holds **if and only if** both $x \le y$ and $y \le x$.
- **Space Bridged:** Bridges finite relational preorders and Alexandroff open-set topologies by tying $T_0$ separation directly to anti-symmetry and exposing indiscrete cycles collapsed by condensation.
- **Failing Twin:** Calling a collapsed two-point indiscrete cycle ($a \le b$ and $b \le a$ with $a \neq b$) a $T_0$ topology fails immediately because every open upper set containing $a$ necessarily contains $b$.

---

## 2. Simplicial Chain Homology, Integral Torsion & Alexander–Whitney Cup Pairings

**Generating Core Faces**: [`Residual Closure`](../axioms/residual_closure.md) (`Face IV`), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) (`Face XI`, Law 3 & Law 5), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).

Recall that $H_k(\mathbb{Q})$ captures only free rational Betti counts $\beta_k = \dim \ker_{\mathbb{Q}} \partial_k - \operatorname{rank}_{\mathbb{Q}} \partial_{k+1}$, leaving two independent topological structures invisible until integral diagonalization and simplicial cochain multiplication are retained.

1. **Integral Unimodular Homology Torsion ($\mathbb{R}P^2$ Witness):** Unimodular integer diagonalization $U \partial_{k+1} V = \operatorname{diag}(d_1, \dots, d_r, 0, \dots, 0)$ over $\mathbb{Z}$ exposes exact torsion summands $\mathbb{Z}/d_i\mathbb{Z}$ ($d_i > 1$) erased by $\mathbb{Q}$. On the minimal $6$-vertex triangulation of the real projective plane $\mathbb{R}P^2$ ($6$ vertices, $15$ edges, $10$ triangles, Euler characteristic $\chi = 1$), rational Betti ranks equal $(1, 0, 0)$ — indistinguishable from a single point over $\mathbb{Q}$ — whereas unimodular integral reduction extracts $H_1(\mathbb{R}P^2; \mathbb{Z}) \cong \mathbb{Z}/2\mathbb{Z}$.
2. **Simplicial Alexander–Whitney Cup Product Matrix ($T^2$ vs. $S^2 \vee S^1 \vee S^1$):** Given any vertex ordering $v_0 < v_1 < v_2$ on an oriented 2-complex and 1-cocycles $\alpha, \beta \in \ker d_1$, the Alexander–Whitney diagonal approximation evaluates their cup product 2-cochain on each oriented triangle $(v_0, v_1, v_2)$ via
   $$(\alpha \smile \beta)(v_0, v_1, v_2) := \alpha(v_0, v_1)\,\beta(v_1, v_2),$$
   Summing over an integral 2-cycle gives an alternating pairing on rational $H^1$. The boundary of the supplied triangle sum must vanish for this argument to apply. The seven-vertex torus and the wedge both have Betti vector $(1,2,1)$ and torsion-free homology. In the computed bases their pairings on the indicated cycles are
   $$\operatorname{Cup}(T^2) = \begin{pmatrix} 0 & -7 \\ 7 & 0 \end{pmatrix} \;\;(\det = 49 \neq 0), \qquad \operatorname{Cup}\bigl(S^2 \vee S^1 \vee S^1\bigr) = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix} \;\;(\det = 0).$$

- **Reason:** Dividing by `2` in $\mathbb{Q}$ eliminates every integer constraint $2 c \in \operatorname{im}_{\mathbb{Z}} \partial_2$; similarly, Betti ranks see only linear vector space dimension of $H^1$, whereas $(\alpha \smile \beta)([M])$ integrates transversal loop crossings across filled 2-simplices, vanishing identically when two 1-cycles touch at one wedge point with no spanning torus surface.
- **Which changes affect the pairing?** Counting every torus triangle twice leaves the complex and its Betti numbers unchanged. It doubles every matrix entry and multiplies the determinant by four, from 49 to 196. Reversing just one triangle leaves three uncancelled edges. The implementation reports their signed coefficients and the cochain evaluation; a cohomology pairing for that chain is unavailable. Changing the cohomology basis can also change the determinant while preserving rank. The [Hodge example](https://github.com/TheCosmicPattern/hodge/blob/ca30954/arxiv_submission/Hodge_Residual.tex) computes determinant one using cocycles dual to the integral periods on the same torus.
- **Failing Twin:** Equating $T^2$ with $S^2 \vee S^1 \vee S^1$ from matching $\beta = (1, 2, 1)$ fails under cup-pairing ($49 \neq 0$), and claiming $\mathbb{R}P^2$ has trivial 1-homology from $\beta_1(\mathbb{Q}) = 0$ overlooks its invariant torsion factor `2`.

---

## 3. Discrete Exterior Calculus, Polar Levi-Civita Symbols & Descartes Gauss–Bonnet

**Generating Core Faces**: [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Residual Closure`](../axioms/residual_closure.md) (`Face IV`).

1. **Exact Rational Levi-Civita Christoffel Symbols:** For any symmetric invertible polynomial metric tensor $g_{ij}(x) \in \mathbb{Q}(x)^{d \times d}$ with rational inverse $g^{kl}$, torsion-free covariant connection coefficients compute directly in $\mathbb{Q}(x)$ without square roots:
   $$\Gamma^k_{ij} = \frac{1}{2}\sum_l g^{kl}\bigl(\partial_i g_{jl} + \partial_j g_{il} - \partial_l g_{ij}\bigr), \qquad \Gamma^k_{ij} = \Gamma^k_{ji}.$$
   In flat 2D polar coordinates $g = \operatorname{diag}(1, r^2)$, this produces the exact nonzero radial–angular symbols $\Gamma^r_{\theta\theta} = -r$ and $\Gamma^\theta_{r\theta} = \Gamma^\theta_{\theta r} = 1/r$.
2. **Descartes Polyhedral Angular-Defect Gauss–Bonnet Law:** On any closed triangulated/polyhedral surface $M$, the local vertex angular deficit in normalized full-turn units (replacing continuous $2\pi$ multiples with exact integer/rational triangle angle fractions $\sigma_v$) sums identically to the Euler characteristic:
   $$\frac{1}{2\pi}\sum_{v \in V} \kappa_{\mathrm{poly}}(v) = V - E + F = \chi(M),$$
   yielding exact integers $\chi = 2$ on the regular tetrahedron and cube ($3$-valent / triangulated cube), $\chi = 1$ on $\mathbb{R}P^2$, and $\chi = 0$ on the $7$-vertex torus $T^2$ (`6(1 - k_v/6)` rational turn sums matching [`Face II`](../axioms/discrete_incidence.md) Law 6).

- **Reason:** Because metric symmetry $g_{jl} = g_{lj}$ makes the $\partial_i g_{jl} + \partial_j g_{il}$ sum symmetric in $(i, j)$, $\Gamma^k_{ij}$ is torsion-free iff the subtracted term carries $-\partial_l g_{ij}$; summing vertex turn defects across $F$ polygonal faces counts $(E - F)$ full turns identically by face-degree incidence $2E = \sum k_f$.
- **Space Bridged:** Bridges smooth Riemannian metric connections and discrete polyhedral vertex-defect sums over exact rational fractions, linking torsion-free Christoffel symmetry directly to Descartes Gauss–Bonnet $\chi(M)$.
- **Failing Twin:** Flipping the sign on the second partial derivative ($\partial_i g_{jl} - \partial_j g_{il} - \partial_l g_{ij}$) breaks torsion symmetry $\Gamma^k_{ij} = \Gamma^k_{ji}$ immediately whenever metric components depend on multiple coordinates.

---

## 4. Subdivision-Invariant Circulation, Variational Momentum & Cellular Critical Bounds

**Generating Core Faces**: [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) (`Face XI`, Law 5), [`Residual Closure`](../axioms/residual_closure.md) (`Face IV`, Law 9).

Three refinement-stable invariants govern discrete integration and Morse gradient flows across arbitrary cell subdivisions:

1. **Subdivision-Invariant Discrete Boundary Circulation:** Evaluating the piecewise-linear rotational 1-form $\omega = -y\,dx + x\,dy$ ($d\omega = 2\,dx \wedge dy$) counterclockwise around the boundary of $[0, 1]^2$ partitioned into $s$ equal segments per edge via exact rational shoelace increments $\sum_k (x_k y_{k+1} - y_k x_{k+1})$ stays identically constant at **`2`** across every dyadic refinement $s = 1, 2, 4, 8, 16, \dots$, whereas an exact gradient $\omega = d(x^2 + y^2)$ telescopes identically to `0` and an unscaled step sum drifts linearly with $s$.
2. **Discrete Variational Stationarity & Translation-Symmetry Momentum:** For the fixed-endpoint discrete quadratic action $S(q) = \frac{1}{2}\sum_{k=0}^{N-1} (q_{k+1} - q_k)^2$ over $\mathbb{Q}$, stationarity $q_{k+1} - 2 q_k + q_{k-1} = 0$ isolates the unique affine extremal path $q^*$ carrying conserved translation momentum $p_k = q_{k+1} - q_k = (q_N - q_0)/N$, while every nonzero endpoint-preserving perturbation $\eta$ ($\eta_0 = \eta_N = 0$) obeys exact second-variation coercivity $S(q^* + \eta) - S(q^*) = S(\eta) > 0$.
3. **Cellular Critical-Point Weak & Strong Inequalities (Discrete Morse Bounds):** On any finite cell complex with homology Betti ranks $(\beta_0, \dots, \beta_d)$ and valid cellular gradient vector field leaving $(c_0, \dots, c_d)$ critical cells, weak bounds $c_k \ge \beta_k$, strong alternating partial bounds $\sum_{j=0}^k (-1)^{k-j} c_j \ge \sum_{j=0}^k (-1)^{k-j} \beta_j$, and exact total alternating conservation $\sum_{j=0}^d (-1)^j c_j = \sum_{j=0}^d (-1)^j \beta_j$ hold without continuum calculus.

- **Reason:** Exact signed shoelace integration over linear edges computes $2 \times \mathrm{Area}$ independently of boundary segment count $s$; summation by parts annihilates the first variation of $S(q^* + \eta)$ whenever $\Delta^2 q^* = 0$ and $\eta_0 = \eta_N = 0$; non-minimal critical cells cancel strictly in adjacent-degree pairs $(k, k+1)$, preserving every total alternating sum while keeping alternating prefix excesses non-negative.
- **Space Bridged:** Bridges cell-subdivision refinement, discrete variational momentum, and cellular Morse inequalities so area circulation, extremal coercivity, and harmonic critical floors remain invariant under mesh refinement.
- **Failing Twin:** Dropping the step-length normalization from the boundary circulation sum makes the integral drift linearly as $s$ refines, just as accepting $c_1 < \beta_1$ violates the weak critical-cell floor by missing a global harmonic loop.
