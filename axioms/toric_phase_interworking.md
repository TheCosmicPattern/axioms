# Face VII — Toric Phase Orbits, Sign-Regular Apertures & Discrete–Continuum Interworking

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V2, V3)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Bridging Face II (discrete packing) and Face III (continuum cascades), this face couples **coprime cyclic orbits into single-cycle torus walks ($\mathbb{Z}/m\mathbb{Z} \times \mathbb{Z}/L\mathbb{Z} \cong \mathbb{Z}/mL\mathbb{Z}$)**, reconciles **non-abelian left-right affine actions with cyclic tours**, sharpens **rational cut-ruler gaps to at most two values**, proves **strict order-2 and order-3 sign-regularity across disjoint continuum apertures**, and constructs **primitive consecutive two-moment circuits** decomposing every finite mass/score cancellation.
>
> **Misunderstanding Addressed**: Connecting discrete incidence (`V2`) to continuum transport (`V3`), this edge refutes rhythm-meter and single-clock illusions (`M11`, `M16`): that bar meter stride equals orbit period or cut-ruler beat spacing, and that sampled circular phases reconstruct unwrapped winding counts without retaining explicit section winding $w \in \mathbb{Z}$.

---

## 1. Primitive Axioms

- **Axiom VII.1 (Coprime Torus Coupling & Orthogonal Idempotents):** For coprime moduli $\gcd(m, L) = 1$, orthogonal idempotents $e_m, e_L \in \mathbb{Z}/mL\mathbb{Z}$ ($e_m \equiv 1 \pmod m, 0 \pmod L$; $e_L \equiv 0 \pmod m, 1 \pmod L$; $e_m + e_L \equiv 1, e_m^2 \equiv e_m, e_L^2 \equiv e_L$) establish the diagonal torus bijection $t \leftrightarrow (t \bmod m,\; t \bmod L)$ inverted via $t \equiv e_m r + e_L j \pmod{mL}$.
- **Axiom VII.2 (Left–Right Affine Action on Non-Commutative Groups):** On $\operatorname{Aff}(\mathbb{F}_p) = \mathbb{F}_p \rtimes \mathbb{F}_p^\times$ ($g_{k, j}(x) = b^j(x + k)$, $\operatorname{ord}_p(b) = L$), simultaneous left scaling and right translation $g \mapsto P_b g S_1$ ($P_b : x \mapsto b x$, $S_1 : x \mapsto x + 1$) traces a single orbit of period $\operatorname{lcm}(p, L) = p L$ even when every single group element has order dividing $p$ or $L$.
- **Axiom VII.3 (Rational Cut-Ruler Balance):** For positive integers $(m, b)$, discrete cut ruler $c_i = \lceil i m / b \rceil$ ($i = 1, \dots, b - 1$) indexes projections strictly by reduced rational slope $m / b$ without importing continuous angles.
- **Axiom VII.4 (Order-$d$ Sign-Regular Kernel & Consecutive Two-Moment Circuits):** A positive kernel family $p_i(u)$ is strictly sign-regular of order $d$ on ordered indices $n_1 < \dots < n_d$ and ordered coordinates $u_1 < \dots < u_d$ when $\det[p_{n_i}(u_j)]_{i, j=1}^d$ keeps one strict nonzero sign across the entire domain.

---

## 2. Universal Laws (Derived With Reasons)

