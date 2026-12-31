# Collatz Affine Shortcut Transport, Carry Matrices & Pure-Order Uniqueness

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Relational Whole`](../axioms/relational_whole.md) · [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) · [`Terminal Return`](../axioms/terminal_return_and_continuation.md) · [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) · Terminology: [Arithmetic Dynamics, Semigroups & Carries](../terminology/GLOSSARY.md) (`TR03`, `TR18`, `TR28`, `TR194`) · Companion Engine: `PureOrderCarryBounceAndWalshEngine`, `CollatzCarryMatrixEngine`, `CollatzAffineTransportEngine`, `UniversalTransitionBridgeEngine` (`--audit-pure-order`, `--audit-walsh-carry`, `--audit-collatz-matrix`, `--audit-collatz-transport`, `--audit-universal-transitions`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Keep a count, a sign, or the ordered steps themselves. What can we infer at the next step? The [order note](https://github.com/TheCosmicPattern/collatz/blob/6df9bda2da7ea46c8c9aad95097fb5a11aca0c18/shipping_pack/D2_CARRIER_BIAS_PROOF_NOTE.md) recovers a rule from comparisons. The first-crossing test below concerns a different question about that rule. [Global convergence remains open](../atlas/OPEN_FRONTIERS.md).

## 1. Carrier-Free Pure-Order Uniqueness, Endpoint Equivariance & Width-Wall Transfer

**Generating Core Faces**: [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Residual Closure`](../axioms/residual_closure.md) (`Face IV`, Safeguards 17–18), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`).

On positive integers take $T_{a,q}(x)=x/2$ on even inputs and $(ax+q)/2$ on odd inputs. Assume $a\ge3$ and $q$ are odd with $a+q\ge2$. For each $x$ count larger inputs whose images are strictly smaller. On even inputs the count is zero. On odd inputs exactly the even numbers $x+1,x+3,\ldots,ax+q-2$ qualify, so the count is $((a-1)x+q-1)/2$. On inputs through $2N$ the counts add to

$$\frac{a-1}{2}N^2+\frac{q-1}{2}N.$$

At $N=1$ the rule $(5,-1)$ ties $(3,1)$. Equality to $N^2$ at **any two distinct positive** $N$ forces $(3,1)$ by dividing through by $N$. At $(3,-1),(3,5),(5,1)$ the totals are $N^2-N,N^2+2N,2N^2$. For $(3,1)$ each positive odd $x$ has count $x$ and $2x-1$ positive inputs in all with smaller image. Compare [the 27 joint digit-sum classes on 128 inputs](../atlas/MISUNDERSTANDINGS.md). The order note proves a stronger uniqueness theorem using individual counts and the even rule alone.

<a id="which-reflections"></a>

**Which reflections survive the next step?** Now work on **all integers**, write $T=T_{3,q}$ and keep $q$ odd. At $-c$ the two affine formulas minus their argument are $c/2$ and $(q-c)/2$. The product $c(q-c)/4$ vanishes exactly when $-c$ is one of the two fixed points $0,-q$. Each uses the correct parity. At $c=q/2$ the product is $q^2/16$, even though that reflection would send integers outside their domain.

For integral $c$, compare $x$ and $c-x$. To commute for one step with $x\mapsto c-x$, their images must still sum to $c$. How many consecutive steps does that last? [The program](../pure_relations/kernel.py) returns `commuting_steps` per supplied integer start, with `None` for an unlimited run in this model.

* **Even $c$.** Both inputs have the same parity. Their images sum to $c/2$ on even inputs, $3c/2+q$ on odd ones. Thus at $c=0$ the run length is $\nu_2(x)$, at $c=-2q$ it is $\nu_2(x+q)$, and at other even $c$ it is zero. Take $\nu_2(0)=\infty$. Each successful step halves the displacement from the even fixed point or multiplies the displacement from the odd fixed point by $3/2$.
* **Odd $c$.** Write $e,o$ for the even and odd members. Agreement means $e+3o+q=2(e+o)$. The sole possible pair is $e=(c+q)/2$, $o=(c-q)/2$, and requires $4\mid c+q$. For a second agreement the pair must return to itself. Either $e/2=e$ or $e/2=o$. These yield precisely the fixed points $\{0,-q\}$ at $c=-q$ and the two-cycle $\{2q,q\}$ at $c=3q$. Both continue forever. Every other agreeing pair fails at the next step.

- **Reason:** Reflection preserves the sum exactly while the same $c$ works for both evolving inputs. No such reflection commutes on every integer.
- **Space Bridged:** For the unhalved map the complement $J(x)=-1-x$ gives $3J(x)+q-J(3x+q)=2(q-1)$, so commutation holds precisely at $q=1$. For $x=2d+r$, $0\le r<2$, use $h=d$ if even and $h=\lfloor J(x)/2\rfloor=-d-1$ if odd. Then $T_{3,1}(x)=x-h=d+r(x+1)$. The dual rule in §2 accounts for the exchanged branches.
- **Failing Twin:** At $q=3,c=3$ the product vanishes but no pair commutes even once. At $c=-3$ the product is nonzero and the two fixed points exchange forever. The unhalved complement differences at $q=3,5$ are 4 and 8. Compare [Q07](../pure_relations/verify.py).

---

## 2. Dual-Base `(2, 3)` Carry-Bounce Moments, Binary-Character Spectrum & All-$a$ Run-Deadness

**Generating Core Faces**: [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`).

