# Foundational Constructs, Symbolic Operators & Complement Channels

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Relational Whole`](../axioms/relational_whole.md) · [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) · [`Residual Closure`](../axioms/residual_closure.md) · [`Source Substantiation`](../axioms/source_substantiation.md) · Terminology: [Sets, Maps, Scenes & Coding](../terminology/GLOSSARY.md) (`TR01–TR12`, `TR21`, `TR35`, `TR51`, `TR138`) · Companion Engine: `QuotientPhaseAndDirichletEngine`, `OperatorsAndNegativeField` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

A division table can give two different answers to a question about reflection. The answer depends on whether the multiplier may reach the upper endpoint. Try both reflections below. The same question arises for a seven-bit sign, its printed glyph and a set of words. Which change did the operation actually permit?

## 1. Foundational Construct Dissolutions (`Q, MOD, R, Residual, Order, Turnaround, Equipoise`)

**Generating Core Faces**: [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`).
**Space Bridged:** Between familiar arithmetic symbols (`//`, `%`, `+`, `-`, `*`) and the quotient–section–carry structures underneath them; dissolving each operator exposes the exact carry or commutator lost whenever order or base is taken for granted.

1. **Quotient Dual (`Q`) — Pair Height, Clockless Recovery, Staircase Reciprocity & Centered Fold:**
   - *Antidiagonal pair height.* Let $m>0,b\ge2$ be integers and $q(x)=\lfloor bx/m\rfloor$. For $x+y=s$ the carry $q(s)-q(x)-q(y)$ is one exactly when $bx\bmod m>bs\bmod m$. For coprime $b,m$, as $x$ ranges over a complete residue system, the sum is constant exactly when $bs\equiv-1\pmod m$ (try $b=10,m=7$). A shorter range can miss the change. Under $x_{t+1}=bx_t\bmod m$, the first $k$ quotients spell $\lfloor b^kx_0/m\rfloor$ in base $b$. They separate all $m$ starts exactly when $b^k\ge m$, by spacing and counting. Thus two places suffice for base five at width seven but fail for base two.
   - *Count the diagonal.* The two floor sums over $1\le x<m$ and $1\le y<b$ count the interior rectangle, with $d-1$ points counted twice where $bx=my$ and $d=\gcd(m,b)$. Thus $\sum_x q(x)+\sum_y\lfloor my/b\rfloor=(m-1)(b-1)+d-1$. For the [floor matrix inverse](grammar_scripts_and_operator_dissolution.md#floor-inverse) take differences before inverting the divisor sum.
   - *Keep the sign.* At $(m,b)=(7,10)$ the quotient list is $0,1,2,4,5,7,8$, so $q(q(3))=5\ne4$. Among 42 ordered pairs of different inputs, eight sums have two realizations, five have four and one has six. Adding the signed difference $q(y)-q(x)$ recovers both entries by addition and subtraction followed by exact division by two. Which part fails if a quotient repeats?
   - *Change the reference.* For integer roots $u_i$ replace the $N$ roots by $Nu_i-\sum_j u_j$. For a prime $p\nmid N$ this is an invertible change modulo every $p^k$. The monic product has the same fixed-divisor valuation at $p$. For $p\mid N$ the transformed roots all coincide modulo $p$, so an integer outside that class gives valuation zero. On $(0,1,2,3)$ the fixed divisor drops from 24 to 3. Both polynomials still have coefficient content one. Compare [the gap calculation below](#rational-gaps).
2. **Remainder Dual (`MOD`) — Four-Point Stencil $\Xi$, Sequence Rotation Fields & Quotient Auto-Namer:**
   - *Four-point reading.* Put $F(u)=\lfloor(u+h)/m\rfloor$ and $\Xi(u,v,w)=F(u)-F(v)+F(w)-F(u-v+w)$. Then $\sum_{j=1}^{m-1}\Xi(u,v,v+j)=((v+h)\bmod m)-((u+h)\bmod m)$. Sum the two floor profiles over a full period. The sign reverses when $u,v$ exchange places.
   - *Rotation fields.* For prime $q$ and primitive root $b$ modulo $q$, keep all $q-1$ places of $(b^{q-1}-1)/q$ in base $b$. A cyclic shift multiplies by $b$ modulo $b^{q-1}-1$. One leading digit distinguishes the nonzero remainders for $q<b$. For $q>b$ and $q-1>b$ the pigeonhole principle rules that out. At $q=b+1$ the $q-1$ remainders give all $b$ digits, so this case also works. Compare the four uses of $\pi,\Pi$ (projection, product, circle ratio and the smooth-monoid poset containing 142857 and 999999 at indices 278 and 477) with [the divisor lattice](finite_geometry_and_cyclic_transfers.md).
   - *Two counts on the same staircase.* The strict count $G=\sum_{x=1}^{m-1}\lfloor(bx-1)/m\rfloor$ equals $((m-1)(b-1)-(\gcd(m,b)-1))/2$. The floor sum above includes the interior diagonal points. Only for coprime generators is $G$ the genus of the numerical semigroup. In [Q18](../pure_relations/verify.py) the four readings are the number of attained quotients, maximum fiber size, fixed-point count and divisor count of $m$. At $b=10$ adding $G$ resolves 30 tied groups for $2\le m\le128$. At 189 and 190 both signatures are $(10,19,1,8,846)$. The widths have zero and nine interior diagonal points respectively. [Which other fields suffice?](grammar_scripts_and_operator_dissolution.md#strict-count)
3. **Surviving Relation (`R`) & Section Fiber — Division Cube, Centering Precedence & Coboundary Shifts:**
   - *Two reflections.* Divide $dx+h=mV+P$ with $0\le d,x,h,P<m$. Summing $V$ over $h$ gives $dx$. Summing over the cube gives $(m(m-1)/2)^2=\sum_{k=1}^{m-1}k^3$. Reflect $h$ to $m-1-h$. With multiplier $m-d$, the new dividend is $m(x-V)+m-1-P$, so the sheets sum to $x$. This comparison admits multiplier $m$ when $d=0$. Stay inside the cube by using $m-1-d$ and the tail becomes $m-1-P-x$. A negative tail lowers the sheet sum to $x-1$ and adds $m$ to the remainder sum. Recombining the totals hides both changes. Compare [the same division in Dossiers](https://github.com/TheCosmicPattern/dossiers/blob/main/R/R_DOSSIER.md).
   - *Centering.* Exchanging subtraction of $\beta$ and scaling by $a$ changes the result by $(a-1)\beta$ up to the order of subtraction. For $\alpha\ne0,1$ over a prime field, $\alpha xy=\alpha^2xy$ exactly when $xy=0$. The seven primes from 3 through 19 give 880 failures and 143 successes.
   - *Dividing polynomials, barycentric eviction & section coboundaries:* Dividing polynomials $A(b) = (b-1, b+1, b^2+b+1, b^2-b+1)$ satisfy $A_0 + A_1 + A_3 = A_2$ and $P(u)P(v) = P(u\oplus v)P(u\mathbin{\&} v)^2$ across all `7,680` base-$2..31$ pairs (`b = 2` collapses `16 -> 6` values); barycentric item eviction satisfies $D_j = \mu_{-j} - \mu = \frac{b_j}{B - b_j}(\mu - V_j)$ with $\sum(B - b_j) D_j = 0$; changing section $s \mapsto s'$ shifts kernel coordinate $r(x; s') - r(x; s) = s(q(x)) - s'(q(x))$ by pure coboundary and transports carry via $O_s(a u, a h)$; and block Schur decomposition splits quadratic covariance $e^T C^{-1} e = e_I^T C_{II}^{-1} e_I + \tilde{e}_J^T S^{-1} \tilde{e}_J$.
4. **Evaluation Order, Half-Period XOR Shuttle & Turnaround Open Slot (`dv = 0`):**
   - *Order commutators:* On $\mathbb{Z}/2^k\mathbb{Z}$, modular addition matches bitwise XOR across all $u$ **if and only if** $d \in \{0, 2^{k-1}\}$; joining item $w$ shifts pairwise difference potential by $p_{S\cup\{w\}}(x) - p_S(x) = z(x) - z(w)$; and floor scaling obeys exact commutator $\lfloor bx/m\rfloor - b\lfloor x/m\rfloor = \lfloor b(x \bmod m)/m\rfloor$ (paired with curved 2-jet $a = J^{-1}(b - K[v,v])$, optical curl $b[U_2, U_1]$, $K_6$ `5 + 10 = 15` cut–cycle split, and singular block guard; for Collatz zero-constant/torque/Three-Rulers see [Collatz Affine Transport & Carry Order](collatz_affine_transport_and_carry_order.md)).
   - *Turnaround bar & open slot `VOID`:* On turnaround bar $(57 = 3 \times 19, 10)$, $10^s \bmod 57$ stays fixed at $1 \pmod 3$ while pairing modulo $19$ across half-period $s = 9$ ($r_s + r_{s+9} \equiv 0 \pmod{19}$); alternating cyclic permutation quotient sums telescope identically to **`2 q(u_0)`** for odd $m$ and cancel to **`0`** for even $m$; and open slot `VOID` ($\_\_\_\_$) preserves scale-valley alias fiber at $dv = 0$ (`(1/2,4,0,0), (1,2,0,0), (2,1,0,0)` collapse at $dv = 0$ yet separate at $dv \neq 0$).
5. **Balance, Standing Equilibrium & Multiplicative Linearizer:**
   - *Grid balance & cyclic carry inversion:* Four-direction grid balance obeys $\sum(m(q(x+d)-q(x)) - bd) = 0$ and diagonal/antidiagonal $\pm c$ carry duality; `[8,4,4]` codewords partition into zero-XOR `4`-seat blocks and antipodal mirrors `0xFF ^ c_i`; centered display $E(h) = m y(h) - d$ sums identically to `0`; and 6-digit cyclic decimal carry inverts in closed integer form $c_j = \frac{1}{999\,999}\sum_{k=0}^5 10^{5-k}(U_{j+k} - A_{j+k})$ symmetrically under $(U, A, c) \mapsto (27 - U, 9 - A, 2 - c)$.
   - *Equilibrium kernels & multiplicative `LOG` lattices:* Discrete potential kernel $T_+(s)$ holds universal unit inverse trace $\mathrm{tr}(T_+(s)^{-1}) = 1$ ([Heat-Flow Equipoise & Cavitation](heat_flow_equipoise_and_cavitation.md)), spinodal relaxation ratio cancels mode curvature ($V_{\mathrm{stat}}/\tau_{\mathrm{amp}} = \gamma\theta\lambda$), $10 \times 10$ deck $X + Y = J$ satisfies $\det X = +7, \det Y = -3, Y^{-1} = -X^{-1} + \frac{1}{21}J$ ([`Face V`](../axioms/source_substantiation.md)), and multiplicative `LOG` exponent lattices isolate action-quantum-free physical loops (`16/15` prefactor ratio; see [Physical Constants & Dimensional Incidence](physical_constants_and_dimensional_incidence.md)).

<a id="rational-gaps"></a>

**How many rational coordinates measure the same gaps?** The differences $g_i=e_{i+1}-e_i$ of $n\ge2$ measurements lose a common shift. Assume the errors $e_i$ are uncorrelated with variance one. The gap covariance $C$ has diagonal 2, adjacent entries $-1$ and other entries zero. At three sites, $P=C^{-1}=\frac13\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$. The product $PC=I$ compares $Pg$ with **the original gaps**. Comparing $Pg$ with itself gives $PCP^T=P$. Precision weighting changes the correlation from $-1/2$ to $+1/2$. Whitening would give zero and both variances one. This model asserts nothing about the distribution of prime gaps.

The fewest squares of rational linear forms whose sum is $g^TC^{-1}g$ is **$n-1$ for square $n$ and $n$ otherwise**. To see why, take partial sums starting at zero and subtract their mean, obtaining $z$. With $D$ the difference matrix we have $Dz=g$ and $\sum z_i=0$, so $z=D^TC^{-1}g$ since $DD^T=C$ and the only lost direction is constant. Thus $\sum z_i^2=g^TC^{-1}g$. Its rank requires at least $n-1$ squares.

With exactly $n-1$ squares the coefficient matrix $W$ satisfies $W^TW=C^{-1}$, equivalently $WCW^T=I$. The determinant of $C$ is $n$ by the recurrence $d_k=2d_{k-1}-d_{k-2}$ for size $k$, starting with $1,2$. Therefore $n\det(W)^2=1$ forces a square. Conversely if $n=s^2$, put $u_i=z_i+z_n/(s-1)$ for $i<n$. Expanding using $\sum_{i<n}z_i=-z_n$ gives $\sum u_i^2=\sum z_i^2$. Recover $z_n=\sum u_i/s$ and subtract the same shift to recover the other entries.

Try `Differential.gap_coordinates([1,1])` and `Differential.gap_coordinates([1,1,-1])`. Both give $(-1,0,1)$ and energy two. At three sites the coordinates sum to zero by construction. At four sites they have identity covariance, and the observed zero sum tells us that the last centered value was zero. Keep `sites` with the result. [Q17](../pure_relations/verify.py) tests the full forms, including mixed terms. It also checks the separate integer form $169x^2+9y^2$ at $(1,4)$ and $(2,3)$, giving 313 and 757. Positive coordinates exclude 5, 13 and 17.

- **Reason:** On an antidiagonal the remainders must add to the remainder of the sum, possibly plus one modulus. In the cube, $P$ visits every residue, so the inner reflection needs a carry in exactly $x$ phases. [F03](../pure_relations/verify.py) checks their positions.
- **Failing Twin:** Replacing $a + b$ with $a \oplus b$ when $a \mathbin{\&} b \neq 0$, halving $(m-1)(b-1)$ before subtracting $\gcd(m, b) - 1$ for even $(m, b)$, dropping $-c$ on `[8,4,4]` antipodal flip `c -> 2 - c`, or applying odd-modulus alternating telescoping to even $m = 6$ fails immediately.

---

## 2. Twenty Symbolic Operators & Exact 7-Bit Complement Channels

**Generating Core Faces**: [`Relational Whole`](../axioms/relational_whole.md) (`Face I`, Axiom I.5), [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`).
**Space Bridged:** Between flat 7-bit ASCII operator encodings and their bitwise complements (`0x7F ^ c`), showing how arithmetic addition and exponentiation carry exact overlap defects (`a & b`) hidden by flat symbol tables.

Seven-bit complementation sends $c$ to $127-c$ and the number of set bits to its complement in seven. Only inputs from `0x25` through `0x3E` land in ASCII A through Z. The table includes two punctuation marks paired with one another, a control character, a space and an at-sign.

| Operator | Hex | 7-Bit Mirror | Hex | Operator | Hex | 7-Bit Mirror | Hex |
|---|---|---|---|---|---|---|---|
| `(` | `0x28` | `W` | `0x57` | `,` | `0x2C` | `S` | `0x53` |
| `-` | `0x2D` | `R` | `0x52` | `:` | `0x3A` | `E` | `0x45` |
| `+` | `0x2B` | `T` | `0x54` | `<` | `0x3C` | `C` | `0x43` |
| `*` | `0x2A` | `U` | `0x55` | `>` | `0x3E` | `A` | `0x41` |
| `/` | `0x2F` | `P` | `0x50` | <code>&#124;</code> | `0x7C` | `ETX` | `0x03` |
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

To compare flat notation with two-dimensional placement, give the sixteen extended Hamming words the following roles. The words have weights 0, 4 or 8 and minimum distance four. The code gives the complement pairs. Assigning a role such as superscript also needs a convention for reading the page.

| Partition | Codewords (Hex) | Channel XOR | 2D Spatial Meaning Generated From 1D Operator Absence |
|---|---|---|---|
| `1` | `0x00` | `0x00` | Lower ground baseline (`0000`) |
| `3` | `0x17, 0x2B, 0x3C` | `0x00` | **Channel 1 — Juxtaposed Adjacency** ($3x$: implicit multiplication without `*`) |
| `4` | `0x4D, 0x5A, 0x66, 0x71` | `0x00` | **Channel 2 — Horizontal Binding / Fraction Bar** ($\kappa R = 1$: quotient bar & grouping) |
| `4` | `0x8E, 0x99, 0xA5, 0xB2` | `0x00` | **Channel 3 — Contravariant Superscript** ($x^k$: raised exponent / iterate order) |
| `3` | `0xC3, 0xD4, 0xE8` | `0xFF` | **Channel 4 — Covariant Subscript & Open Slot** ($x_i$, $\_\_\_\_$: lowered index / unfilled slot, closed by `0xFF`) |
| `1` | `0xFF` | `0xFF` | **Channel 5 — Enclosing Frame & Width Lift** (`1111`: global delimiter closing Channel 4 via `0xFF ^ 0xFF = 0`) |

[Plain intersection](../shipping_pack/F1_16_LIES.md) produces 28 distinct non-codewords in seven places and 36 in eight. Together with the original 16 words, the images have sizes 44 and 52. Now encode $x$ by $(x,\bar x)$ and take the two intersections separately. Retain a pair of outputs only if one is the complement of the other.

- **Reason:** $(x\mathbin{\&}y)\oplus(\bar x\mathbin{\&}\bar y)=\overline{x\oplus y}$. All bits are one exactly when $x=y$. Thus every retained output is a valid pair. This test refuses **all** distinct inputs, including those whose ordinary intersection is a codeword.
- **Failing Twin:** Compare zero with a nonzero word. Their ordinary intersection is zero. The two-channel result fails the complement test. A notation can likewise leave $x^k$ and $x_k$ indistinguishable when both are printed as `xk`.

---

## 4. Coset-Leader Projective 2-Cocycle, $S_7$ Dichotomy, $\mathrm{SO}(3, \mathbb{Q})$ Curvature & Covers

**Generating Core Faces**: [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).
**Space Bridged:** Between binary parity kernels over $\mathbb{F}_2$ (`30` kernels, `172` subspaces) and rational orthogonal projectors over $\mathbb{Q}$ (`840 x 6`), and between commutative axis sums (`(0, 0, 0)`) and non-abelian $\mathrm{SO}(3, \mathbb{Q})$ loop holonomy (`trace 0 != 3`).

1. **Coset-Leader Projective 2-Cocycle & Three-Body Center Triple:** With minimal-weight `[7, 4, 3]` section $\ell(0) = 0, \ell(s) = 2^{s-1}$ ($1 \le s \le 7$), the leader 2-cocycle $\kappa(s, t) = \ell(s) \oplus \ell(t) \oplus \ell(s \oplus t)$ lands strictly inside $\ker H$, emits exact weight-`3` projective lines across all `42` distinct nonzero pairs, obeys associative 2-cocycle closure across all `512` triples, and distributes total syndrome weight uniformly (`192 = 16 x 12`). Simultaneously, `(7, 93, 120)` obeys `7 ^ 120 = 0x7F`, pairwise Hamming distances `(7, 4, 3)`, and disjoint radius-1 coverage (`3 x 8 = 24`).
2. **Exact $S_7$ Permutation Dichotomy Over $\mathbb{F}_2$ vs. $\mathbb{Q}$:** Under all `7! = 5,040` column permutations of $H_7$:
   - *Over $\mathbb F_2$*, the 5,040 permutations give 30 kernels, each fixed by 168 permutations. Including the empty intersection (the ambient space), single kernels and intersections of two gives $1+30+105+35+1=172$ spaces. [Q23](../pure_relations/verify.py) checks closure under further intersection. The all-ones line belongs to every kernel.
   - *Over $\mathbb{Q}$*: generic orthogonal projector squared norms $\|P_\sigma z\|^2 = \|z\|^2 - \frac{1}{8}(4\|H_\sigma z\|^2 - (\mathbf{1}^T H_\sigma z)^2)$ take **`840`** distinct values of exact multiplicity **`6`** ($5,040 = 840 \times 6$ from $3!$ row swaps).
3. **Float-Free Rational $\mathrm{SO}(3, \mathbb{Q})$ Curvature, Discrete-Convex Minimizers & Covers $W(r, n, k)$:**
   - Mapping rational vectors $u \in \mathbb{Q}^3$ via $R(u) = (I + S(u))(I - S(u))^{-1} \in \mathrm{SO}(3, \mathbb{Q})$, traversing the four-step $90^\circ$ loop $(R_x, R_y, R_x^{-1}, R_y^{-1})$ gives zero commutative axis vector sum `(0, 0, 0)` while retaining nonzero holonomy $H \neq I_3$ of trace **`0 != 3`** (cographic cut-distance decoder detailed in [Grammar Scripts & Operator Dissolution](grammar_scripts_and_operator_dissolution.md) §3).
   - Among integer profiles of length $m$ with given sum $u$, pairwise squared spread is smallest when entries differ by at most one. Moving one unit from a larger entry to a smaller one reduces the sum of squares if the gap exceeds one. Writing $u=mq+r$, $0\le r<m$, the $r$ high entries can occupy any $r$ places. Only with the additional requirement of nonincreasing order is $\Phi_m(u)_h=\lfloor(u+m-h)/m\rfloor$, $1\le h\le m$, the unique minimizer. All placements give $r(m-r)$.
   - **Which cuts cancel?** For $s\ge1$ place $k$ separators in a word of length $s$. Count the other marks in the $k+1$ intervening runs, allowing zeros. At each cut after a run subtract the count to the right from that to the left. Reversal pairs all internal cuts with their negatives across the full family. Each word contributes $s-k$ at its final cut. Their sum is $s\,2^{s-1}$ since any one of the $s$ places can supply a counted mark, with every other place free. Compare [F16](../pure_relations/verify.py) and [the entire slice](https://github.com/TheCosmicPattern/dossiers/blob/main/CONCEPTS/SLICE_LIFECYCLE_OPENER_DEVOLVER_AND_MUTUAL_NOT_COVERS_DOSSIER.md).
   - For row-column covers use [Face I](../axioms/relational_whole.md). If $B_k(j)$ counts subsets of $j$ columns of size divisible by $k$, excluding unused columns gives $W(r,n,k)=\sum_{j=0}^n(-1)^{n-j}\binom nj B_k(j)^r$. The second identity in Face I counts the union of the two sets of used columns.

- **Reason:** $\mathrm{GL}(3, 2)$ (order `168`) stabilizes binary kernels over $\mathbb{F}_2$ whereas only the $3! = 6$ row permutations fix the rational projector $P_\sigma$ over $\mathbb{Q}$; inverse rotations negate extracted axis vectors $u(R^{-1}) = -u(R)$ so commutator loops sum to `0` linearly while retaining curvature trace `0 != 3`.
- **Failing Twin:** Dropping $\kappa(s, t)$ in two-hop composition misses coset agreement across all `42` nonzero distinct pairs, equating $5,040/168 = 30$ binary kernels with rational orthogonal projectors (`840 x 6`), or summing commutative axis vectors on $(R_x, R_y, R_x^{-1}, R_y^{-1})$ loses curvature trace `0 != 3`.

---

## 5. Nine Primordial Cleave Families & One Poly-Epimorphic Boundary

**Generating Core Faces**: [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Residual Closure`](../axioms/residual_closure.md) (`Face IV`).
**Space Bridged:** The [workshop atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#navigating-across-charts-chains-and-primordial-cleaves) follows nine families through extrema and moments, quantization, parity, sign, symmetry, carry, incidence, prime valuations and minimal packings. Here is a test for when one reading can replace another.

Let the attainable records be $X$ and let $f$ be what we keep. Ask for $g$. A rule recovering $g$ on every record exists precisely when $f(x)=f(y)$ implies $g(x)=g(y)$ on $X$. Define the rule on each attained value by any representative. If a family of readings is available together, use their **joint** report. Applying the test to each separately can miss a successful reconstruction.

* In §1 the strict count alone leaves 189 and 190 together. The diagonal distinguishes them. Conversely, the presence of a diagonal alone leaves many widths possible. A missing observation makes neither assertion. Compare [zero and absence](../terminology/GLOSSARY.md#13-negation-zero-absence-bounds--support-splits-8-disjoint-categories--complements).
* All pairwise score differences survive a common translation. The sum can pass through zero. At the very instant the sum of $(-1,1)$ vanishes, its squared length is two, entirely in the contrast direction. Recovering a sign needs the relevant reference. Reporting a nearest value $z$ likewise leaves its entire cell $\{u:\mathrm{RN}_p(u)=z\}$ subject to the specified tie rule. Even a displayed zero may retain a sign.
* In §3 the complement test succeeds at the price of discarding every unequal pair. In §4 knowing the count 30 leaves the actual code open. [Six shared planes](https://github.com/TheCosmicPattern/prismatic-lens/blob/main/CHECKED.md#what-can-two-relabelings-tell-us-together) can identify a matching and two codes up to exchange. The 105 matchings and the two regular 14-simplices come from that particular incidence.

**What if the next action depends on the result?** Keep the same value of $f$ and compare which actions remain possible, then whether their effects lead to the same new readings. [Face I](../axioms/relational_whole.md#can-the-direction-of-a-question-save-a-visit) changes the allowed directions. Three questions can still suffice, but the last may now depend on earlier answers.

- **Reason:** If the action changes what can occur, reestablish the admitted domain and the correspondence of occurrences before applying the test again. [Sharing a thermal conductance](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-conditions-are-actually-shared) changes joint existence. A [moving projection](../axioms/residual_closure.md#when-the-conditions-participate-in-the-return) brings the internal block into its derivative.
- **Failing Twin:** A sum of reflected quotients can pass at one phase and fail at the next. At width seven, multiplier two and input three, compare phases one and zero under the two reflections in §1. The quotient and remainder together still reconstruct each dividend.