1. **Diagonal Torus Walk, Self-Carry Step Law, Circulant Inversion & Two-Way Inverse (`Z/42 = Z/7 x Z/6`):**
   - For odd prime $p$ and primitive root $b$ ($L = p - 1$, $\gcd(p, L) = 1$), walking digit table $D(r, j) = \lfloor b(b^j r \bmod p)/p \rfloor$ along diagonal $t \mapsto (t \bmod p,\; t \bmod L)$ produces closed walk $w_t = \lfloor b^{t+1} t / p \rfloor \bmod b$ with exact inverse $D(r, j) = w_{e_p r + e_L j}$ and self-carry residue recurrence $s_t = t b^t \bmod p \implies s_{t+1} \equiv b(s_t + b^t) \pmod p$.
   - At $(p, b) = (7, 10)$ ($e_7 = 36, e_6 = 7, t \equiv 36 r + 7 j \pmod{42}$), period-42 walk $w_t$ visits all 42 cells bijectively, vanishes strictly on kernel class $t \equiv 0 \pmod 7$, and hosts half-turn complement ($t \mapsto t + 21$), reversal ($t \mapsto 13 t + 27$), and centered indexing ($t \mapsto 37 t + 36$) inside $\operatorname{Aff}(\mathbb{Z}/42\mathbb{Z})$.
   - For any sequence $g = (g_0, \dots, g_{p-1})$ over $\mathbb{Q}$, shifted sum $T_{x, d} = g_x + g_{(x+d)\bmod p}$, pure circulant $C_{x, d} = g_{(x+d)\bmod p}$, and unshifted sum $A_{x, y} = g_x + g_y$ satisfy $\det(T) = 2\det(C)$ ($\operatorname{rank} A \le 2$), recovering signed weights cleanly from $Y = T^T w$ whether total mass is unknown or diagonal $Y_0$ is omitted ([Finite Geometry](../relations/finite_geometry_and_cyclic_transfers.md) §2). *(Reason: $(t+1)b^{t+1} = b(t b^t + b^t)$, while $T = C + g \mathbf{1}^T$ with $C e_0 = g$ multiplies determinant by $1 + \mathbf{1}^T C^{-1} g = 2$.)*

2. **Additive–Multiplicative Mixing Fiber Spectrum (`log(c) + c`):**
   - Along all $\varphi(p)\varphi(L)$ affine walks $t \mapsto (a t \bmod p,\; c_0 t \bmod L)$, the fiber over $t \equiv c \pmod p$ reads row $a c$ shifted by $c_0 c$ steps with index $\log_b(a) + \log_b(c) + c_0 c \pmod L$. At $(p, b) = (7, 10)$, every one of the `12` walks visits **exactly `5` distinct fiber rows** (`2` rows missing, `1` row tripled — proving cell bijection never implies row bijection). *(Reason: additive $c$ and logarithmic $\log_3(c)$ collide modulo `6` across $\{1..6\}$.)*

3. **Sharp Two-Gap Rational Cut-Ruler Law:**
   - Consecutive cut-ruler steps $c_{i+1} - c_i = \lceil (i+1) m / b \rceil - \lceil i m / b \rceil$ take at most two values: $\{\lfloor m/b\rfloor,\; \lceil m/b\rceil\}$ (attaining both iff $m > b$ and $b \nmid m$). *(Reason: incrementing $i$ by `1` advances $im/b$ by $q + r/b \in [q, q + 1)$, crossing either $q$ or $q + 1$ integers.)*

4. **Order-2 and Order-3 Sign-Regularity & Disjoint Aperture Invertibility:**
   - For squared-lattice cells $f_a(X) = (2 a X - 3) e^{-a X}$ ($a = n^2 \ge 1, X \ge \pi > 3$), order-2 and order-3 Wronskian determinants satisfy for all $1 \le a < b < c$ and $X \ge 3$:
     $$W_2(f_a, f_b) = (a - b)e^{-(a+b)X}\bigl(4X^2 ab - 6X(a+b) + 15\bigr) < 0,$$
     $$W_3(f_a, f_b, f_c) = (a - b)(a - c)(b - c)e^{-(a+b+c)X}\bigl(8X^3 abc - 12X^2(ab+ac+bc) + 30X(a+b+c) - 105\bigr) < 0.$$
     Integrating across arbitrary disjoint intervals $I_{k_1} < I_{k_2} < I_{k_3}$ keeps $\det A < 0$: every three cells yield an invertible coordinate system across any three ordered apertures. *(Reason: strict positivity of quadratic/cubic factors multiplies ordered differences $(a-b)(a-c)(b-c) < 0$.)*