1. **Exact All-Length Base-2 & Base-3 Carry-Bounce Moments & Positive Cycle Identity:** Let $d_2(m) = s_2(3m) - s_2(m)$ (base-2 bit-weight bounce) and $d_3(n) = s_3(2n) - s_3(n)$ (base-3 digit-sum bounce). Across all $2^{b-2}$ odd $b$-bit integers ($b \ge 3$), the exact 3-state carry-zone transfer matrix (eigenvalues `{2, 1, -1}`) yields
   $$\mathbb{E}_b[d_2] = \frac{2}{3} + \frac{(-1)^{b-1}}{3 \cdot 2^{b-3}}, \qquad \mathrm{Var}_b[d_2] = \frac{b}{3} - \frac{(-1)^b}{9 \cdot 2^{b-3}} - \frac{1}{9 \cdot 2^{2b-6}}$$
   (with exact zero constant offset in $\mathrm{Var}_b[d_2] - b/3$); across all $2 \cdot 3^{t-1}$ $t$-trit integers ($t \ge 1$), $\mathbb{E}_t[d_3] = 1/2$ and $\mathrm{Var}_t[d_3] = \frac{2t}{3} - \frac{5}{12}$. Along every positive cycle of length $L$ under $T_{3,1}$, summing $d_2(x)$ on odd steps plus $d_3(T(x))$ across all cycle states equals $L$ identically (unit cycle `{1 -> 2 -> 1}`: $d_2(1) + d_3(2) + d_3(1) = 1 + 0 + 1 = 2 = L$).
2. **Closed-Form Binary-Character Transform & Zero-Mass Torque Sum:** For parity words $w \in \{0, 1\}^L$ with weight $k = \mathrm{wt}(w)$, $W = 2^L$, $M = 3^k$, slope $\mu(w) = W - M$, and affine carry $C(w) = \sum_{j=0}^{L-1} w_j 2^j 3^{\sum_{i > j} w_i}$, summing across all $2^L$ words gives exact zero net slope mass and strictly positive carry torque (`C_hat(empty) = L * 4^(L-1)`):
   $$\sum_{w \in \{0,1\}^L} \mu(w) = 0, \qquad \widehat{C}(S) = \sum_{w \in \{0,1\}^L} (-1)^{w \cdot S} C(w) = \sum_{j=0}^{L-1} (-1)^{[j \in S]} 4^j \prod_{i=j+1}^{L-1}\bigl(1 + 3(-1)^{[i \in S]}\bigr) \mathbf{1}\bigl[S \cap \{0,\dots,j-1\} = \varnothing\bigr].$$
3. **Signed-Zero Horizon Swap, All-$a$ Disjoint-Complement Run-Deadness & 3-Adic Lifting:** On carry runs, trailing zero runs drain odd steps while width-wall ones blocks $2^r - 1$ drain even runs. Whenever $r \ge b_a := \lceil \log_2(3^a) \rceil$, $3^a(2^r - 1) = (3^a - 1)2^r + ((2^r - 1) - (3^a - 1))$ occupies strictly disjoint high and low bit windows, locking exact binary weight $s_2(3^a(2^r - 1)) = r$ for all $a \ge 1$ and all $r \ge b_a$. Concurrently, solutions to $2^e y' \equiv -1 \pmod{3^a}$ lift uniquely mod $3^{a+1}$ via linear shift $y' \mapsto y' + c\cdot 3^a$ ($c \in \{0, 1, 2\}$), and width-wall complement pairs $T_{3,1}(x) + T_{\mathrm{dual}}(-1 - x) = -1$ globally over $\mathbb{Z}$ ($T_{\mathrm{dual}}(y) = 3y/2$ even, $(y - 1)/2$ odd).

