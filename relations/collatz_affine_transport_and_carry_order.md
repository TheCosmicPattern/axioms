# Collatz Affine Shortcut Transport, Carry Matrices & Pure-Order Uniqueness

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Relational Whole`](../axioms/relational_whole.md) · [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) · [`Terminal Return`](../axioms/terminal_return_and_continuation.md) · [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) · Terminology: [Arithmetic Dynamics, Semigroups & Carries](../terminology/GLOSSARY.md) (`TR03`, `TR18`, `TR28`, `TR194`) · Companion Engine: `PureOrderCarryBounceAndWalshEngine`, `CollatzCarryMatrixEngine`, `CollatzAffineTransportEngine`, `UniversalTransitionBridgeEngine` (`--audit-pure-order`, `--audit-walsh-carry`, `--audit-collatz-matrix`, `--audit-collatz-transport`, `--audit-universal-transitions`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Shortcut dynamics under $T_{3,1}(x) = (3x + 1)/2$ (odd $x$) and $x / 2$ (even $x$) expose why representation choices and local projections must never be mistaken for the underlying relation. Radix digit sums collapse exponentially many integers into tiny buckets while pure-order inversions stay 1-to-1; symmetric midpoint reflections fail where endpoint complements lock identically; and finite bounded-scope checks (`k <= 500`) remain strictly separated from unproved global infinite convergence (tracked in [`Open Frontiers`](../atlas/OPEN_FRONTIERS.md)).

## 1. Carrier-Free Pure-Order Uniqueness, Endpoint Equivariance & Width-Wall Transfer

**Generating Core Faces**: [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Residual Closure`](../axioms/residual_closure.md) (`Face IV`, Safeguards 17–18), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`).

1. **Pure-Order 1-to-1 Inversion Uniqueness vs. Radix Carrier Collapse:** On the first `128` odd integers $x \in \{1, 3, \dots, 255\}$, binary bit-weight $s_2(x)$ collapses `128` distinct numbers onto just **`8`** classes, ternary digit sum $s_3(x)$ onto **`5`** classes, and their joint pair $(s_2(x), s_3(x))$ onto **`27`** classes — an explicit example of **carrier bias**. In contrast, the pure-order downward inversion count $\operatorname{Inv}_f^{\mathrm{down}}(x) = |\{y > x : f(y) < f(x)\}|$ and order rank $\operatorname{rank}_f(x) = |\{y \ge 1 : f(y) < f(x)\}|$ of $f_{3,1}$ are **strictly 1-to-1 on every odd integer** with closed exact identities:
   $$\operatorname{Inv}_{f_{3,1}}^{\mathrm{down}}(x) = \begin{cases} x & x\text{ odd}, \\ 0 & x\text{ even}, \end{cases} \qquad \operatorname{rank}_{f_{3,1}}(x) = 2x - 1 \quad (x\text{ odd}), \qquad \sum_{x=1}^{2N} \operatorname{Inv}_{f_{3,1}}^{\mathrm{down}}(x) = N^2.$$
   Every rival affine rule breaks $\sum_{x=1}^{2N} \operatorname{Inv}^{\mathrm{down}}(x) = N^2$ immediately ($f_{3,-1}$ gives $N^2 - N$, $f_{3,+5}$ gives $N^2 + 2N$, $f_{5,+1}$ gives $2N^2$, and every odd $q \ge 3$ excludes `1` from odd image).
2. **No Forced Midpoint Symmetrization & Zero-Constant Two's-Complement Transfer:** For shifted involution $\iota_c(x) = c - x$ on $f_{3,q}$, the odd and even equivariance defects multiply to $\varepsilon_{\mathrm{odd}}(c)\,\varepsilon_{\mathrm{even}}(c) = c(q - c)/4$, vanishing **if and only if** $c \in \{0, q\}$ — never at the forced midpoint $c = q/2$ (`defect_product = q^2/16 != 0`). Using width-wall negation $\mathrm{Comp}(x) = -1 - x$ (`~x`) and Euclidean binary quotient $(q_2, r_2) = \operatorname{divmod}(x, 2)$, defining $h(x) = q_2$ for even $x$ ($r_2 = 0$) and $h(x) = \lfloor \mathrm{Comp}(x) / 2 \rfloor$ for odd $x$ ($r_2 = 1$) gives
   $$T_{3,1}(x) = x - h(x) = q_2 + r_2(x + 1), \qquad 3\,\mathrm{Comp}(x) + q = \mathrm{Comp}(3x + q) + 2(q - 1),$$
   deriving $(3x + 1)/2$ with zero external constants and closing exact width-wall commutation uniquely at $q = 1$.

- **Reason:** For odd $x$, even $y > x$ satisfies $y/2 < (3x + 1)/2 \iff x < y \le 3x$, spanning exactly $x$ even integers whose sum over $x = 1, 3, \dots, 2N-1$ equals $N^2$; for odd $x = 2q_2 + 1$, $\lfloor (-1 - x)/2 \rfloor = -q_2 - 1$, yielding $x - (-q_2 - 1) = 3q_2 + 2 = (3x + 1)/2$.
- **Space Bridged:** Bridges carrier-dependent radix digit sums (which collapse `128` odd integers onto `8` or `5` buckets) and carrier-free pure-order inversions alongside zero-constant two's-complement endpoint equivariance.
- **Failing Twin:** Substitutions $f_{3,-1}$, $f_{3,+5}$, or $f_{5,+1}$ alter $N^2$ immediately ($N^2 - N$, $N^2 + 2N$, $2N^2$), reflecting $3x + 3$ at midpoint $c = 3/2$ leaves defect product `9/16 != 0`, and replacing $q = 1$ with $q = 3$ or $q = 5$ breaks width-wall commutation by constant residuals $+4$ and $+8$.

---

## 2. Dual-Base `(2, 3)` Carry-Bounce Moments, Binary-Character Spectrum & All-$a$ Run-Deadness

**Generating Core Faces**: [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`).