5. **Consecutive Primitive Two-Moment Circuit Basis:**
   - For ordered scores $s_0 < s_1 < \dots < s_m$, the $m - 1$ 3-term circuits $w^{(j)}$ with nonzero entries $(s_{j+2} - s_{j+1},\; -(s_{j+2} - s_j),\; s_{j+1} - s_j)$ at indices $(j, j+1, j+2)$ span the exact $(m - 1)$-dimensional kernel of $(1;\; s_i)$ over $\mathbb{Q}$, decomposing every mass/score cancellation uniquely as $c = \sum_{j=0}^{m-2} \lambda_j w^{(j)}$. *(Reason: staggered leading indices $j$ enforce linear independence while annihilating both constant and linear rows.)*

6. **Cross-Scale Root-Lattice, Polyhedral Reciprocity & Periodic Ring Transfers:**
   - Zero-sum integer fibers $X_{m, 0}$ (`Face III` root lattice $A_{m-1}$) couple through $\Phi_m$ to coprime torus walks (`Face II`), while discrete simplices ($L_P(t) = \binom{t+d}{d}$, $L_{P^\circ}(t) = \binom{t-1}{d}$) and unit cubes ($L_P(t) = (t+1)^d$, $L_{P^\circ}(t) = (t-1)^d$) satisfy Ehrhart reciprocity $(-1)^d L_P(-t) = L_{P^\circ}(t)$ ([Finite Geometry](../relations/finite_geometry_and_cyclic_transfers.md) §2). Conjointly, 1D ring transfer matrix $T = \bigl(\begin{smallmatrix} a & b \\ b & a \end{smallmatrix}\bigr)$ yields rational partition sum $Z_N = (a + b)^N + (a - b)^N$ and spin correlation $\langle s_0 s_r\rangle = \bigl((a+b)^{N-r}(a-b)^r + (a-b)^{N-r}(a+b)^r\bigr)/Z_N$ ([Continuum Transfer](../relations/continuum_transfer_and_operational_routing.md) §8). *(Reason: polynomial reflection $\binom{-t+d}{d} = (-1)^d\binom{t-1}{d}$ and diagonal eigenvalues $a \pm b$ hold identically over $\mathbb{Q}$.)*

---

## 3. Structural Obstructions & Impossibility Laws

1. **Equal Cardinality Does Not Equate Group Laws:** Both $\operatorname{Aff}(\mathbb{F}_7)$ (non-abelian, element orders $\in \{1, 2, 3, 6, 7\}$) and $\mathbb{Z}/42\mathbb{Z}$ (cyclic of order `42`) share size `42` and the 42-cell bijection, yet the 42-cycle on $\operatorname{Aff}(\mathbb{F}_7)$ acts strictly via two-sided $g \mapsto P_3 g S_1$.
2. **Cell Bijection Does Not Imply Row Bijection:** The diagonal walk covers all `42` cells once yet omits `2` of `7` rows while tripling `1` row across every affine walk.
3. **Antidiagonal Lift Exits the Finite Torus:** Whereas complement, reversal, and centered indexing stay inside $\operatorname{Aff}(\mathbb{Z}/42\mathbb{Z})$, antidiagonal $n = r + j$ lifts to $\mathbb{Z}$ outside $\mathbb{Z}/42\mathbb{Z}$.
4. **Cellwise Visibility Does Not Force Single Sign After Summation:** Although every 3-lobe circuit is nonzero prior to summation, signed combinations $\sum \lambda_j w^{(j)}$ can mix signs and cancel post-sum.
5. **Discrete Cut Rulers Require No Angular Sphere:** Importing polar angles $\theta \in [0, \pi)$ or irrational three-gap bounds fabricates continuous noise absent from the exact 2-gap cut ruler.

---

## 4. Canonical Minimal Realizations & Exact Witnesses

