# Face VI — Sectioned Quotient Arithmetic, Moving-Boundary Telescoping & Unbounded Operator Folds

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V1, V3)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Bridging Face I (situated occurrences & relational wholes) and Face III (continuum cascades), this face replaces lossy modular arithmetic with **lossless sectioned quotients `(value, kernel winding, carry)`**, separates **commuting bilinear mixed responses from localized seam-crossing jumps**, establishes the **all-scale odd-block moving-boundary telescope (`4 + 3` lossless local packet)**, and constructs **unbounded invertible operator folds** that preserve exact exterior currents and discrete harmonic potentials without finite-grid truncation.
>
> **Misunderstanding Addressed**: Joining shared observations (`V1`) to rational continuum transport (`V3`), this edge refutes the discarded-carry and wrap-around illusions (`M02`, `M05`, `M15`): that fixed-width `-(-128) = -128` is unavoidable rather than a missing section carry $\kappa_s^- = +1$, that every sectioned quotient `(q, s, r)` splits homomorphically (true strictly when $\kappa_s = 0$), and that affine step symmetry centers at the midpoint instead of endpoints `{0, q}`.

---

## 1. Primitive Axioms

- **Axiom VI.1 (Lossless Sectioned Quotient Pair):** For integer modulus $n \ge 2$ and declared section $s : \mathbb{Z}/n\mathbb{Z} \hookrightarrow \mathbb{Z}$ ($s(r) \equiv r \pmod n$), every $x \in \mathbb{Z}$ decomposes bijectively via $D_s(x) = (w, r)$ and $J_s(w, r) = s(r) + n w$ ($J_s \circ D_s = \mathrm{id}_{\mathbb{Z}}$, $D_s \circ J_s = \mathrm{id}_{\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z}}$), preserving vertical winding $w = \operatorname{vert}_s(x)$ explicitly.
- **Axiom VI.2 (Section-Dependent Carry as Kernel Structure):** Arithmetic on sectioned pairs emits both residue and exact section carry $\kappa_s$:
  $$(w_1, a) +_s (w_2, b) = \bigl(w_1 + w_2 + \kappa_s^+(a, b),\; a + b \bmod n\bigr), \qquad \kappa_s^+(a, b) = \frac{s(a) + s(b) - s(a + b)}{n} \in \mathbb{Z},$$
  with negation seam $\kappa_s^-(a) = (-s(a) - s(-a))/n$ and scaling carry $c_{b, n, s}(r) = (b\,s(r) - s(b r))/n$ reconstructing $b(s(r) + n w) = s(b r) + n(b w + c_{b, n, s}(r))$ identically.
- **Axiom VI.3 (Moving-Boundary Seam Identity):** Along contiguous cells $I_k = [k h, (k + 1) h]$ ($h > 0$) with boundary density $p_j = p(j h)$, weighted moments $(a_k, D_k)$, and seam current $E_k = c_h[(k + 1) p_{k + 1} + k p_k]$, scale differentiation satisfies $\partial_x D_k = -a_k + E_k$.
- **Axiom VI.4 (Unbounded Shift-Fold Operator):** On rapidly decaying carriers, contractive weighted forward shift $S_{\tau, h}$ defines difference fold $\Delta_{\tau, h} = I - S_{\tau, h}$ and positive residual $C_{\tau, h} = \Delta_{\tau, h} p_\tau$, keeping radial coordinate and phase unaveraged.

---

## 2. Universal Laws (Derived With Reasons)