1. **Exact All-Length Base-2 & Base-3 Carry-Bounce Moments & Positive Cycle Identity:** Let $d_2(m) = s_2(3m) - s_2(m)$ (base-2 bit-weight bounce) and $d_3(n) = s_3(2n) - s_3(n)$ (base-3 digit-sum bounce). Across all $2^{b-2}$ odd $b$-bit integers ($b \ge 3$), the exact 3-state carry-zone transfer matrix (eigenvalues `{2, 1, -1}`) yields
   $$\mathbb{E}_b[d_2] = \frac{2}{3} + \frac{(-1)^{b-1}}{3 \cdot 2^{b-3}}, \qquad \operatorname{Var}_b[d_2] = \frac{b}{3} - \frac{(-1)^b}{9 \cdot 2^{b-3}} - \frac{1}{9 \cdot 2^{2b-6}}$$
   (with exact zero constant offset in $\operatorname{Var}_b[d_2] - b/3$); across all $2 \cdot 3^{t-1}$ $t$-trit integers ($t \ge 1$), $\mathbb{E}_t[d_3] = 1/2$ and $\operatorname{Var}_t[d_3] = \frac{2t}{3} - \frac{5}{12}$. Along every positive cycle of length $L$ under $T_{3,1}$, summing $d_2(x)$ on odd steps plus $d_3(T(x))$ across all cycle states equals $L$ identically (unit cycle `{1 -> 2 -> 1}`: $d_2(1) + d_3(2) + d_3(1) = 1 + 0 + 1 = 2 = L$).
2. **Closed-Form Binary-Character Transform & Zero-Mass Torque Sum:** For parity words $w \in \{0, 1\}^L$ with weight $k = \mathrm{wt}(w)$, $W = 2^L$, $M = 3^k$, slope $\mu(w) = W - M$, and affine carry $C(w) = \sum_{j=0}^{L-1} w_j 2^j 3^{\sum_{i > j} w_i}$, summing across all $2^L$ words gives exact zero net slope mass and strictly positive carry torque (`C_hat(empty) = L * 4^(L-1)`):
   $$\sum_{w \in \{0,1\}^L} \mu(w) = 0, \qquad \widehat{C}(S) = \sum_{w \in \{0,1\}^L} (-1)^{w \cdot S} C(w) = \sum_{j=0}^{L-1} (-1)^{[j \in S]} 4^j \prod_{i=j+1}^{L-1}\bigl(1 + 3(-1)^{[i \in S]}\bigr) \mathbf{1}\bigl[S \cap \{0,\dots,j-1\} = \varnothing\bigr].$$
