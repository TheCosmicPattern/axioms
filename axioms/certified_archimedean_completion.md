# Face XIII — Certified Archimedean Completion, Transcendental Enclosures & Truncation-Boundary Separation

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V2, V5)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Occupying edge `(V2, V5)` of the symmetric $K_6$ 15-face axiom geometry, this face bridges discrete/rational finite stages to continuous limits **without floating-point approximation**, replacing uncertified hardware rounding with **exact rational endpoint intervals (`CertifiedInterval`)**, **alternating-series and range-reduced remainder bounds (`CertifiedCompletionEngine`)**, and **explicit ambiguity detection whenever a truncation residual crosses a decision threshold**.
>
> **Misunderstanding Addressed**: Bridging discrete carriers (`V2`) to Archimedean completion (`V5`), this edge refutes hardware-float and naive-truncation illusions (`M06`, `M15`): that partial sum `101/100 > 1` proves positivity when remainder `1/10` makes `[91/100, 111/100]` straddle `1`, that 64-bit floats resolve sub-nanosecond Julian splits, and that open intervals `(0, 1]` satisfy finite-intersection compactness.

---

## 1. Primitive Axioms

- **Axiom XIII.1 (Typed Rational Endpoint Interval):** Every incomplete or non-rational real quantity is represented over $\mathbb{Q}$ strictly by a validated interval
  $$I = \langle \ell, u,\; c_\ell,\; c_u \rangle \in \mathbb{Q}^2 \times \{\mathrm{T}, \mathrm{F}\}^2, \qquad \ell \le u,\quad (\ell = u \implies c_\ell \land c_u),$$
  retaining endpoint closure flags, width $u - \ell \in \mathbb{Q}_{\ge 0}$, midpoint $(\ell + u)/2 \in \mathbb{Q}$, and four-valued sign classification (`ZERO`, `POSITIVE`, `NEGATIVE`, `AMBIGUOUS`). Collapsing $I$ to a bare point estimate erases uncertainty provenance.
- **Axiom XIII.2 (Exact interval arithmetic):** Addition, subtraction, negation and multiplication enclose the result for every admitted choice of operands. Bisection covers the original interval. Division requires every denominator to be nonzero. If denominators can approach zero, the quotient has a finite enclosure exactly when the numerator is the singleton zero.
- **Axiom XIII.3 (Comparison with a threshold):** For a partial sum $S$ and a proved tail bound $R\ge0$, the enclosure certifies a strict comparison with $\theta$ exactly when $S-R>\theta$ or $S+R<\theta$. When $S=\theta$ and $R=0$, it certifies equality. In every other case containing $\theta$, at least two signs are possible in the enclosure.

---

## 2. Universal Laws (Derived With Reasons)

1. **Rational Square-Root Bisection Monotonicity & Exact Enclosure:**
   - For rational $r \in \mathbb{Q}_{\ge 0}$ and step count $n \ge 0$, bisection starting on $[0, \max(1, r)]$ halves width each iteration to exact bracket width $\max(1, r)/2^n$ enclosing $\sqrt{r}$. *(Reason: testing rational midpoint $m^2 \le r \le u^2$ preserves bracket containment across $\mathbb{Q}_{\ge 0}$ without irrational arithmetic.)*
2. **Alternating Machin Enclosure of $\pi$:**
   - Using $\pi = 16 \arctan(1/5) - 4 \arctan(1/239)$, consecutive partial sums $S_n, S_{n+1}$ of each decreasing alternating arctangent series bracket $\arctan(1/k)$ over $\mathbb{Q}$, yielding verified rational intervals enclosing $\pi$ for any truncation order $n \ge 2$. *(Reason: Leibniz alternating bounds bracket every true tail strictly between $S_n$ and $S_{n+1}$.)*
3. **Dyadic Scaling & Remainder Enclosure for $\exp(x)$ and $\ln(1 + u)$:**
   - Scaling $r = x / 2^k$ into $|r| \le 1/2$, bounding $\exp(r)$ via rational remainder ($2 |r|^n / n!$ on $r > 0$, alternating bounds on $r < 0$), and squaring $k$ times certifies $\exp(x)$ arbitrarily far; range-reducing positive $v = 2^k m$ ($m \in [1, 2)$, $y = (m - 1)/(m + 1) \in [0, 1/3)$) gives rapidly convergent rational intervals for $\ln(v)/\ln(2)$. *(Reason: range reduction enforces $|y|^2 < 1/9$ so geometric remainders shrink geometrically away from $0 \in J$.)*
4. **Refinement-Compatible Archimedean Audit:**
   - `certified_strict` is true for `POSITIVE` and `NEGATIVE`. It is false for both `ZERO` and `AMBIGUOUS`. The difference matters at an endpoint: $[1,1]$ proves equality with 1, while $[1,2]$ permits equality and a rise. The latter still excludes every value below 1.