- **Reason:** Around any positive $T_{3,1}$ cycle, base-2 carry absorption and base-3 carry conservation telescope to total halving count $L$; summing $\sum_w 3^{\mathrm{wt}(w)} = (1 + 3)^L = 2^{2L}$ balances $W = 2^L$ across all $2^L$ words; $0 \le 3^a - 1 < 2^r$ keeps shifted high and low bit windows completely disjoint.
- **Space Bridged:** Bridges base-2 and base-3 carry-bounce transfer statistics, Walsh character carry torque $\widehat{C}(S)$, and all-$a$ disjoint-complement bit windows across coupled `(2, 3)` arithmetic.
- **Failing Twin:** On the $3x+5$ cycle `1 → 4 → 2 → 1` the bounce sum is four. Below the disjoint-window bound the weight can fail ($a=r=1$) or survive ($a=7,r=4$ gives $32805=2^{15}+2^5+2^2+1$).

---

## 3. Finite Carry-Matrix Determinants, Adjugate Weight Law & Rational Cycles

**Generating Core Faces**: [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).

1. **Exact Carry Matrix Determinant & Adjugate Offset Recovery:** For any binary parity word $r = (r_0, \dots, r_{m-1}) \in \{0, 1\}^m$ ($k = \sum r_i$, $\mu = 2^m - 3^k$), let $P$ be the cyclic upward shift $(P x)_i = x_{(i+1)\bmod m}$ and define the linear carry matrix $A_r = 2 P - \mathrm{diag}(3^{r_0}, \dots, 3^{r_{m-1}})$. Then uniformly across all words:
   $$\det(A_r) = (-1)^{m-1}(2^m - 3^k), \qquad w^T A_r = \mu\, e_0^T \implies w^T r = C(r), \qquad x_0 = \frac{C(r)}{\mu} \in \mathbb{Q}.$$
2. **Cyclotomic Block-Swap Invariance & Modulo-$\mu$ Unscrambling:** Adjacent cyclic concatenation preserves determinants identically ($\det A_{ab} = \det A_{ba}$) because $\mu$ depends solely on word length $m$ and weight $k$, while modulo odd $\mu > 1$ the residue map $T_\mu(2^{m-s} \bmod \mu)$ tracks parity unscrambling. A rational periodic point $x_0 = C(r)/\mu$ forms a genuine **integer** cycle iff $\mu \mid C(r)$.

- **Reason:** For $m\ge2$ the only determinant terms are $(-1)^m3^k$ on the diagonal and $(-1)^{m-1}2^m$ around the cycle. Thus $w^T$ is **$(-1)^{m-1}$ times** the first row of the adjugate. Multiply $A_r x=r$ by it, or substitute the steps successively, to get $\mu x_0=C(r)$. For $m=1$ both contributions enter the single entry $2-3^{r_0}$. On odd-denominator rationals parity is defined by the numerator. The odd denominator lets the start determine the successive parities, so an integral start gives an integral orbit.
- **Space Bridged:** Bridges cyclic parity words $r \in \{0, 1\}^m$ and rational vs. integer periodic points by isolating the exact integrality divider $\mu \mid C(r)$ through $\det(A_r) = (-1)^{m-1}(2^m - 3^k)$.
- **Failing Twin:** On $r = (1, 0, 0, 1, 0)$ ($m = 5, k = 2, \mu = 23$), $\det(A_r) = 23$ and $w^T r = C(r) = 11$ ($w = (3, 6, 12, 8, 16)$) hold identically, yet $x_0 = 11/23 \in \mathbb{Q} \setminus \mathbb{Z}$ is a genuine $5$-cycle over $\mathbb{Q}$ (`11/23 -> 28/23 -> 14/23 -> 7/23 -> 22/23 -> 11/23`) that fails integer membership in $\mathbb{Z}$.

---

## 4. Single Affine Equation, Three-Rulers Conservation & Two-Semigroup Separation

