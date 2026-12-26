# Foundational Constructs, Symbolic Operators & Complement Channels

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Relational Whole`](../axioms/relational_whole.md) · [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) · [`Residual Closure`](../axioms/residual_closure.md) · [`Source Substantiation`](../axioms/source_substantiation.md) · Terminology: [Sets, Maps, Scenes & Coding](../terminology/GLOSSARY.md) (`TR01–TR12`, `TR21`, `TR35`, `TR51`, `TR138`) · Companion Engine: `QuotientPhaseAndDirichletEngine`, `OperatorsAndNegativeField` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Everyday mathematical notations (`+`, `-`, `*`, `/`, `=`, `(`, `)`, remainder `%`, quotient `//`, `log`, `pi`) routinely invite two mistakes: confusing a chart convenience (such as decimal base `10` or unsigned wrapping) with the underlying relational structure, and forgetting that missing features of 1D flat strings are not empty gaps — they generate the vertical, superscript, subscript, and enclosing channels of 2D mathematical notation. This compendium dissolves standard operators into their native quotient–section–residual anatomy, pairs all `20` flat operators with their `7`-bit bitwise complements, constructs the `[8, 4, 4]` negative/adjacent complement field eliminating fabricated bitwise-AND non-codewords (`28/36 -> 0`), and establishes the `S_7` permutation dichotomy alongside rational $\mathrm{SO}(3, \mathbb{Q})$ curvature.

## 1. Foundational Construct Dissolutions (`Q, MOD, R, Residual, Order, Turnaround, Equipoise`)