3. **Signed-Zero Horizon Swap, All-$a$ Disjoint-Complement Run-Deadness & 3-Adic Lifting:** On carry runs, trailing zero runs drain odd steps while width-wall ones blocks $2^r - 1$ drain even runs. Whenever $r \ge b_a := \lceil \log_2(3^a) \rceil$, $3^a(2^r - 1) = (3^a - 1)2^r + ((2^r - 1) - (3^a - 1))$ occupies strictly disjoint high and low bit windows, locking exact binary weight $s_2(3^a(2^r - 1)) = r$ for all $a \ge 1$ and all $r \ge b_a$. Concurrently, solutions to $2^e y' \equiv -1 \pmod{3^a}$ lift uniquely mod $3^{a+1}$ via linear shift $y' \mapsto y' + c\cdot 3^a$ ($c \in \{0, 1, 2\}$), and width-wall complement pairs $T_{3,1}(x) + T_{\mathrm{dual}}(-1 - x) = -1$ globally over $\mathbb{Z}$ ($T_{\mathrm{dual}}(y) = 3y/2$ even, $(y - 1)/2$ odd).

- **Reason:** Around any positive $T_{3,1}$ cycle, base-2 carry absorption and base-3 carry conservation telescope to total halving count $L$; summing $\sum_w 3^{\mathrm{wt}(w)} = (1 + 3)^L = 2^{2L}$ balances $W = 2^L$ across all $2^L$ words; $0 \le 3^a - 1 < 2^r$ keeps shifted high and low bit windows completely disjoint.
- **Space Bridged:** Bridges base-2 and base-3 carry-bounce transfer statistics, Walsh character carry torque $\widehat{C}(S)$, and all-$a$ disjoint-complement bit windows across coupled `(2, 3)` arithmetic.
- **Failing Twin:** On the $3x + 5$ cycle `{1 -> 4 -> 2 -> 1}` of length `3`, bounce sums equal $4 \neq 3$; taking trailing ones block length $r < \lceil \log_2(3^a) \rceil$ causes high and low bit blocks in $3^a(2^r - 1)$ to overlap and break $s_2 = r$.

---

## 3. Finite Carry-Matrix Determinants, Adjugate Weight Law & Rational Cycles

**Generating Core Faces**: [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).

1. **Exact Carry Matrix Determinant & Adjugate Offset Recovery:** For any binary parity word $r = (r_0, \dots, r_{m-1}) \in \{0, 1\}^m$ ($k = \sum r_i$, $\mu = 2^m - 3^k$), let $P$ be the cyclic upward shift $(P x)_i = x_{(i+1)\bmod m}$ and define the linear carry matrix $A_r = 2 P - \operatorname{diag}(3^{r_0}, \dots, 3^{r_{m-1}})$. Then uniformly across all words:
   $$\det(A_r) = (-1)^{m-1}(2^m - 3^k), \qquad w^T A_r = \mu\, e_0^T \implies w^T r = C(r), \qquad x_0 = \frac{C(r)}{\mu} \in \mathbb{Q}.$$
2. **Cyclotomic Block-Swap Invariance & Modulo-$\mu$ Unscrambling:** Adjacent cyclic concatenation preserves determinants identically ($\det A_{ab} = \det A_{ba}$) because $\mu$ depends solely on word length $m$ and weight $k$, while modulo odd $\mu > 1$ the residue map $T_\mu(2^{m-s} \bmod \mu)$ tracks parity unscrambling. A rational periodic point $x_0 = C(r)/\mu$ forms a genuine **integer** cycle iff $\mu \mid C(r)$.

- **Reason:** Expanding $\det(2P - D_r)$ over all permutations keeps solely the main diagonal product $-\prod 3^{r_i} = (-1)^m 3^k$ and the full cyclic shift $(-1)^{m-1} 2^m$; left-multiplying the cycle system $A_r x = r$ by the first row $w^T$ of $\operatorname{adj}(A_r)$ isolates $x_0 = w^T r / \mu = C(r)/\mu$.
- **Space Bridged:** Bridges cyclic parity words $r \in \{0, 1\}^m$ and rational vs. integer periodic points by isolating the exact integrality divider $\mu \mid C(r)$ through $\det(A_r) = (-1)^{m-1}(2^m - 3^k)$.
- **Failing Twin:** On $r = (1, 0, 0, 1, 0)$ ($m = 5, k = 2, \mu = 23$), $\det(A_r) = 23$ and $w^T r = C(r) = 11$ ($w = (3, 6, 12, 8, 16)$) hold identically, yet $x_0 = 11/23 \in \mathbb{Q} \setminus \mathbb{Z}$ is a genuine $5$-cycle over $\mathbb{Q}$ (`11/23 -> 28/23 -> 14/23 -> 7/23 -> 22/23 -> 11/23`) that fails integer membership in $\mathbb{Z}$.