**Generating Core Faces**: [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`), [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md) (`Face IX`), [`Terminal Return`](../axioms/terminal_return_and_continuation.md) (`Face X`).

1. **Which starts realize the word?** Return to $T=T_{3,1}$. For a word containing a one, $WT^L(x)=Mx+C$ gives $u=(-CM^{-1})\bmod W$, $v=(Mu+C)/W$. The positive starts and ends are $(u+tW,v+tM)$ for integers $t\ge0$. The adjacent negative pair is $(u-W,v-M)$. Indeed each further parity chooses exactly one lift of the start since the terminal stride $M$ is odd.

   Write $C/\mu=a/d$ in lowest terms with $d>0$. Since $\mu=W-M$ is coprime to six, so is $d$. At odd offset $q$ the periodic start $qa/d$ is integral exactly when $d\mid q$. For `11110111000`, $(W,M,C)=(2048,2187,2363)$ gives $-17$ at offset one. For `1100`, $5/7$ gives start 5 at offset seven.

   **When does the signed quotient enter its range?** Keep offset one and $d>1$. For $r$ copies the periodic point still has the prescribed parities. The least start $u_r$ therefore satisfies $du_r=a+h_rW^r$ for an integer $h_r$. Already `10101` gives $37/5$, $u_1=1$ and $h_1=-1$. Conversely `0111` gives $-38/11$, $u_1=14$ and $h_1=12$. Reducing either quotient modulo $d$ would hide the failure.

   **Two copies always suffice.** Turning every bit to one can only increase $C$, so $|a|\le C\le3^L-2^L<W^2$. For $r\ge2$, $0<u_r<W^r$ gives $-1<h_r<d+1$. Neither endpoint $0,d$ is possible since $h_rW^r\equiv-a\pmod d$. Hence $1\le h_r\le d-1$. The next quotient is the unique member of that interval satisfying $Wh_{r+1}\equiv h_r\pmod d$. The two examples give $h_2=2,9$ respectively. This also recovers the next start. Compare [what changes with the offset and the cut](https://github.com/TheCosmicPattern/collatz/blob/6df9bda2da7ea46c8c9aad95097fb5a11aca0c18/CARRIER_BIAS.md#which-odd-offset-first-survives-repetition).

2. **Three rulers and the next parity.** Put $\Delta=u-v$, $\Delta_-=(v-M)-(u-W)$ and $\delta=v\bmod2$. Then
   $$C=Wv-Mu=\mu u-W\Delta=\mu v-M\Delta,\qquad \Delta+\Delta_-=\mu.$$
   Thus $M\Delta-(\mu\delta-C)=\mu(v-\delta)$ is divisible by $2\mu$. For a prefix of length $j$, let $\delta_j$ be its least start's terminal parity, with $\delta_0=0$. Adding $2^j$ to that start changes the terminal value by an odd stride. Hence $\mathrm{bit}_j(u)\oplus w_j\oplus\delta_j=0$ for $0\le j<L$. Negation conjugates $T_{3,1}$ to $T_{3,-1}$. The complement $J$ exchanges the branches as in §2.
3. **Two-Semigroup Separation ($\langle W, M \rangle$ Placement vs. $\langle M, \mu \rangle$ Descent):** Across every nonzero word, canonical placement forces $C \notin \langle W, M \rangle$ (integers $a W + b M$ with $a, b \in \mathbb{Z}_{\ge 0}$); whereas for every contracting word ($\mu = W - M > 0$), positive canonical descent holds **if and only if** $C \notin \langle M, \mu \rangle$ ($\Delta > 0 \iff C \notin \langle M, \mu \rangle$).

- **Reason:** The nonzero word excludes start zero, and negative starts stay negative, giving $0<u<W$ and $0<v<M$. If $C=aW+bM$ with $a,b\ge0$, then $W(v-a)=M(u+b)$, impossible since $0<v-a<M$ would be a multiple of $M$. For $\mu>0$ the expression $C=\mu v-M\Delta$ gives a nonnegative combination when $\Delta\le0$. Conversely any representation $C=\mu j+M\ell$ with $j,\ell\ge0$ needs $j\equiv v\pmod M$, so $j\ge v$ and $\Delta\le0$.
- **Space Bridged:** Bridges canonical positive/negative affine realizations, Three-Rulers displacement conservation, and the two numerical semigroups $\langle W, M \rangle$ (placement) vs. $\langle M, \mu \rangle$ (strict descent).
- **Failing Twin:** Confusing $\langle W, M \rangle$ placement membership with $\langle M, \mu \rangle$ descent membership misclassifies `'10'` (`W = 4, M = 3, mu = 1, C = 1`), where $1 \notin \langle 4, 3 \rangle$ (valid positive start $u = 1$) while $1 \in \langle 3, 1 \rangle$ (zero descent $\Delta = u - v = 1 - 1 = 0$); calling complement $J(x) = -1 - x$ an unchanged sign reversal $S(x) = -x$ mixes two incompatible branch rules.

---

## 5. Exact Offset Valuation Decoder & Bounded First-Crossing Locus (`k <= 500`)

**Generating Core Faces**: [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`), [`Terminal Return`](../axioms/terminal_return_and_continuation.md) (`Face X`).