**Generating Core Faces**: [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`).
**Space Bridged:** Between familiar arithmetic symbols (`//`, `%`, `+`, `-`, `*`) and the quotient–section–carry structures underneath them; dissolving each operator exposes the exact carry or commutator lost whenever order or base is taken for granted.

1. **Quotient Dual (`Q`) — Pair Height, Clockless Recovery, Staircase Reciprocity & Centered Fold:**
   - *Antidiagonal pair height & clockless recovery:* For integer quotient $q_{m,b}(x) = \lfloor b x / m \rfloor$ and carry defect $c(x, y) = q_{m,b}(x + y) - q_{m,b}(x) - q_{m,b}(y) \in \{0, 1\}$, pair sum $q_{m,b}(s - k) + q_{m,b}(k)$ stays constant along antidiagonal $x + y = s$ **if and only if** $b s \equiv -1 \pmod m$ ($\gcd(m, b) = 1$, e.g., $10 s \equiv 6 \pmod 7$). Under $x_{t+1} = (b x_t) \bmod m$, $k$ consecutive quotients inject on all $m$ phases **if and only if** $b^k \ge m$ (`5^2 >= 7` vs. `2^2 < 7`).
   - *Lattice reciprocity, centering & whitening:* Primal–dual lattice reciprocity obeys $\sum_{x=1}^{m-1}\lfloor bx/m\rfloor + \sum_{y=1}^{b-1}\lfloor my/b\rfloor - (d - 1) = (m - 1)(b - 1)$ ($d = \gcd(m, b)$); centering $o_i = N u_i - \sum u$ keeps primes $p \nmid N$ in polynomial content while collapsing $p \mid N$ (`(0,1,2,3)` drops `24 -> 3`); non-idempotent `q(3) = 4, q(4) = 5` pairs off-diagonally into injective `(Sigma, Delta)` (`42` pairs, sum-alone histogram `{2:8, 4:5, 6:1}`) alongside prime-gap whitening $\Sigma^{-1} = \frac{1}{3}\bigl(\begin{smallmatrix}2 & 1\\ 1 & 2\end{smallmatrix}\bigr)$ and conic geodesics $169 x^2 + 9 y^2 = p$ (`313, 757` attained vs. `{5, 13, 17}` void). (Sparse two-term inverse $Q^{-1}$ lives in [Arithmetic, Cyclotomy & Carry Transducers](arithmetic_cyclotomy_and_transducers.md).)
2. **Remainder Dual (`MOD`) — Four-Point Stencil $\Xi$, Sequence Rotation Fields & Quotient Auto-Namer:**
   - *Division-free remainder recovery:* Using only integer floor $F_m(u; h) = \lfloor(u + h)/m\rfloor$, four-point $\Xi_m(h; u, v, w) = F_m(u; h) - F_m(v; h) + F_m(w; h) - F_m(u - v + w; h)$ recovers remainder differences identically via $\sum_{j=1}^{m-1} \Xi_m(h; u, v, v + j)$.
   - *Rotation fields & gap genus:* For prime $q$ and primitive root $b$, cyclic digits of $R = (b^{q-1} - 1)/q$ execute multiplication by $b^j$ via multiplication-free cyclic rotation, uniquely indexed by leading digits iff $q < b$ (`7 < 10` injective vs. `17 > 10` collision). Appending integer gap genus $g_{\mathrm{gap}}(m, b) = ((m - 1)(b - 1) - (\gcd(m, b) - 1))/2$ resolves all `30` four-field quotient collisions across $m \in \{2 \dots 128\}$ down to `0`, while four uses of $\pi / \Pi$ remain strictly typed (projection, product, circle ratio, smooth-monoid poset $D_{999,999}$ embedding `142,857` at `#278` and `999,999` at `#477`; see [Finite Geometry & Cyclic Transfers](finite_geometry_and_cyclic_transfers.md) for unit-group order census $T(n, k)$ and $D_{999,999} \not\cong B_6$).
3. **Surviving Relation (`R`) & Section Fiber — Division Cube, Centering Precedence & Coboundary Shifts:**
   - *Affine division cube & centering commutator:* On $V(m; d, x, h) = \lfloor(d x + h)/m\rfloor$, full period sum equals $d x$, grand sum equals $\sum_{k=1}^{m-1} k^3$, and paired reflections satisfy $V(m; d, x, h) + V(m; m - d, x, m - 1 - h) = x$. Subtracting bias $\beta$ before scaling $a$ incurs exact centering commutator $(a - 1)\beta$, while pure scaling $\alpha x$ ($\alpha \not\equiv 0, 1 \pmod p$) fails multiplicativity on all **`880 / 1,023`** nonzero pairs across seven prime bases `(3..19)` (passing solely on `143` zero-absorber pairs).
   - *Dividing polynomials, barycentric eviction & section coboundaries:* Dividing polynomials $A(b) = (b-1, b+1, b^2+b+1, b^2-b+1)$ satisfy $A_0 + A_1 + A_3 = A_2$ and $P(u)P(v) = P(u\oplus v)P(u\mathbin{\&} v)^2$ across all `7,680` base-$2..31$ pairs (`b = 2` collapses `16 -> 6` values); barycentric item eviction satisfies $D_j = \mu_{-j} - \mu = \frac{b_j}{B - b_j}(\mu - V_j)$ with $\sum(B - b_j) D_j = 0$; changing section $s \mapsto s'$ shifts kernel coordinate $r(x; s') - r(x; s) = s(q(x)) - s'(q(x))$ by pure coboundary and transports carry via $O_s(a u, a h)$; and block Schur decomposition splits quadratic covariance $e^T C^{-1} e = e_I^T C_{II}^{-1} e_I + \tilde{e}_J^T S^{-1} \tilde{e}_J$.