- **$\mathbb{Z}/42\mathbb{Z}$ Torus Walk Witness:** $w = (0,4,5,5,2,5,8,0,2,7,7,8,7,5,0,8,1,1,5,1,7,0,5,4,4,7,4,1,0,7,2,2,1,2,4,0,1,8,8,4,8,2)$; adjacent sum $u_t = 9$ iff $t \equiv 3 \pmod 7$ (`6` anchors `{3,10,17,24,31,38}`), row multiplicity `[0, 3, 4, 4, 2, 4, 6]`.
- **Two-Gap Cut-Ruler Witness:** At $(m, b) = (6, 4)$, cuts $\lceil 6i/4\rceil = (2, 3, 5)$ have gaps `(1, 2)` $\subseteq \{1, 2\}$.
- **Sign-Regular & Circuit Witness:** $P_2(3, 1, 4) = 69 > 0$, $P_3(3, 1, 4, 9) = 3\,639 > 0$; scores $(0, 1, 4, 6)$ yield primitive circuits $(3, -4, 1, 0)$ and $(0, 2, -5, 3)$.

---

## 5. Applied Operational Procedures (How to Use Face VII)

1. **Serialize a Coprime 2D Periodic Table Losslessly:** Solve $e_m \equiv 1 \pmod m, 0 \pmod L$ and $e_L = 1 - e_m \bmod m L$; map $(r, j) \leftrightarrow t \equiv e_m r + e_L j \pmod{m L}$.
2. **Test Affine Walk Symmetry & Fiber Coverage:** Verify $w_t + w_{t + pL/2} = b - 1$ off $p \mid t$ and compute fiber string counts $\log_b(c) + c \pmod L$ before assuming row uniformity.
3. **Generate Base-Neutral Discrete Cuts:** Evaluate $c_i = \lceil i m / b \rceil$ directly from rational slope $m / b$ and verify gaps belong to $\{\lfloor m/b\rfloor, \lceil m/b\rceil\}$.
4. **Peel Any Two-Moment Cancellation Into Primitive Circuits:** Peel $\lambda_j = c_j / (s_{j+2} - s_{j+1})$ left-to-right subtracting $\lambda_j w^{(j)}$ at each step.
5. **Certify 3-Cell Aperture Invertibility & Lattice Reciprocity:** Verify $P_2 > 0, P_3 > 0$ on ordered parameters $a < b < c$ and include sign $(-1)^d$ when testing polyhedral reciprocity $(-1)^d L_P(-t) = L_{P^\circ}(t)$.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V2, V3)` — 4 Triangles, 8 Links)

Face VII occupies the seam where discrete coprime cycles meet continuous apertures: it shows why cell-level bijection does not guarantee row uniformity, and why two-gap cut rulers need no continuous angles to balance rational slopes:

- **$\to$ Core Retraction ([Face II](discrete_incidence.md) & [Face III](partial_offset_continuum.md)):** Toric walks and cut rulers bridge discrete seats (`Face II`) directly to shifted thresholds, root lattices, and sign-regular apertures (`Face III`), keeping finite periodicity cleanly decoupled from unwrapped continuum winding.
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V2, V3)` of $K_6$, Face VII closes four opposite triangles:
  - **`V0` triangle:** [Face II](discrete_incidence.md) `(V0, V2)` $\leftrightarrow$ [Face III](partial_offset_continuum.md) `(V0, V3)` — coprime diagonal walks connect discrete parity orbits directly to rational cut-word rhythms;
  - **`V1` triangle:** [Face V](source_substantiation.md) `(V1, V2)` $\leftrightarrow$ [Face VI](sectioned_quotient_folds.md) `(V1, V3)` — `42` off-diagonal deck contacts and sectioned self-carry scaling track how finite walks wrap without losing winding;
  - **`V4` triangle:** [Face IX](chiral_orientation_and_horizon.md) `(V2, V4)` $\leftrightarrow$ [Face X](terminal_return_and_continuation.md) `(V3, V4)` — affine torus reversal ($t \mapsto 13t + 27$) and two-moment circuits separate local sign-regularity from post-sum cancellation;
  - **`V5` triangle:** [Face XIII](certified_archimedean_completion.md) `(V2, V5)` $\leftrightarrow$ [Face XIV](information_and_causal_intervention.md) `(V3, V5)` — Ehrhart reciprocity and certified intervals guard the transition from finite toric samples to continuous spectra.