1. **Exact 2-Adic Offset Valuation Decoder:** Fixing length $L$ and odd count $k$, every offset $C = \sum_{i=1}^k 2^{j_i} 3^{k - i}$ ($0 \le j_1 < \dots < j_k < L$) decodes uniquely back into its parity word $w$ by pure $2$-adic valuation peeling: initialize $R_1 = C$, extract $j_i = \nu_2(R_i)$, step $R_{i+1} = R_i - 2^{j_i} 3^{k - i}$, and accept iff indices strictly increase inside $[0, L - 1]$ with $R_{k+1} = 0$.
2. **First coefficient crossing.** For $k\ge1$, $W>M$ with $2^\ell\le3^{k_\ell}$ on every proper prefix of length $\ell$ and weight $k_\ell$ holds exactly when $L$ is the bit length of $3^k$ and $j_i\le h_i=\lfloor\log_2(3^{i-1})\rfloor$ for every $i$. The earliest positions $i-1$ and the latest $h_i$ are both attainable, giving
   $$C_{\min}(k) = 3^k - 2^k, \qquad C_{\max}(k) = \sum_{i=1}^k 2^{h_i} 3^{k-i}, \qquad -\frac{k}{3} < \Delta < \mu,$$
   For the odd rule $(ax+1)/2$ with odd $a\ge3$, the earliest positions give $C_{\min}(a,k)=(a^k-2^k)/(a-2)$.
3. **Bounded-Endpoint First-Crossing Locus Verification (`1 <= k <= 500`, `5,338,123` Candidates):** Setting $v = u + d$ ($d \ge 0$), any nontrivial canonical non-descent ($u \le v < W$) on a first-crossing word must satisfy exact paired affine bounds
   $$0 \le d \le \left\lfloor \frac{C_{\max}}{W} \right\rfloor, \qquad \max\!\left(1,\; \left\lceil \frac{C_{\min} - W d}{\mu} \right\rceil\right) \le u \le \min\!\left(W - 1,\; M - 1 - d,\; \left\lfloor \frac{C_{\max} - W d}{\mu} \right\rfloor\right) \;\; (u \text{ odd}),$$
   and pass the valuation decoder. Run `python3 -B -m pure_relations --audit-collatz-transport '{"K":500}'`. The [enumerator](../pure_relations/collatz_and_transport.py) examines 5,338,123 arithmetic candidates with $1\le k\le500$ and $L\le793$. Its busiest slice has $k=306,L=485$ and 1,343,865 candidates. Only `10` survives, with $(k,L,u,v,C)=(1,2,1,1,1)$.