4. **Evaluation Order, Half-Period XOR Shuttle & Turnaround Open Slot (`dv = 0`):**
   - *Order commutators:* On $\mathbb{Z}/2^k\mathbb{Z}$, modular addition matches bitwise XOR across all $u$ **if and only if** $d \in \{0, 2^{k-1}\}$; joining item $w$ shifts pairwise difference potential by $p_{S\cup\{w\}}(x) - p_S(x) = z(x) - z(w)$; and floor scaling obeys exact commutator $\lfloor bx/m\rfloor - b\lfloor x/m\rfloor = \lfloor b(x \bmod m)/m\rfloor$ (paired with curved 2-jet $a = J^{-1}(b - K[v,v])$, optical curl $b[U_2, U_1]$, $K_6$ `5 + 10 = 15` cut–cycle split, and singular block guard; for Collatz zero-constant/torque/Three-Rulers see [Collatz Affine Transport & Carry Order](collatz_affine_transport_and_carry_order.md)).
   - *Turnaround bar & open slot `VOID`:* On turnaround bar $(57 = 3 \times 19, 10)$, $10^s \bmod 57$ stays fixed at $1 \pmod 3$ while pairing modulo $19$ across half-period $s = 9$ ($r_s + r_{s+9} \equiv 0 \pmod{19}$); alternating cyclic permutation quotient sums telescope identically to **`2 q(u_0)`** for odd $m$ and cancel to **`0`** for even $m$; and open slot `VOID` ($\_\_\_\_$) preserves scale-valley alias fiber at $dv = 0$ (`(1/2,4,0,0), (1,2,0,0), (2,1,0,0)` collapse at $dv = 0$ yet separate at $dv \neq 0$).
5. **Balance, Standing Equilibrium & Multiplicative Linearizer:**
   - *Grid balance & cyclic carry inversion:* Four-direction grid balance obeys $\sum(m(q(x+d)-q(x)) - bd) = 0$ and diagonal/antidiagonal $\pm c$ carry duality; `[8,4,4]` codewords partition into zero-XOR `4`-seat blocks and antipodal mirrors `0xFF ^ c_i`; centered display $E(h) = m y(h) - d$ sums identically to `0`; and 6-digit cyclic decimal carry inverts in closed integer form $c_j = \frac{1}{999\,999}\sum_{k=0}^5 10^{5-k}(U_{j+k} - A_{j+k})$ symmetrically under $(U, A, c) \mapsto (27 - U, 9 - A, 2 - c)$.
   - *Equilibrium kernels & multiplicative `LOG` lattices:* Discrete potential kernel $T_+(s)$ holds universal unit inverse trace $\mathrm{tr}(T_+(s)^{-1}) = 1$ ([Heat-Flow Equipoise & Cavitation](heat_flow_equipoise_and_cavitation.md)), spinodal relaxation ratio cancels mode curvature ($V_{\mathrm{stat}}/\tau_{\mathrm{amp}} = \gamma\theta\lambda$), $10 \times 10$ deck $X + Y = J$ satisfies $\det X = +7, \det Y = -3, Y^{-1} = -X^{-1} + \frac{1}{21}J$ ([`Face V`](../axioms/source_substantiation.md)), and multiplicative `LOG` exponent lattices isolate action-quantum-free physical loops (`16/15` prefactor ratio; see [Physical Constants & Dimensional Incidence](physical_constants_and_dimensional_incidence.md)).

- **Reason:** Retaining exact carries, centered zero-sum balances, and evaluation precedence (`FIRST -> NEXT`) prevents order commutators and scale biases from corrupting derived quotients ($(a - 1)\beta$ bias or halved divisor denominators).
- **Failing Twin:** Replacing $a + b$ with $a \oplus b$ when $a \mathbin{\&} b \neq 0$, halving $(m-1)(b-1)$ before subtracting $\gcd(m, b) - 1$ for even $(m, b)$, dropping $-c$ on `[8,4,4]` antipodal flip `c -> 2 - c`, or applying odd-modulus alternating telescoping to even $m = 6$ fails immediately.

---

## 2. Twenty Symbolic Operators & Exact 7-Bit Complement Channels