---

## 4. Single Affine Equation, Three-Rulers Conservation & Two-Semigroup Separation

**Generating Core Faces**: [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`), [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md) (`Face IX`), [`Terminal Return`](../axioms/terminal_return_and_continuation.md) (`Face X`).

1. **Canonical Coupled Realizations & Rational Denominator Binding:** Every nonzero shortcut word $w \in \{0, 1\}^L$ obeys $W T^L(x) = M x + C$ ($W = 2^L$, $M = 3^k$) with unique canonical positive integers $u = (-C M^{-1}) \bmod W \in (0, W)$ and $v = (M u + C)/W \in (0, M)$, generating the full positive fiber $x = u + t W \mapsto T^L(x) = v + t M$ ($t \in \mathbb{Z}_{\ge 0}$) and paired negative realizations $(u - W, v - M)$. Every nonzero word fixes rational point $r_w = C / \mu$ with reduced denominator $d = |\mu| / \gcd(C, |\mu|)$ coprime to `6` (integer cycle iff $d = 1$; realized by $3x + q$ whenever $d \mid q$: e.g., `w = 11110111000` has $W = 2048, M = 2187, \mu = -139, C = 2363$ giving negative $q = 1$ cycle $x = -17$; `w = 1100` gives $5/7$ and $q = 7$ cycle on `5`), while repeated iterates $w^r$ keep nonintegral $d > 1$ bounded away from integer congruences via $d u_r = a + h_r W_r$ ($1 \le h_r \le d - 1$).
2. **Three-Rulers Identity, Horizon-Bit Selector & Sign vs. Complement Involution:** Writing signed displacement $\Delta = u - v$ alongside negative displacement $\Delta_- = (v - M) - (u - W) = \mu - \Delta$, every word obeys **Three-Rulers conservation**, the **horizon-bit alias selector** $\delta = ((C + M u) \gg L) \mathbin{\&} 1 = v \bmod 2$, and exact three-word bitwise XOR balance:
   $$C = W v - M u = \mu u - W \Delta = \mu v - M \Delta, \qquad \Delta + \Delta_- = \mu, \qquad \mathrm{bit}_j(u) \oplus w_j \oplus \delta_j = 0 \quad (0 \le j < L),$$
   with $2\mu \mid (M \Delta - (\mu\delta - C))$. Separately, sign negation $S(x) = -x$ conjugates $T_{3,1}$ to $T_{3,-1}$ ($S T_{3,1} S = T_{3,-1}$), whereas width-wall complement $J(x) = -1 - x$ swaps even/odd branches via $T_{\mathrm{dual}}$.
3. **Two-Semigroup Separation ($\langle W, M \rangle$ Placement vs. $\langle M, \mu \rangle$ Descent):** Across every nonzero word, canonical placement forces $C \notin \langle W, M \rangle$ (integers $a W + b M$ with $a, b \in \mathbb{Z}_{\ge 0}$); whereas for every contracting word ($\mu = W - M > 0$), positive canonical descent holds **if and only if** $C \notin \langle M, \mu \rangle$ ($\Delta > 0 \iff C \notin \langle M, \mu \rangle$).

- **Reason:** Because $C = \mu u - W \Delta = \mu v - M \Delta$, writing $u \in (0, W)$ forces $C$ outside $\langle W, M \rangle$, while $\Delta \le 0$ ($u \le v$) turns $C = \mu v + M(-\Delta)$ directly into a non-negative combination of $M$ and $\mu$, proving $\Delta > 0 \iff C \notin \langle M, \mu \rangle$.
- **Space Bridged:** Bridges canonical positive/negative affine realizations, Three-Rulers displacement conservation, and the two numerical semigroups $\langle W, M \rangle$ (placement) vs. $\langle M, \mu \rangle$ (strict descent).
- **Failing Twin:** Confusing $\langle W, M \rangle$ placement membership with $\langle M, \mu \rangle$ descent membership misclassifies `'10'` (`W = 4, M = 3, mu = 1, C = 1`), where $1 \notin \langle 4, 3 \rangle$ (valid positive start $u = 1$) while $1 \in \langle 3, 1 \rangle$ (zero descent $\Delta = u - v = 1 - 1 = 0$); calling complement $J(x) = -1 - x$ an unchanged sign reversal $S(x) = -x$ mixes two incompatible branch rules.

---

## 5. Exact Offset Valuation Decoder & Bounded First-Crossing Locus (`k <= 500`)

**Generating Core Faces**: [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`), [`Terminal Return`](../axioms/terminal_return_and_continuation.md) (`Face X`).