- **Reason:** The prefix just *before* odd step $i$ has length $j_i$ and $i-1$ odd steps. Hence $2^{j_i}\le3^{i-1}$, with equality at $j_1=0$. These are the longest proper prefixes at their respective odd counts, with the remaining prefixes bounded by $2^{L-1}\le3^k$. Each term of $C$ is at most $3^{k-1}$, giving the displayed lower bound for $\Delta=(\mu u-C)/W$. Its upper bound uses $u<W$. During decoding the first remaining power of two has odd coefficient, fixing the next position uniquely.
- **Independent comparison.** Grow words by appending each bit and stop a branch at its first $W>M$ or at length 25. Excluding the one-step all-even word leaves 81,118 crossings. Three attain the smallest positive drop, `1100`, `11010` and `11101100`, at starts 3, 11 and 39. Each drops by one. The [Collatz companion](https://github.com/TheCosmicPattern/collatz/blob/6df9bda2da7ea46c8c9aad95097fb5a11aca0c18/manuscript/collatz_companion.py#L1577-L1601) tests a scale inequality and individual starts. The candidate count here belongs to the separate Axioms enumeration.
- **Space Bridged:** Bridges exponential parity-word enumeration ($2^L$) and sparse 2-adic offset decoding over bounded first-crossing slices (`1 <= k <= 500`) while keeping finite exhaustion strictly separate from unproved all-$k$ closure.
- **Failing Twin:** Extrapolating finite $1 \le k \le 500$ emptiness beyond $k > 500$ without proving all-$k$ exclusion ($\mathcal{L}_k \cap \mathcal{B}_k = \{1\}$) and universal crossing coverage treats a bounded exhaustion as an infinite theorem (explicitly tracked in [`Open Frontiers`](../atlas/OPEN_FRONTIERS.md)).

---

## 6. All-Splits Seam, Extended Coset Weights, Rhin-Free Scope & Single-Method Walls

**Generating Core Faces**: [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`), [`Terminal Return`](../axioms/terminal_return_and_continuation.md) (`Face X`), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).

1. **All-Splits Concatenation Seam, Adjacent Exchange & Survivor Bounds:** Splitting $w = a b$ obeys $W_w = W_a W_b$, $M_w = M_a M_b$, $C_w = M_b C_a + W_a C_b$, internal handoff compatibility $v_a + M_a \eta = u_b + W_b \xi$, and signed displacement conservation
   $$\Delta_w = \Delta_a + \Delta_b + \mu_a \eta + \mu_b \xi,$$
   where $u_w=u_a+W_a\eta$ and $v_w=v_b+M_b\xi$. Use the least nonnegative representatives even for all-zero pieces. Adjacent exchange `10 → 01` moving odd step $i$ from $j$ to $j+1$ adds exactly $2^j3^{k-i}$ to $C$ before reducing the start and end. The starts at least two that have not fallen below themselves at any prefix are $u_w+tW_w$ bounded above by each $\lfloor C_j/\mu_j\rfloor$ with $\mu_j>0$. A nonpositive prefix mass gives no such upper bound.
2. **Extended Hamming cosets.** For $N=2^r$, $r\ge2$, the extended code has parameters $[N,N-r-1,4]$. At weight base three put $K=(-8)^{N/2}$. The sums in the zero, nonzero even and odd cosets are $(4^N+2^N+2(N-1)K)/(2N)$, $(4^N+2^N-2K)/(2N)$ and $(4^N-2^N)/(2N)$. At $N=8$ they are 7,696, 3,600 and 4,080. For the separate scope ceiling, even-order reflection and mixed-tree hypotheses see [Universal Transitions](universal_transition_connections_and_relative_offsets.md) §7.
3. **Catalogued Single-Method Shortcut Barriers (Why Isolated Invariants Cannot Close Global Convergence):**
   - *Quotient-range exclusion*: $Q_r$ excludes forcing parameters $1 < q \le W/u$ whenever $\Delta \ge 1$;
   - *Modular-congruence avoidance barrier*: for any modulus $N$, selecting $q = 1 + 6 N t \ge \lceil \mu W / C \rceil$ forces $q C \equiv C \pmod N$ everywhere while failing on $r$, refuting pure modular-congruence closure;
   - *10-dimensional Farkas linear-Lyapunov wall*: ten explicit positive post-digit orbits achieve exact rank-`10` transition matrix over $\mathbb{Q}^{10}$ with zero strictly positive linear Lyapunov combination ($\varepsilon^* \le 0$);
   - *Scope-1 vs. Scope-2 separation*: $3x + 11$ exhibits `14` Scope-1 failures yet `0` Scope-2 failures (`Scope-2 != Scope-1`);
   - *Order alone.* Set $g(n)=n$ for $n\le2$ and $g(n)=2n$ for $n\ge3$. Strict increase preserves every order comparison after postcomposition, yet $g(T_{3,1}(6))=6$. This new map no longer halves every even input.

- **Reason:** The two pieces must give the same intermediate integer. Subtract their actual endpoints to obtain the signed identity. The coset sums have another origin. In the binary dual the two constant words have weights 0 and $N$. All other words are nonconstant affine functions with weight $N/2$. Fourier averaging on a coset weights a dual word of weight $j$ by $4^{N-j}(-2)^j$ times its sign there. The nonconstant signs sum to $2N-2,-2,0$ respectively, giving the three formulas.
- **Space Bridged:** Bridges word concatenation seams, extended Hamming coset weight sums, and five explicit single-method obstruction walls (quotient-range, modular congruence, 10D Farkas, Scope-1 vs. Scope-2, and order-fingerprint).
- **Failing Twin:** Dropping signed $\mu_a, \mu_b$ in $w = a b$ concatenation, extrapolating Scope-2 $q \le 2^k$ descent on `w = 0011` past $q = 17$ ($t_2 = -1 < 0$), or asserting a global linear Lyapunov certificate on $\mathbb{Q}^{10}$ where Farkas proves $\varepsilon^* \le 0$ fails immediately.