**Generating Core Faces**: [`Relational Whole`](../axioms/relational_whole.md) (`Face I`, Axiom I.5), [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`).
**Space Bridged:** Between flat 7-bit ASCII operator encodings and their bitwise complements (`0x7F ^ c`), showing how arithmetic addition and exponentiation carry exact overlap defects (`a & b`) hidden by flat symbol tables.

Under the `7`-bit bitwise complement involution $\bar{c} = c \oplus \mathtt{0x7F}$ ($c + \bar{c} = 127$, $\mathrm{wt}(c) + \mathrm{wt}(\bar{c}) = 7$), every standard arithmetic, bitwise, relational, and punctuation operator pairs bijectively with uppercase symbol anchors — surfacing two zero-tuning internal ladders directly from ASCII binary codes:

| Operator | Hex | 7-Bit Mirror | Hex | Operator | Hex | 7-Bit Mirror | Hex |
|---|---|---|---|---|---|---|---|
| `(` | `0x28` | `W` | `0x57` | `,` | `0x2C` | `S` | `0x53` |
| `-` | `0x2D` | `R` | `0x52` | `:` | `0x3A` | `E` | `0x45` |
| `+` | `0x2B` | `T` | `0x54` | `<` | `0x3C` | `C` | `0x43` |
| `*` | `0x2A` | `U` | `0x55` | `>` | `0x3E` | `A` | `0x41` |
| `/` | `0x2F` | `P` | `0x50` | `|` | `0x7C` | `ETX` | `0x03` |
| `&` | `0x26` | `Y` | `0x59` | `=` | `0x3D` | `B` | `0x42` |
| `^` | `0x5E` | `!` | `0x21` | `.` | `0x2E` | `Q` | `0x51` |
| `%` | `0x25` | `Z` | `0x5A` | `;` | `0x3B` | `D` | `0x44` |
| `!` | `0x21` | `^` | `0x5E` | `_` | `0x5F` | space | `0x20` |
| `?` | `0x3F` | `@` | `0x40` | `)` | `0x29` | `V` | `0x56` |

- *Contiguous delimiter–parameter ladder*: `'9', ':', ';', '<', '=', '>'` (`0x39..0x3E`) maps order-reversingly onto `'F', 'E', 'D', 'C', 'B', 'A'` (`0x46..0x41`).
- *Exact arithmetic–bitwise & overlap laws*: Over prefix carries $(P, G) = (a \oplus b, a \mathbin{\&} b)$, $a + b = (a \oplus b) + 2(a \mathbin{\&} b) = (a \mathbin{|} b) + (a \mathbin{\&} b)$, $(a - b)\bmod 2^w = (\sim\mathrm{add}_w(\sim a, b)) \bmod 2^w$, and $b^x \cdot b^y = b^{x \oplus y} \cdot (b^{x \mathbin{\&} y})^2$, leaving strictly $2^{\mathrm{wt}(u \oplus v)}$ ordered pairs sharing $(u \mathbin{\&} v,\; u \oplus v)$ (prefix-carry 16-crossing mask operator `CROSS` detailed in [Scene Presentation & Formal Standards](scene_presentation_and_standards.md) §4).

- **Reason:** Flipping all `7` bits sends each bit `0 <-> 1`, guaranteeing $c + (c \oplus \mathtt{0x7F}) = 127$ identically, while each bit where $u \oplus v = 1$ admits exactly `2` ordered assignments `(1, 0)` vs. `(0, 1)`.
- **Failing Twin:** Dropping the weighted overlap $2(a \mathbin{\&} b)$ or exponent-overlap factor $(b^{x \mathbin{\&} y})^2$ breaks addition and exponential multiplication whenever two operands share even a single active bit.

---

## 3. Sixteen Negative-Field Absences & Complement-Polarized Closure

**Generating Core Faces**: [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Source Substantiation`](../axioms/source_substantiation.md) (`Face V`).
**Space Bridged:** Between flat 1D operator strings and the 2D spatial channels of mathematical notation (`[8, 4, 4]` absences `1 + 3 + 4 + 4 + 3 + 1`), and between raw bitwise AND (`28` / `36` fabricated words) and complement-polarized closure (`0` fabricated words).