5. **Honda Formal-Group $p$-adic Valuation Equality, Vertical Taylor Radius & Compact-FIP Closure Guard:**
   - *Honda height-$h$ $p$-adic slope:* For formal group height $h \ge 1$ ($l_h(X) = X + \sum_{j \ge 1} X^{p^{hj}}/p^j$, $U_h(z) = l_h^{-1}(z) = \sum u_a z^a$, $q = p^h - 1$), divided-power integers $c_a = a!\, u_a$ vanish off $a = 1 + m q$, retain full base-$p$ digit sum $s_p(m p^h) = s_p(m)$, and satisfy exact valuation equality $v_p(c_{1 + mq}) = m \frac{p^h - p}{p - 1}$ modulo $p^{p^h - 1}$.
   - *Vertical Taylor radius & Compact-FIP guard:* Simultaneously, $(-\zeta'/\zeta - (s-1)^{-1})/(s(s-1))$ exhibits regular limit at $s = 1$, simple pole $\log(2\pi)$ at $s = 0$, and vertical radius $(\sigma - \beta_*)^{-1}$, while finite-intersection closure certifies global witness existence strictly when ambient carrier $B$ is compact and slices $A_i$ are relatively closed in $B$ ([Universal Transition Connections](../relations/universal_transition_connections_and_relative_offsets.md) §9). *(Reason: $j = 1$ Lagrange terms dominate every $j \ge 2$ partition ultrametrically by at least $p^h - 1 \ge 1$, while compactness forbids limit escape points such as $0 \notin (0, 1]$.)*

---

## 3. Structural Obstructions & Impossibility Laws

1. **Naive Truncation Fabrication Across Unbounded Series:** Asserting $\sum_{j=0}^N a_j > \theta$ prior to proving remainder bound $R < |S_N - \theta|$ fabricates strict separations (`archimedean_truncation_audit(101/100, 1/10, 1)` returns `AMBIGUOUS` with `truncation_misleads = True`).
2. **Division near zero:** With $J=(0,1]$, $1/y$ takes every positive integer value at $y=1/n$, whereas $0/y=0$ throughout. The first quotient exceeds any finite upper bound. Closing the endpoint to form $[0,1]$ admits division by zero, so even a zero numerator fails the requirement that every combination be defined. The implementation preserves its `ZeroDivisionError` interface and identifies which condition failed.
3. **Range-Reduction Scope Guard (`|u| > 1/2`):** Evaluating $\ln(1 + u)$ / $\exp(u)$ remainder formulas outside $|u| \le 1/2$ breaks convergence guarantees (`exp_and_log_bracket` enforces domain bounds explicitly).

---

## 4. Canonical Minimal Realizations & Exact Witnesses

- **`sqrt_2` & `pi` Rational Interval Witnesses (`python3 -B -m pure_relations --audit-interval`):**
  - `CertifiedCompletionEngine.sqrt_bracket(2, steps=20)`: rational bracket of width $2^{-19}$ strictly enclosing $\sqrt{2}$;
  - `CertifiedCompletionEngine.pi_machin_bracket(terms=8)`: rational enclosure inside `(314159/100000, 314160/100000)` with zero floats;
  - `CertifiedCompletionEngine.log2_bracket(8)`: encloses `3` identically.
- **Truncated Ambiguity vs. Certified Separation Twin:**
  - *Failing twin:* `(101/100, 1/10, 1)` brackets `[91/100, 111/100]` (`truncation_misleads = True`, `certified_strict = False`).
  - *Certified twin:* shrinking remainder to `1/200` brackets `[201/200, 203/200]` (`separation_status = "POSITIVE"`, `certified_strict = True`).
- **One-Sided Precision Bound Interlock (`Face I`):** Every bracket $u - \ell > 0$ projects directly onto one-sided `Whole` bounds `AtLeast(lo)` and `AtMost(hi)`.

---

## 5. Applied Operational Procedures (How to Use Face XIII)

1. **Certify Real Constants Without Floats:** Invoke `sqrt_bracket`, `pi_machin_bracket`, `exp_and_log_bracket`, or `log2_bracket` over $\mathbb{Q}$ and inspect `.lo`, `.hi`, and `.width`.
2. **Audit Series Threshold Inequalities:** Run `archimedean_truncation_audit(S, R, threshold)`; accept strict sign claims iff `certified_strict == True`.
3. **Propagate Exact Interval Bounds:** Compose expressions directly over `CertifiedInterval` operands so zero-straddling denominators trigger exact ambiguity guards automatically.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V2, V5)` — 4 Triangles, 8 Links)

Face XIII guards the seam between exact finite computation and continuous limits: it ensures that a truncated partial sum never masquerades as a proved inequality when its tail still crosses the threshold, and that open intervals never masquerade as compact witness spaces:

- **$\to$ Discrete Refinement & Continuum Bridging ([Face II](discrete_incidence.md), [Face III](partial_offset_continuum.md), [Face XI](refinement_holonomy_and_torsion.md)):** Dyadic rational bisection lifts [Face II](discrete_incidence.md) bit trees cleanly into [Face III](partial_offset_continuum.md) continuum limits and [Face XI](refinement_holonomy_and_torsion.md) refinement holonomy without hardware float truncation.
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V2, V5)` of $K_6$, Face XIII closes four opposite triangles:
  - **`V0` triangle:** [Face II](discrete_incidence.md) `(V0, V2)` $\leftrightarrow$ [Face XI](refinement_holonomy_and_torsion.md) `(V0, V5)` — dyadic refinement and scale-transported cocycles bridge discrete bits into certified Archimedean limits;
  - **`V1` triangle:** [Face V](source_substantiation.md) `(V1, V2)` $\leftrightarrow$ [Face XII](cohomology_and_fiber_separation.md) `(V1, V5)` — source-emitted packets and Sturm remainder chains separate exact algebraic roots from numerical approximation;
  - **`V3` triangle:** [Face VII](toric_phase_interworking.md) `(V2, V3)` $\leftrightarrow$ [Face XIV](information_and_causal_intervention.md) `(V3, V5)` — interval-certified $\log_2$ brackets supply float-free Shannon mutual information and Data Processing bounds;
  - **`V4` triangle:** [Face IX](chiral_orientation_and_horizon.md) `(V2, V4)` $\leftrightarrow$ [Face XV](typed_categories_and_functoriality.md) `(V4, V5)` — signed orientation boundaries and diagonal separation keep computable approximations distinct from uncertified limit claims.