1. **Exact 2-Adic Offset Valuation Decoder:** Fixing length $L$ and odd count $k$, every offset $C = \sum_{i=1}^k 2^{j_i} 3^{k - i}$ ($0 \le j_1 < \dots < j_k < L$) decodes uniquely back into its parity word $w$ by pure $2$-adic valuation peeling: initialize $R_1 = C$, extract $j_i = \nu_2(R_i)$, step $R_{i+1} = R_i - 2^{j_i} 3^{k - i}$, and accept iff indices strictly increase inside $[0, L - 1]$ with $R_{k+1} = 0$.
2. **Sharp First-Crossing Characterization & Generalized Odds Bounds:** A contracting word ($W > M$) is a **first coefficient crossing** (meaning $2^\ell \le 3^{k_\ell}$ on every proper prefix $\ell < L$) **if and only if** $L = \lfloor \log_2(3^k) \rfloor + 1 = \operatorname{bitlength}(3^k)$ and every odd index satisfies $j_i \le h_i := \operatorname{bitlength}(3^{i-1}) - 1$ ($1 \le i \le k$). This forces exact sharp extrema
   $$C_{\min}(k) = 3^k - 2^k, \qquad C_{\max}(k) = \sum_{i=1}^k 2^{h_i} 3^{k-i}, \qquad -\frac{k}{3} < \Delta < \mu,$$
   extending to general maps $T_a(x) = (ax + 1)/2$ ($a \ge 3$ odd) with $C_{\min}(a, k) = (a^k - 2^k)/(a - 2)$.
3. **Bounded-Endpoint First-Crossing Locus Verification (`1 <= k <= 500`, `5,338,123` Candidates):** Setting $v = u + d$ ($d \ge 0$), any nontrivial canonical non-descent ($u \le v < W$) on a first-crossing word must satisfy exact paired affine bounds
   $$0 \le d \le \left\lfloor \frac{C_{\max}}{W} \right\rfloor, \qquad \max\!\left(1,\; \left\lceil \frac{C_{\min} - W d}{\mu} \right\rceil\right) \le u \le \min\!\left(W - 1,\; M - 1 - d,\; \left\lfloor \frac{C_{\max} - W d}{\mu} \right\rfloor\right) \;\; (u \text{ odd}),$$
   and pass the 2-adic valuation decoder `j_i <= h_i`. Exact integer exhaustion over **`1 <= k <= 500`** (`L <= 793`) tests all **`5,338,123`** arithmetic candidate pairs (peak single-$k$ candidate count `(306, 485, 1343865, 0)`) and finds **zero nontrivial non-descents** (sole accepted unit: `'10'` at `(1, 2, 1, 1, 1)`), matching exhaustive word enumeration through `L <= 25` (`81,118` first-crossing words, minimum positive margin `1` at `'11101100'`, $u = 39, v = 38$).

- **Reason:** Because $3^{k-i}$ is odd, $\nu_2(R_i) = j_i$ peels the lowest active odd-step bit position uniquely without searching all $2^L$ words; first-crossing prefix bounds $2^{j_i + 1} \le 3^{i-1}$ tighten $j_i \le h_i$, locking valid $(u, d)$ into narrow exact integer slices per $k$.
- **Space Bridged:** Bridges exponential parity-word enumeration ($2^L$) and sparse 2-adic offset decoding over bounded first-crossing slices (`1 <= k <= 500`) while keeping finite exhaustion strictly separate from unproved all-$k$ closure.
- **Failing Twin:** Extrapolating finite $1 \le k \le 500$ emptiness beyond $k > 500$ without proving all-$k$ exclusion ($\mathcal{L}_k \cap \mathcal{B}_k = \{1\}$) and universal crossing coverage treats a bounded exhaustion as an infinite theorem (explicitly tracked in [`Open Frontiers`](../atlas/OPEN_FRONTIERS.md)).

---

## 6. All-Splits Seam, Extended Coset Weights, Rhin-Free Scope & Single-Method Walls