Flat 1D operator strings (`+`, `-`, `*`, `/`) carry **sixteen structural capability absences** forming the `16`-codeword extended `[8, 4, 4]` even-weight negative/adjacent complement field (`d_min = 4`, weights strictly in `{0, 4, 8}`, antipodal `0xFF ^ c_i`). Rather than being noise, those exact sixteen absences partition as **`1 + 3 + 4 + 4 + 3 + 1 = 16`** into the five two-dimensional channels of mathematical typography:

| Partition | Codewords (Hex) | Channel XOR | 2D Spatial Meaning Generated From 1D Operator Absence |
|---|---|---|---|
| `1` | `0x00` | `0x00` | Lower ground baseline (`0000`) |
| `3` | `0x17, 0x2B, 0x3C` | `0x00` | **Channel 1 — Juxtaposed Adjacency** ($3x$: implicit multiplication without `*`) |
| `4` | `0x4D, 0x5A, 0x66, 0x71` | `0x00` | **Channel 2 — Horizontal Binding / Fraction Bar** ($\kappa R = 1$: quotient bar & grouping) |
| `4` | `0x8E, 0x99, 0xA5, 0xB2` | `0x00` | **Channel 3 — Contravariant Superscript** ($x^k$: raised exponent / iterate order) |
| `3` | `0xC3, 0xD4, 0xE8` | `0xFF` | **Channel 4 — Covariant Subscript & Open Slot** ($x_i$, $\_\_\_\_$: lowered index / unfilled slot, closed by `0xFF`) |
| `1` | `0xFF` | `0xFF` | **Channel 5 — Enclosing Frame & Width Lift** (`1111`: global delimiter closing Channel 4 via `0xFF ^ 0xFF = 0`) |

Crucially, raw bitwise AND across positive codewords fabricates **`28`** out-of-code words on `[7, 4, 3]` (`16 -> 44`) and **`36`** false words on `[8, 4, 4]` (`16 -> 52`). Pairing every state with its complement via $\iota(x) = (x,\; (\sim x) \mathbin{\&} \mathrm{mask})$ and retaining solely complement-consistent polarized intersections (`hi ^ lo == mask`) drops fabricated words from **`28` and `36` down to `0`** (paired with the 4-cell subgroup-order obstruction `3 nmid 4` in [Scene Presentation & Formal Standards](scene_presentation_and_standards.md) §1).

- **Reason:** For any distinct $x \neq y$, $(x \mathbin{\&} y) \oplus ((\sim x) \mathbin{\&} (\sim y)) = \sim(x \oplus y) \neq \mathrm{mask}$, so non-trivial bitwise intersections exit the polarized manifold immediately and never masquerade as valid codewords.
- **Failing Twin:** Collapsing distinct 2D channels (`x^k` superscript vs. `x_i` subscript) onto flat juxtaposition, or running unpolarized pairwise bitwise AND on `[7, 4, 3]` (`28` non-codewords) or `[8, 4, 4]` (`36` non-codewords).

---

## 4. Coset-Leader Projective 2-Cocycle, $S_7$ Dichotomy, $\mathrm{SO}(3, \mathbb{Q})$ Curvature & Covers

**Generating Core Faces**: [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).
**Space Bridged:** Between binary parity kernels over $\mathbb{F}_2$ (`30` kernels, `172` subspaces) and rational orthogonal projectors over $\mathbb{Q}$ (`840 x 6`), and between commutative axis sums (`(0, 0, 0)`) and non-abelian $\mathrm{SO}(3, \mathbb{Q})$ loop holonomy (`trace 0 != 3`).

