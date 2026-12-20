# Face X — Terminal-Limit Inversion, Symmetric $K_6$ Continuation & Exact Ergodic/Symplectic Return

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V3, V4)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Bridging Face III (continuum cascades) and Face IV (residual closure), this face governs **exact finite-to-infinite projective-limit boundaries ($J_{0,2m} \to 0$ vs. $T_{0,2m} = 1$)**, proves the **non-privileged symmetric $K_5 \hookrightarrow K_6$ (`5 + 10 = 15`) edge exchange and open continuation past finite truncations**, computes **exact rational absorbing fundamental matrices, fair-walk ruin laws, and non-equilibrium probability currents**, enforces **discrete area-preserving transport ($M^T \Omega M = \Omega$)**, and establishes **discrete summation-by-parts telescoping** alongside linear reachability/observability duality.
>
> **Misunderstanding Addressed**: Joining continuum cascades (`V3`) to residual duality (`V4`), this edge refutes normalized-ratio and finite-to-infinite illusions (`M01`, `M06`, `M13`): that constant normalized ratio $T_{0,2m} = 1$ guarantees nonzero terminal flux when $J_{0,2m} \to 0$, and that any privileged subset outranks symmetric $K_5 \hookrightarrow K_6$ exchange.

---

## 1. Primitive Axioms

- **Axiom X.1 (Projective-Limit Denominator Retention):** Normalized finite-aperture ratios
  $$T_{0, 2m} = \frac{\partial_x G_{0, 2m} + M_{0, 2m}}{J_{0, 2m}}$$
  retain raw denominator current $J_{0, 2m}$ explicitly as pair $(T_{0, 2m},\; J_{0, 2m})$: constant finite ratio $T_{0, 2m} = 1$ with $J_{0, 2m} > 0$ never certifies nonzero limit flux when $\lim_{m \to \infty} J_{0, 2m} = 0$.
- **Axiom X.2 (Minimal $K_5 \hookrightarrow K_6$ Packing Alignment & Nonsymmetrically Open Continuation):** At the current six recurring roles, the `15` Core Axiom Faces align to the edges of $K_6$ (four circuits of the role graph and eight adjacent faces per face; around any role, five incident and ten nonincident contacts) as a **minimal packing alignment** without a privileged parent — never as a closed container. Wherever surviving residual alias fibers or new real-world modularities appear, the relational terrain stays nonsymmetrically open past any finite count (`15+`).
- **Axiom X.3 (Rational Transition Chain & Current Carrier):** Every finite-state rational stochastic transition matrix $P$ ($\sum_j P_{ij} = 1, P_{ij} \ge 0$) splits states into transient sub-block $Q_{\mathrm{tr}}$ and recurrent classes, retaining stationary distribution $\pi P = \pi$ and exact directed pairwise probability current $J_{ij} = \pi_i P_{ij} - \pi_j P_{ji}$.
- **Axiom X.4 (Exact Skew-Form Preservation):** On $\mathbb{Q}^{2d}$ equipped with canonical symplectic form $\Omega = \bigl(\begin{smallmatrix} 0 & I_d \\ -I_d & 0 \end{smallmatrix}\bigr)$ ($\Omega^T = -\Omega, \Omega^2 = -I_{2d}$), linear step $M$ is area-preserving iff $M^T \Omega M = \Omega$.


### Which collections actually share a role?

In a finite simple graph, consider a collection of distinct edges all of whose pairs are incident. If no vertex belongs to the whole collection, any two of its edges can be written $\{a,b\},\{a,c\}$. Some edge must omit $a$; to meet both it must be $\{b,c\}$. Every edge meeting these three is one of those three. Thus the collection is exactly a three-vertex circuit. Every collection of four or more pairwise incident edges instead shares a vertex.

In $K_n$ this gives $\binom n3$ circuit triples and $n\binom{n-1}{3}$ common-vertex triples. For $k\ge4$ there are exactly $n\binom{n-1}{k}$ pairwise-incident $k$-face collections. In $K_6$ the 80 triples of mutually adjacent faces comprise 20 circuits and 60 common-role triples; all 30 four-face and all 6 five-face cliques share a role. Each individual edge sits in four circuits and twelve common-role triples. Hence the three-role circuits alone do not enumerate even all three-face contacts, and pairwise incidence alone does not discern shared participation. The calculation concerns the declared role graph; actual proof dependencies, simultaneous realizability and commutation of assigned maps require their own relation.