1. **Section Re-Charting as Exact Coboundary, Scaling Carry Cycle & Affine Midy Reflection:**
   - Re-charting $s \mapsto s'(r) = s(r) + n u(r)$ transforms coordinates and carries simultaneously: $\operatorname{vert}_{s'}(x) = \operatorname{vert}_s(x) - u(x \bmod n)$ and $\kappa_{s'}^+(a, b) = \kappa_s^+(a, b) + u(a) + u(b) - u(a + b)$. Fixed-width wrap `-(-2^{w-1}) = -2^{w-1}` reflects omitted negation seam $\kappa_s^-(-2^{w-1}) = +1$; retaining $(w, r)$ makes negation exact across all $\mathbb{Z}$.
   - *Scaling carry cycle:* Iterating $b$-scaling across cycle period $L$ ($b^L \equiv 1 \pmod n$) yields exact winding $b^L r = n(Z_{b, n} r) + r$ (e.g., $10^6 r = 7(142\,857\,r) + r$).
   - *Affine Midy reflection & Rhin-free scope bounds:* On generalized shortcut $(3^e x + q e)/2$ over parity word $w$ of length $L$ with $k$ odd steps ($W = 2^L, M = 3^k, \mu = W - M$), each `10 -> 01` swap changes offset by $2^i 3^h$, capping $C_w \le 2^{L-k}(3^k - 2^k)$ and guaranteeing Rhin-free descent at scope $r \ge 2$ for $1 \le q \le 2^{(r-2)L + k}$. Whenever even order $2m = \operatorname{ord}_d(W)$ satisfies $W^m \equiv -1 \pmod d$, half-period reflection pairs scope offsets $t_r + t_{r+m} = \mu$ and base-$W$ complements $d_r + d_{r+m} = W - 1$ alongside balanced complement tree $C_q + G_q = 2I + (q - 1)(\varepsilon - 1/2)$ ([Universal Transition Connections](../relations/universal_transition_connections_and_relative_offsets.md) §7, [Collatz Affine Transport](../relations/collatz_affine_transport_and_carry_order.md)). *(Reason: $s'(r) + n(w - u(r)) = s(r) + n w$, and $W^m \equiv -1 \pmod d$ reflects $-q C W^{-r} \pmod \mu$ directly onto $\mu - t_r$.)*

2. **Pullback Compatibility, Restricted False Joins & Universal $k$-Pin Bézout Recovery:**
   - Compatible congruence classes $a + K$ and $b + L$ ($a - b = k_0 + \ell_0 \in \gcd(k, \ell)\mathbb{Z}$) share common pullback $x = a - k_0 = b + \ell_0$ modulo $\operatorname{lcm}(k, \ell)\mathbb{Z}$, while domain subsets expose enumerable missing pullback classes ($C_{18} = C_6 \times_{C_3} C_9$ without `{0, 14, 16, 17}` pinpoints false joins `(0,0),(2,5),(4,7),(5,8)`).
   - Over $\mathbb{Q}[X]$ on degree-$< N$ moments, distinct pins $a_1, \dots, a_k$ act by $J_a(P) = (X - a)P$ ($r^{(a)} = (S - a I) m$), surjecting $(P_1, \dots, P_k) \mapsto \sum_j J_{a_j}(P_j)$ onto degree-$\le N$ polynomials ($\operatorname{rank} = N + 1$, $\operatorname{nullity} = (k - 1)N - 1$) and recovering moments rationally via $r^{(a)} - r^{(b)} = (b - a)m$ ([Universal Transition Connections](../relations/universal_transition_connections_and_relative_offsets.md) §3). *(Reason: compatible congruences intersect in $\operatorname{lcm}(k, \ell)\mathbb{Z}$, and distinct factors $(X - a_j)$ generate the unit ideal.)*

3. **Commuting Bilinear Mixed Response vs. Localized Slide-Ramp Seam Jump:**
   - On quotient block totals $Q(t, b) = (b - 1) t \ell + \sum_r c_r \lfloor b r / m \rfloor$, block shift $\mathcal{R}_a : t \mapsto t + a$ and ramp $\mathcal{M}_h : b \mapsto b + m h$ **commute** ($\mathcal{R}_a \mathcal{M}_h - \mathcal{M}_h \mathcal{R}_a = 0$), yielding symmetric bilinear cross-gain $\ell m a h$. By contrast, cyclic phase slide $\mathcal{S}_s : r \mapsto (r - s) \bmod m$ fails commutation with ramp $r \mapsto h r$:
     $$[\mathcal{S}_s, \mathcal{M}_h](r) = h r - h((r - s) \bmod m) = s h - m h\,[r < s],$$
     adding constant interior $+s h$ and localized seam drop $-m h$ on $r < s$, directly determining adjacent differences $S_{a+1} - S_a = \ell - m c_{m - 1 - a}$. *(Reason: $(r - s) \bmod m = r - s + m[r < s]$ shifts by $m$ across zero-wrap crossings.)*

4. **All-Scale Odd-Block Moving-Boundary Telescope & Lossless `4 + 3` Local Packet:**
   - Alternating cell sums $M_{r, s} = \sum_{k=r}^s (-1)^{k-r} a_k$ and $G_{r, s} = \sum_{k=r}^s (-1)^{k-r} D_k$ cancel every internal endpoint $r < m \le s$ to leave purely outer seams:
     $$\partial_x G_{r, s} = -M_{r, s} + c_h\bigl[r\, p_r + (-1)^{s - r}(s + 1)\, p_{s + 1}\bigr].$$
     On every **odd-length block** ($s - r$ even) with positive $p > 0$, outer current $J_{r, s} > 0$ enforces $M_{r, s} = 0 \implies \partial_x G_{r, s} = J_{r, s} > 0$, while 3-lobe packets ($s = r + 2$) preserve a lossless `4 + 3 = 7` carrier splitting `4` substance terms $(a_k, a_{k+1}, a_{k+2}, J_{k, k+2})$ from `3` response terms $(D_k, D_{k+1}, D_{k+2})$. *(Reason: internal interfaces carry $m((-1)^{m-1-r} + (-1)^{m-r}) = 0$.)*

5. **Unbounded Fold Inverse, Heat-Cocycle Exterior Currents & Bijective Orbit-Partition Conservation:**
   - Whenever tail $W_J(u) p_\tau(u + J h) \to 0$, $\Delta_{\tau, h} = I - S_{\tau, h}$ inverts on the unbounded line with zero cutoff via $p_\tau(u) = \sum_{j \ge 0} W_j(u) C_{\tau, h}(u + j h)$ ($W_j(u) = \exp[-j h - \tau(2 j h u + j^2 h^2)]$). Under heat scaling $C_{\tau, h}(v) = e^{\tau v^2} C_{0, h}(v)$, logarithmic scores shift uniformly ($s_j(u) = r_j(u) - 2\tau u$), keeping pairwise score gaps invariant and preserving exterior 2-form currents $\det[[f_i, -f_i'], [f_j, -f_j']] = f_i f_j (r_j - r_i)$ across all exterior powers ($\bigwedge^k \Delta_{\tau, h}$ injective). At divisor-aligned step $h = \frac{1}{2}\ln m$, $C_{0, h}$ isolates terminal modes with indices indivisible by $m$ inverted bijectively via $n = m^j r$ ($m \nmid r$). *(Reason: telescoping partial sums reduce to $p_\tau(u) - W_J(u) p_\tau(u + J h)$, and uniform score shifts cancel in pairwise differences.)*

6. **Formal ODE/PDE Series Transport, Valuation Residues, Discrete Harmonicity, Green Kernels & Causal Volterra Inverses:**
   - *Formal series & residue invariants:* $F(x) = \sum_{k \ge 0} a_k x^{3k+2}/(3k+2)!$ solves $F''' = F F''$ via exact integer recurrence $a_k = \sum_{j=0}^{k-1} \binom{3k-1}{3j+2} a_j a_{k-1-j}$ (`1, 1, 11, 375, 27897, 3817137, ...`); compositional series inverse $G(t, y)$ of $x - t x^r$ ($r \ge 2$) solves exact PDE $\partial_t G = G^r \partial_y G$; and formal Laurent ratio $f'(z)/f(z)$ carries residue $[z^{-1}](f'/f) = m$ equal to zero/pole order ([Complex Residues](../relations/complex_residues_and_harmonic_uncertainty.md) §2, [Functional Operators & Discrete PDEs](../relations/functional_operators_and_discrete_pdes.md) §3).
   - *Grid Cauchy–Riemann, strictly positive path Green kernel & nilpotent Volterra resolvent:* On $\mathbb{Z}^2$, centered Cauchy–Riemann equations imply a zero five-point Laplacian at spacing two. The field $u=(-1)^x$, $v=0$ satisfies those equations while its unit-step Laplacian is $-4u$. On an $N$-segment path, $(L_{\mathrm{int}})_{ij} = 2\delta_{ij} - \delta_{|i-j|, 1}$ has strictly positive inverse kernel $G_{ij} = \min(i, j)(N - \max(i, j))/N > 0$ enforcing the boundary maximum principle, while strictly lower-triangular $n \times n$ causal operators $K$ ($K^n = 0$) invert finitely as $(I - \lambda K)^{-1} = \sum_{k=0}^{n-1} \lambda^k K^k$ for all $\lambda \in \mathbb{Q}$ (unlike singular non-causal $I - \frac{1}{n} J$; [Functional Operators & Discrete PDEs](../relations/functional_operators_and_discrete_pdes.md) §§1–3). *(Reason: $f(z) = z^m h(z)$ separates valuation pole $m z^{-1}$, $L_{\mathrm{int}} G = I$ holds on piecewise-linear hats, and $K^n = 0$ truncates Neumann series finitely.)*

---

## 3. Structural Obstructions & Impossibility Laws

1. **Zero Vertical Displacement Is Chart Membership, Not Intrinsic Zero:** Observing $w = 0$ certifies solely $x \in \operatorname{im}(s)$ in the current section; re-charting shifts $w$ by $-u(r)$ without moving $x$.
2. **Discarded Winding Breaks Overflow Recovery:** Dropping $\kappa_s^+$ reduces integer addition to lossy modular wrap whenever carries cross modulus seams.
3. **Bilinear Mixed Response Is Zero Commutator:** Confusing commuting gain $\ell m a h$ of $(\mathcal{R}_a, \mathcal{M}_h)$ with a non-commuting commutator misattributes interior shifts vs. localized seam jumps $[\mathcal{S}_s, \mathcal{M}_h]$.
4. **Even-Length Blocks Lose Sign-Guaranteed Outward Current:** When $s - r$ is odd, outer endpoints $r p_r$ and $(s + 1) p_{s + 1}$ appear with opposite signs permitting cancellation.
5. **Divisor-Only Pullbacks Hide Subset Holes:** Congruence compatibility modulo $\gcd(k, \ell)$ never guarantees membership inside restricted subsets without tracking explicit coset images.

---

## 4. Canonical Minimal Realizations & Exact Witnesses

- **Sectioned `142857` Carry Cycle & `C_18` Pullback:** At $(b, n) = (10, 7)$, iterating `scale(10)` six times yields $10^6 r = 7(142\,857\, r) + r$; restricting $C_{18} = C_6 \times_{C_3} C_9$ away from `{0, 14, 16, 17}` exposes exact false-join pairs `(0,0),(2,5),(4,7),(5,8)`.
- **Commuting Square vs. Slide-Ramp Jump:** At $(m, b, t, a, h) = (7, 10, 2, 3, 2)$ on `{1,2,4,4,5}`, both orderings produce gain `517` (`commutator == 0`, mixed term `210`), while $(m, s, h) = (7, 3, 2)$ gives $[\mathcal{S}_3, \mathcal{M}_2](r) = (-8,-8,-8,6,6,6,6)$ jumping by $-mh = -14$ across $r < 3$.
- **Exact Odd-Block Telescope:** On $k = 0, 1, 2$ with $E_k = (k+1)p_{k+1} + k p_k$, $E_0 - E_1 + E_2 = 3 p_3$ cancels interior seams $p_1, p_2$ identically.

---

## 5. Applied Operational Procedures (How to Use Face VI)

1. **Execute Zero-Wrap Sectioned Arithmetic:** Map $D_s(x) = (w_x, r_x)$, retain exact $\kappa_s$ on every addition, negation, and scaling step, and translate sections via $u(r)$ without losing $x$.
2. **Invert Block-Shift & Multiplier-Ramp Totals:** Extract count $\ell$, position sum $S(t)$, and mixed response $\ell m a h = Q(t+a, b+mh) - Q(t+a, b) - Q(t, b+mh) + Q(t, b)$ cleanly.
3. **Recover Multiplicities From Slide Seam Jumps:** Invert $c_{m - 1 - a} = (\ell - (S_{a+1} - S_a))/m$ across crossing drops of magnitude $-m$.
4. **Pack Lossless `4 + 3` Boundary Packets:** Store $(a_k, a_{k+1}, a_{k+2}, J_{k, k+2})$ beside $(D_k, D_{k+1}, D_{k+2})$ and verify $\partial_x G_{k, k+2} + M_{k, k+2} = J_{k, k+2}$ prior to aggregation.
5. **Invert Unbounded Shift Folds & Grid Green Kernels:** Sum $p_\tau(u) = \sum_{j \ge 0} W_j(u) C_{\tau, h}(u + j h)$ and solve interior path operators directly using $G_{ij} = \min(i, j)(N - \max(i, j))/N$ and finite Volterra sums $\sum_{k < n} \lambda^k K^k$.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V1, V3)` — 4 Triangles, 8 Links)

Face VI governs the seam where division and modular reduction meet continuous steps: keeping `(value, winding, carry)` together ensures that moving across a modulus boundary never erases how many times the boundary was crossed:

- **$\to$ Core Retraction ([Face I](relational_whole.md) & [Face III](partial_offset_continuum.md)):** Sectioned quotients $(w, r, \kappa_s)$ realize sectioned short exact views (`Face I`) directly on $\mathbb{Z}$, while moving-boundary telescopes and slide-ramp jumps realize finite increments and shifted thresholds (`Face III`) — proving that overflow wrap (`-(-128) = -128`) is a missing carry coordinate rather than an unavoidable arithmetic flaw.
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V1, V3)` of $K_6$, Face VI closes four opposite triangles:
  - **`V0` triangle:** [Face I](relational_whole.md) `(V0, V1)` $\leftrightarrow$ [Face III](partial_offset_continuum.md) `(V0, V3)` — quotient–section–carry triples keep discrete divisions invertible across finite continuum increments;
  - **`V2` triangle:** [Face V](source_substantiation.md) `(V1, V2)` $\leftrightarrow$ [Face VII](toric_phase_interworking.md) `(V2, V3)` — quotient-skip substantiation and self-carry scaling bridge finite decks into coprime toric cycles;
  - **`V4` triangle:** [Face VIII](paired_evidence_and_exclusion.md) `(V1, V4)` $\leftrightarrow$ [Face X](terminal_return_and_continuation.md) `(V3, V4)` — odd-block moving-boundary currents connect finite-block telescopes directly to terminal denominator retention;
  - **`V5` triangle:** [Face XII](cohomology_and_fiber_separation.md) `(V1, V5)` $\leftrightarrow$ [Face XIV](information_and_causal_intervention.md) `(V3, V5)` — section-shift coboundaries $\delta h$ and $k$-pin Bézout recovery separate genuine cohomological obstructions from chart-dependent artifacts.