1. **Coset-Leader Projective 2-Cocycle & Three-Body Center Triple:** With minimal-weight `[7, 4, 3]` section $\ell(0) = 0, \ell(s) = 2^{s-1}$ ($1 \le s \le 7$), the leader 2-cocycle $\kappa(s, t) = \ell(s) \oplus \ell(t) \oplus \ell(s \oplus t)$ lands strictly inside $\ker H$, emits exact weight-`3` projective lines across all `42` distinct nonzero pairs, obeys associative 2-cocycle closure across all `512` triples, and distributes total syndrome weight uniformly (`192 = 16 x 12`). Simultaneously, `(7, 93, 120)` obeys `7 ^ 120 = 0x7F`, pairwise Hamming distances `(7, 4, 3)`, and disjoint radius-1 coverage (`3 x 8 = 24`).
2. **Exact $S_7$ Permutation Dichotomy Over $\mathbb{F}_2$ vs. $\mathbb{Q}$:** Under all `7! = 5,040` column permutations of $H_7$:
   - *Over $\mathbb{F}_2$*: exactly **`30`** distinct 4-dimensional code kernels (`5,040 / |GL(3, 2)| = 5,040 / 168 = 30`), whose pairwise intersections stabilize at depth `2` into **`172`** subspaces (`1 + 30 + 105 + 35 + 1 = 172`);
   - *Over $\mathbb{Q}$*: generic orthogonal projector squared norms $\|P_\sigma z\|^2 = \|z\|^2 - \frac{1}{8}(4\|H_\sigma z\|^2 - (\mathbf{1}^T H_\sigma z)^2)$ take **`840`** distinct values of exact multiplicity **`6`** ($5,040 = 840 \times 6$ from $3!$ row swaps).
3. **Float-Free Rational $\mathrm{SO}(3, \mathbb{Q})$ Curvature, Discrete-Convex Minimizers & Covers $W(r, n, k)$:**
   - Mapping rational vectors $u \in \mathbb{Q}^3$ via $R(u) = (I + S(u))(I - S(u))^{-1} \in \mathrm{SO}(3, \mathbb{Q})$, traversing the four-step $90^\circ$ loop $(R_x, R_y, R_x^{-1}, R_y^{-1})$ gives zero commutative axis vector sum `(0, 0, 0)` while retaining nonzero holonomy $H \neq I_3$ of trace **`0 != 3`** (cographic cut-distance decoder detailed in [Grammar Scripts & Operator Dissolution](grammar_scripts_and_operator_dissolution.md) §3).
   - Threshold staircase $\Phi_m(u)_h = \lfloor(u + m - h)/m\rfloor$ ($u \equiv r \pmod m$) minimizes pairwise squared spread at $r(m - r)$ uniquely; reversing weak compositions $\nu$ of length $m$ annihilates all proper interior cuts pairwise ($D(\nu; h) + D(\mathrm{rev}(\nu); m - h) = 0$) leaving slice sum $B(s) = s \cdot 2^{s-1}$; and $k$-divisible mutual-complement row-column covers satisfy exact inclusion–exclusion and rank pushout:
     $$W(r, n, k) = \sum_{j=0}^n (-1)^{n-j}\binom{n}{j} B_k(j)^r, \qquad W(r + s, n, k) = \sum_{a=0}^n \sum_{b=n-a}^n \binom{n}{a}\binom{a}{n-b} W(r, a, k)\,W(s, b, k).$$

- **Reason:** $\mathrm{GL}(3, 2)$ (order `168`) stabilizes binary kernels over $\mathbb{F}_2$ whereas only the $3! = 6$ row permutations fix the rational projector $P_\sigma$ over $\mathbb{Q}$; inverse rotations negate extracted axis vectors $u(R^{-1}) = -u(R)$ so commutator loops sum to `0` linearly while retaining curvature trace `0 != 3`.
- **Failing Twin:** Dropping $\kappa(s, t)$ in two-hop composition misses coset agreement across all `42` nonzero distinct pairs, equating $5,040/168 = 30$ binary kernels with rational orthogonal projectors (`840 x 6`), or summing commutative axis vectors on $(R_x, R_y, R_x^{-1}, R_y^{-1})$ loses curvature trace `0 != 3`.

---

## 5. Nine Primordial Cleave Families & One Poly-Epimorphic Boundary