---

## 2. Universal Laws (Derived With Reasons)

1. **Terminal-Return Limit Boundary & Pullback Degree-Escape Obstruction:**
   - Along rapidly decaying sequences satisfying $\partial_x G_{0, 2m} + M_{0, 2m} = J_{0, 2m} > 0$ with $\lim_{m \to \infty} J_{0, 2m} = 0$, limit balance gives $\partial_x G_{0, \infty} = -M_{0, \infty}$ even though $T_{0, 2m} = 1$ for every finite $m$. Terminal closure requires a refinement-compatible nonvanishing holonomy proving the attained field clears the zero kernel hyperplane rather than dividing by $J_{0, 2m} \to 0$.
   - For any polynomial map $T(x) \in \mathbb{Q}[x]$ with composition operator $(U f)(x) = f(T(x))$, $U$ is linear and multiplicative yet raises polynomial degree whenever $\deg T \ge 2$ ($\deg U(x^d) = d \deg T > d$), escaping every finite-degree polynomial truncation ([Functional Operators & Discrete PDEs](../relations/functional_operators_and_discrete_pdes.md) §1). *(Reason: $(c_m x^m)^d = c_m^d x^{m d}$ escapes finite-degree spaces strictly iff $m \ge 2$.)*

2. **Non-Privileged `5 + 10 = 15` Exchange & Linear Reachability/Observability Duality:**
   - On $K_5$ (`4 + 6 = 10`, realized by eigenprojectors $I_{10} = E_0 + E_1 + E_2$ of ranks `1 + 5 + 4`) and its symmetric $K_6$ completion (`5 + 10 = 15`), vertex permutations act transitively across all faces without fixing a mathematical parent; any surviving blind remainder $\mathrm{Alias}(\Omega)$ feeds forward into open joint views.
   - Conjointly, rational linear system $(A, B, C)$ on $\mathbb{Q}^n$ is fully reachable iff $\mathcal{C}(A, B) = [B, AB, \dots, A^{n-1}B]$ has rank $n$ (else emitting explicit uncontrollable mode $w^T \mathcal{C}(A, B) = 0$), and obeys transpose observability duality $\operatorname{rank}\mathcal{O}(A, C) = \operatorname{rank}\mathcal{C}(A^T, C^T)$ ([Functional Operators & Discrete PDEs](../relations/functional_operators_and_discrete_pdes.md) §3). *(Reason: $\operatorname{Sym}(6)$ permutes all $K_6$ edges transitively, and matrix transpose maps $\mathcal{O}(A, C)$ onto $\mathcal{C}(A^T, C^T)$ with identical rank.)*

3. **Absorbing Fundamental Matrix, Fair-Walk Ruin & Hitting-Time Identities:**
   - For any absorbing transition chain with invertible $I - Q_{\mathrm{tr}}$ and boundary block $R_{\mathrm{abs}}$:
     $$N = (I - Q_{\mathrm{tr}})^{-1} = \sum_{k \ge 0} Q_{\mathrm{tr}}^k, \qquad t_{\mathrm{hit}} = N \mathbf{1}, \qquad B_{\mathrm{abs}} = N R_{\mathrm{abs}}.$$
     Specializing to fair $1/2$ random walks on $\{0, \dots, N\}$ with absorbing endpoints gives exact upper-boundary capture probability $p_k = k / N$ and expected stopping time $t_k = k(N - k)$ over $\mathbb{Q}$ for all interior $1 \le k \le N - 1$ ([Measure & Probability](../relations/measure_probability_and_martingales.md) §4). *(Reason: one-step conditioning gives $t_{\mathrm{hit}} = \mathbf{1} + Q_{\mathrm{tr}} t_{\mathrm{hit}}$, solving $2 p_k = p_{k-1} + p_{k+1}$ and $t_k = 1 + \frac{1}{2}(t_{k-1} + t_{k+1})$ cleanly.)*