**Generating Core Faces**: [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`), [`Terminal Return`](../axioms/terminal_return_and_continuation.md) (`Face X`), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).

1. **All-Splits Concatenation Seam, Adjacent Exchange & Survivor Bounds:** Splitting $w = a b$ obeys $W_w = W_a W_b$, $M_w = M_a M_b$, $C_w = M_b C_a + W_a C_b$, internal handoff compatibility $v_a + M_a \eta = u_b + W_b \xi$, and signed displacement conservation
   $$\Delta_w = \Delta_a + \Delta_b + \mu_a \eta + \mu_b \xi,$$
   where signed $\mu_a, \mu_b$ are mandatory whenever prefixes/suffixes fail monotonicity. Shifting odd index $j \to j + 1$ shifts $C$ by $2^j 3^{k-i}$ plus modular wrap indicators ($\alpha, \beta \in \{0, 1\}$), connecting finite first-crossing words under adjacent exchanges, while finite-horizon positive survivors form shrinking arithmetic progressions $S_w = \{u_w + t W_w : 2 \le u_w + t W_w \le \min_{\mu_j > 0} \lfloor C_j/\mu_j \rfloor\}$.
2. **Extended Hamming $N = 2^r$ Weight Sums:** With weight base $t = 3$ and signed parity gap $K = (-8)^{N/2}$, exact extended $[N, N/2, 4]$ coset weight sums equal $(4^N + 2^N + 2(N-1)K)/(2N)$, $(4^N + 2^N - 2K)/(2N)$, and $(4^N - 2^N)/(2N)$, evaluating at $N = 8$ to **`7,696`**, **`3,600`**, and **`4,080`** (extended with Rhin-free scope-$r$ ceilings $C_w \le 2^{L-k}(3^k - 2^k)$ closing $1 \le q \le 2^{(r-2)L + k}$, Collatz Midy half-period reflection $t_r + t_{r+m} = \mu$, and fair mixed-$C/G$-tree absorption in [Universal Transition Connections & Relative Offsets](universal_transition_connections_and_relative_offsets.md) §7).
3. **Catalogued Single-Method Shortcut Barriers (Why Isolated Invariants Cannot Close Global Convergence):**
   - *Quotient-range exclusion*: $Q_r$ excludes forcing parameters $1 < q \le W/u$ whenever $\Delta \ge 1$;
   - *Modular-congruence avoidance barrier*: for any modulus $N$, selecting $q = 1 + 6 N t \ge \lceil \mu W / C \rceil$ forces $q C \equiv C \pmod N$ everywhere while failing on $r$, refuting pure modular-congruence closure;
   - *10-dimensional Farkas linear-Lyapunov wall*: ten explicit positive post-digit orbits achieve exact rank-`10` transition matrix over $\mathbb{Q}^{10}$ with zero strictly positive linear Lyapunov combination ($\varepsilon^* \le 0$);
   - *Scope-1 vs. Scope-2 separation*: $3x + 11$ exhibits `14` Scope-1 failures yet `0` Scope-2 failures (`Scope-2 != Scope-1`);
   - *Order-fingerprint isomorphism counterexample*: defining $g(n) = n$ ($n \le 2$) and $2n$ ($n \ge 3$) matches every one-step order inversion $I(x) = x[x \text{ odd}]$ bijectively yet satisfies fixed point $g(T_{3,1}(6)) = 6$.

- **Reason:** Signed prefix/suffix carries $\mu_a \eta + \mu_b \xi$ vanish iff $\Delta_a, \Delta_b$ commute without boundary crossings; single linear, congruence, or one-step order projections erase coupled orbit structure exposed by explicit witnesses (`Farkas`, $g(T(6)) = 6$, and scope-2 `w = 0011` failure at $q = 17 > 4$).
- **Space Bridged:** Bridges word concatenation seams, extended Hamming coset weight sums, and five explicit single-method obstruction walls (quotient-range, modular congruence, 10D Farkas, Scope-1 vs. Scope-2, and order-fingerprint).
- **Failing Twin:** Dropping signed $\mu_a, \mu_b$ in $w = a b$ concatenation, extrapolating Scope-2 $q \le 2^k$ descent on `w = 0011` past $q = 17$ ($t_2 = -1 < 0$), or asserting a global linear Lyapunov certificate on $\mathbb{Q}^{10}$ where Farkas proves $\varepsilon^* \le 0$ fails immediately.