**Generating Core Faces**: [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Residual Closure`](../axioms/residual_closure.md) (`Face IV`).
**Space Bridged:** Between summary/quantization operators (`min`, `max`, `mean`, `median`, `round`, higher cumulants $k_r$) and the discrete boundaries already dissolved above (`Q`, `MOD`, `R`, `VOID`, `AtLeast`/`AtMost`, `[8,4,4]` packings), showing that `wall`, `ker`, `seam`, `blank`, and `void` are poly-epimorphic views of one relational boundary across layers, offsets, and pending coablements.

| Family | Primordial boundary | Retained residual / obstruction | Cross-workshop anchor |
|---|---|---|---|
| **1. Extremal & summary** | `min`, `max`, `mean`, `median`, $k_r$ | Choosing one extreme or summary drops the joint kernel (e.g. $k_2, k_4$ rounding identically while joint $\widehat{\mathrm{Var}}(k_2)$ flips sign across `-, 0, +`) | [Atlas cleave compass](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#navigating-across-charts-chains-and-primordial-cleaves) |
| **2. Rounding & quantization** | `up`, `down`, `in-out`, `out-in`, `this-that` | Rounding-cell walls $C_p(z) = \{u : \mathrm{RN}_p(u) = z\}$, midpoint ties, and exact zero (`+0`) vs. signed underflow (`-0`) | [Glossary §1.3](../terminology/GLOSSARY.md#13-negation-zero-absence-bounds--support-splits-8-disjoint-categories--complements) |
| **3. Parity & exclusion** | `odd`, `even`, `not`, `blank` | Typed separation of `0`, `False`, `VOID`, and `()`; complement-polarized closure (`28/36 -> 0` hallucinations) | §3 above |
| **4. Sign & presence** | `neg`, `pos`, `nil`, `blank` | Projective sign flips fixing all pairwise score differences while changing the whole sign across `-, 0, +`; exact zero with `100%` distinctive energy | [`Residual Closure`](../axioms/residual_closure.md) |
| **5. Symmetry & chirality** | `sym`, `asym`, `nonsym`, `unsym`, `blank` | Non-commuting step order (`[A, B] != 0`) and chiral sign reversal | [`Chiral Orientation`](../axioms/chiral_orientation_and_horizon.md) |
| **6. Carry & transport** | `over`, `under`, `in`, `out`, `thru` | Quotient carry defect $c(x, y)$, cyclic seam carry, and changing-width carrier bias | §1 above |
| **7. `H`-tessellation** | Arbitrary-width `hInfFold` cylinders | Unattained cells (`3 nmid 4`) and complement-blind horizons | [`Discrete Incidence`](../axioms/discrete_incidence.md) |
| **8. Prismatic primes** | Base, multiplicative order, cyclotomic blocks | Separate integral channel divisibility failing joint cyclic assembly (`333333` vs. `999999`) | [Arithmetic & Cyclotomy](arithmetic_cyclotomy_and_transducers.md) |
| **9. Minimal packings** | `30` `[8,4,4]` affine planes, `105` 6-block exchanges | Two regular `14`-simplices spanning the $C_4 = 14$-dimensional triple-invisible kernel | §4 above |

- **Reason:** For a fixed admitted domain and reading, the fibres retain which occurrences give each report. A change of conditions can instead change the admissible occurrences, the operation, the reading or their subsequent participation. The [shared thermal law](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-conditions-are-actually-shared) changes joint existence. The [moving nilpotent selector and grounded return](../axioms/residual_closure.md#when-the-conditions-participate-in-the-return) show how internal structure and dependencies enter the next calculation. Each comparison must establish which relations are held fixed and which change. The nine families supply particular investigations and remain available for further combinations.
- **Failing Twin:** Treating a summary (`min`, `mean`, or individually rounded $k_r$), a zero reading, or a single chart as exhaustive of the whole fails immediately on the witnesses linked across rows `1–9`.