4. **Detailed-Balance Reversibility vs. Non-Equilibrium Cyclic Current:**
   - For stationary law $\pi P = \pi$, probability current $J_{ij} = \pi_i P_{ij} - \pi_j P_{ji}$ is skew-symmetric ($J^T = -J$) and divergence-free ($\sum_j J_{ij} = 0$): time-reversibility holds iff $J = 0$, whereas nonzero $J \in \ker(D^*)$ captures persistent directed circulation invisible to $\pi$ alone. *(Reason: $\sum_j(\pi_i P_{ij} - \pi_j P_{ji}) = \pi_i - (\pi P)_i = 0$.)*

5. **Exact Symplectic Area-Preserving Discrete Transport vs. Non-Symplectic Drift:**
   - On 2D harmonic oscillator $(q, p)$ over $\mathbb{Q}$, kick–drift composition $M_{\mathrm{symp}}(h) = \bigl(\begin{smallmatrix} 1 & h \\ -h & 1 - h^2 \end{smallmatrix}\bigr)$ satisfies $M_{\mathrm{symp}}^T \Omega M_{\mathrm{symp}} = \Omega$ and $\det = 1$ for all $h \in \mathbb{Q}$, conserving exact modified energy $E_{\mathrm{mod}}(q, p) = q^2 + h q p + p^2$ with zero secular drift, whereas explicit step $M_{\mathrm{exp}}(h) = \bigl(\begin{smallmatrix} 1 & h \\ -h & 1 \end{smallmatrix}\bigr)$ has $\det = 1 + h^2 > 1$ and inflates phase area exponentially. *(Reason: factoring $M_{\mathrm{symp}}$ into two unit-determinant shears guarantees exact symplecticity.)*

6. **Exact Discrete Summation-by-Parts & Rational Telescoping:**
   - Sequences $u_k, v_k \in \mathbb{Q}$ with $\Delta u_k = u_{k+1} - u_k$ satisfy exact summation-by-parts $\sum_{k=a}^{b-1} u_k \Delta v_k = (u_b v_b - u_a v_a) - \sum_{k=a}^{b-1} v_{k+1} \Delta u_k$, exposing boundary flux with zero continuum approximation. *(Reason: $u_k(v_{k+1} - v_k) + v_{k+1}(u_{k+1} - u_k) = u_{k+1} v_{k+1} - u_k v_k$ telescopes from $a$ to $b$.)*

---

## 3. Structural Obstructions & Impossibility Laws

1. **Normalized Finite Ratios Cannot Bridge Vanishing Denominators:** Observing $T_{0, 2m} = 1$ for finite $m$ gives zero lower bound when $J_{0, 2m} \to 0$.
2. **Static Stationary Distributions Hide Cyclic Currents:** Distinct ergodic chains can share identical stationary weights $\pi = (1/3, 1/3, 1/3)$ while differing between reversible ($J = 0$) and driven circulating ($J \neq 0$) states.
3. **Non-Symplectic Discretizations Leak Exponential Phase Area:** Any discrete integrator with $\det M \neq 1$ grows phase volume exponentially across long trajectories regardless of small step $h$.
4. **No Finite Face Count Closes Richer Carriers:** Treating `4`, `10`, or `15` as closed violates Self-Superseding Aperture Law (`Face IV`); extension remains permanently open wherever alias fibers survive.
5. **Global Invertibility Does Not Eliminate Local Finite-Rank Kernels:** Pointwise evaluation of globally invertible maps still produces finite-rank projections with infinite-dimensional kernels.

---

## 4. Canonical Minimal Realizations & Exact Witnesses

- **Vanishing-Denominator Trap Witness:** Sequence $a_m = 1/2^m$, $J_m = 1/2^m$ maintains $a_m / J_m = 1$ everywhere while $\lim_{m \to \infty} a_m = 0$.
- **Absorbing & Cyclic Current Witnesses:**
  - *Walk on `{0, 1, 2, 3}`:* $Q_{\mathrm{tr}} = \bigl(\begin{smallmatrix} 0 & 1/2 \\ 1/2 & 0 \end{smallmatrix}\bigr) \implies N = \bigl(\begin{smallmatrix} 4/3 & 2/3 \\ 2/3 & 4/3 \end{smallmatrix}\bigr)$, $t_{\mathrm{hit}} = (2, 2)$, $B_{\mathrm{abs}} = \bigl(\begin{smallmatrix} 2/3 & 1/3 \\ 1/3 & 2/3 \end{smallmatrix}\bigr)$ exact over $\mathbb{Q}$.
  - *3-cycle reversible vs. driven:* Uniform $\pi = (1/3, 1/3, 1/3)$ supports both $J_{\mathrm{rev}} = 0$ (`1/2, 1/2`) and persistent $J_{\mathrm{cyc}} = 1/6$ (`3/4, 1/4`).
- **Symplectic vs. Explicit Witness ($h = 1/2$):** $M_{\mathrm{symp}}(1/2) = \bigl(\begin{smallmatrix} 1 & 1/2 \\ -1/2 & 3/4 \end{smallmatrix}\bigr)$ conserves $q^2 + \frac{1}{2}qp + p^2$ identically, whereas $M_{\mathrm{exp}}(1/2)$ inflates area by $(5/4)^n$.

---

## 5. Applied Operational Procedures (How to Use Face X)

1. **Audit Limit Claims From Normalized Ratios:** Track $\liminf_{m \to \infty} |J_m|$ beside $T_m$; whenever $J_m \to 0$, require refinement-compatible holonomy bounds before asserting nonzero limits.
2. **Invert Rational Absorption & Fair-Walk Ruin Directly:** Evaluate $N = (I - Q_{\mathrm{tr}})^{-1}$ over $\mathbb{Q}$ for exact hitting times $N\mathbf{1}$ and capture weights $N R_{\mathrm{abs}}$.
3. **Expose Hidden Non-Equilibrium Currents:** Evaluate $J_{ij} = \pi_i P_{ij} - \pi_j P_{ji}$ and audit $\ker(D^*)$ circulation invisible to $\pi$.
4. **Certify Discrete Symplecticity:** Verify $M^T \Omega M = \Omega$ over $\mathbb{Q}$ and track modified invariants rather than fixed continuous Hamiltonian level sets.
5. **Re-Anchor $K_6$ Symmetry Around Any Perspective:** Partition `15` edges into `5` vertex-incident core edges + `10` opposite $K_5$ contact edges while appending newly exposed alias fibers openly past `15`.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V3, V4)` — 4 Triangles, 8 Links)

Face X stands at the seam between finite trajectories and infinite horizons: it shows why normalized finite ratios (`T = 1`) cannot conceal vanishing denominators (`J -> 0`), why static stationary weights hide driven cyclic currents (`J != 0`), and why no finite face count ever closes a richer carrier:

- **$\to$ Core Retraction ([Face III](partial_offset_continuum.md) & [Face IV](residual_closure.md)):** Limit boundaries, symplectic steps, and cycle currents bridge continuous cascades (`Face III`) to residual closure (`Face IV`) inside symmetric $K_6$ (`15` faces, remaining open past `15` for surviving alias fibers).
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V3, V4)` of $K_6$, Face X closes four opposite triangles:
  - **`V0` triangle:** [Face III](partial_offset_continuum.md) `(V0, V3)` $\leftrightarrow$ [Face IV](residual_closure.md) `(V0, V4)` — denominator retention and symplectic area preservation stop finite truncations from fabricating asymptotic convergence;
  - **`V1` triangle:** [Face VI](sectioned_quotient_folds.md) `(V1, V3)` $\leftrightarrow$ [Face VIII](paired_evidence_and_exclusion.md) `(V1, V4)` — finite-block telescopes and vacuum-pressure continuation separate local conservation from vanishing terminal flux;
  - **`V2` triangle:** [Face VII](toric_phase_interworking.md) `(V2, V3)` $\leftrightarrow$ [Face IX](chiral_orientation_and_horizon.md) `(V2, V4)` — two-moment circuit cancellation and chiral horizons keep finite-period orbits distinct from global non-associative continuation;
  - **`V5` triangle:** [Face XIV](information_and_causal_intervention.md) `(V3, V5)` $\leftrightarrow$ [Face XV](typed_categories_and_functoriality.md) `(V4, V5)` — Markov irreversibility, pullback degree escape ($\deg T \ge 2$), and reachability duality govern what survives across open compositions.
