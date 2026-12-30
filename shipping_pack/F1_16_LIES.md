# Sixteen mathematical traps you can test in Python

Run each block on its own with the Python 3 standard library. Inspect `witness` or print it. Each calculation returns a result you can compare with the [corresponding diagnostic](../atlas/MISUNDERSTANDINGS.md) in `python3 -B -m pure_relations --explain-misunderstandings all`. The checks inside the examples also run with `-O`.

---

## Lie #1 (`M01`): "Binary or Decimal Digit Summaries Preserve the Order Identity of Integers"

Take the first 128 positive odd integers. Their binary digit sums have eight values. Ternary sums have five. Even the two together have just 27 pairs. Now count which larger integers $y$ land below $x$’s image under the shortcut Collatz step. Larger odd inputs have larger images. The successful even inputs are $x+1,x+3,\ldots,3x-1$. Their count recovers $x$ exactly.

```python
def digits(n, base):
    if n == 0:
        return 0
    q, r = divmod(n, base)
    return r + digits(q, base)
odds = range(1, 256, 2)
both = {(digits(x, 2), digits(x, 3)) for x in odds}
if any(tuple(digits(x,b) for b in (2,3,10)) != (3,3,10) for x in (19,37)):
    raise ArithmeticError("lost shared digit sums")
step = lambda y: (3*y+1)//2 if y % 2 else y//2
counts = [sum(step(y) < step(x) for y in range(x+1, 3*x+2)) for x in odds]
if counts != list(odds) or (len({a for a,b in both}), len({b for a,b in both}), len(both)) != (8,5,27):
    raise ArithmeticError("digits or inversions")
witness = {"pure_order_inv_sum": sum(counts), "joint_s2_s3_classes": len(both)}
```

Even adding the decimal digit sum leaves 19 and 37 tied. Their inversion counts are 19 and 37. The counts over the example sum to $128^2$. The inversion argument covers every positive odd input. It uses one step and gives no termination bound.

---

## Lie #2 (`M02`): "Discarding Overflow Carries Only Affects Display Width"

In eight-bit two’s complement, signed residues range from $-128$ to $127$. Negating $-128$ leaves the same displayed value. Keep $x=256w+r$ in that range for $r$.

```python
def parts(x):
    w, u = divmod(x+128, 256)
    return w, u-128
x = -128
w, r = parts(-x)
if parts(x) != (0,-128) or (w,r) != (1,-128):
    raise ArithmeticError("negation carry")
witness = {"negated_exact_value": 256*w + r, "retained_neg_carry_kappa": w}
```

Modular negation is still an involution. The signed residue alone cannot distinguish the two integers. Their winding numbers do.

---

## Lie #3 (`M03`): "If Every Pair of Variables Has a Valid Positive Correlation Matrix, the Trio Is Globally Consistent"

For three standardized variables with pairwise correlation $-3/5$, every pair is feasible. The variance of their sum would be $3+6(-3/5)=-3/5$. No three such variables coexist.

The [workshop](https://thecosmicpattern.github.io/TheCosmicPattern/#trioPaneSchur) asks about **four** signals. Three predictors have common correlation $\rho=-1/5$. A proposed unit-variance target $T$ has correlation $c>0$ with each, where $c^2=32/125$. Keep $T$ in each comparison. With $m$ predictors write $C_m=(1-\rho)I_m+\rho J_m$ with $J_m$ all ones, and $b=c\mathbf1_m$. The eigenvalue along the sum is $1+(m-1)\rho$ and the others are $1-\rho$, all positive. The proposed residual variance is the scalar

$$S_m=1-b^\top C_m^{-1}b=1-\frac{mc^2}{1+(m-1)\rho}.$$

Each target-plus-pair matrix is $3\times3$ and gives $9/25$. The full $4\times4$ matrix gives $-7/25$. With $c^2=1/5$ instead, all three predictors together determine $T$ exactly in mean square.

```python
from fractions import Fraction as F
def residual(m, c2):
    return 1 - m*c2/(1 + (m-1)*F(-1, 5))
pair, triple = (residual(m, F(32,125)) for m in (2,3))
if (pair, triple, residual(3, F(1,5))) != (F(9,25), F(-7,25), 0):
    raise ArithmeticError("target residuals")
witness = {"schur_2way_all_positive": pair, "schur_3way_joint_negative": triple}
```

### What do B and C miss together?

At $c^2=1/5$, $T=(A+B+C)/\sqrt{9/5}$. Projecting $T$ onto $A$ alone explains one fifth of its variance. Withdrawing $A$ from all three costs **half**. The part of $A$ orthogonal to $B,C$ is $R_A=A+(B+C)/4$, with squared length $9/10$. Restoring $A$ returns $R_A/\sqrt{9/5}$ to the prediction. Reversing $T$ reverses both projections and preserves both squares.

For a selection $S$ of predictors $P$, write $F(S)$ for its span and $H=F(P)$. The directions missed by the remaining predictors are $N(S)=H\cap F(P\setminus S)^\perp$. Thus

$$T=P_{F(P\setminus S)}T+P_{N(S)}T+(T-P_HT).$$

The squared length of the middle term is the loss on withdrawal. Taking the complementary null again returns $H\cap N(P\setminus S)^\perp=F(S)$. This uses all selections. Two identical signals each lose nothing alone. Together they lose the entire prediction.

For linearly independent columns $X$ with Gram matrix $G$, the columns of $XG^{-1}$ pair to the identity with $X$. Those in $S$ span $N(S)$ by dimension and orthogonality. Their Gram matrix is $G^{-1}$ and repeating the operation returns $X$. Here the normalized $R_A,R_B,R_C$ have mutual correlation $-\rho/(1+\rho)=1/4$ and squared target coupling $c^2(1-\rho)/((1+\rho)(1+2\rho))=1/2$. Each alone now explains half. Removing one costs a fifth. These projections require a realizable joint table.

### How many signals were actually tested?

Take $n\ge2$ standardized predictors with $-1/(n-1)<\rho<1$. The formula for $S_m$ gives positive residuals for all proper selections and a negative one for the full set exactly when

$$\rho+(1-\rho)/n<c^2<\rho+(1-\rho)/(n-1).$$

The gap has width $(1-\rho)/(n(n-1))$. At its upper endpoint the largest proper selections give zero. At the lower endpoint even the full set works.

The numbers $9/25,-7/25$ leave **every positive smaller count $k$ possible**. The ratio $(1-S_{k+1})/(1-S_k)=2$ forces $(k+1)(1+(k-1)\rho)=2k(1+k\rho)$, giving

$$\rho=-\frac{k-1}{k^2+1},\qquad c^2=\frac{32}{25(k^2+1)}.$$

Conversely the two sum eigenvalues are $2k/(k^2+1)$ and $(k+1)/(k^2+1)$. Substitution gives both residuals. Every proper principal submatrix is positive definite and the full proposal has one negative direction by completing the square. The [two orthogonal predictors](../relations/polytemporal_retiming_plural_jitter_and_differential_upgrades.md) with $c=4/5$ give $k=1$. The slider above gives $k=2$. A single-predictor residual supplies $k^2=32/[25(1-S_1)]-1$ in this family. It leaves the common sign open.

### What if the named signals stay fixed?

Keep the complete proposed table on $T$ and $m\ge1$ named signals in the example with $m+2$ predictors. The two hidden predictors can be replaced by **any number $h\ge2$**. Keep only the common full and single-deletion residuals, without a list of identities that gives away the count.

Build the inverse predictor matrix $K$ with diagonal 1. Put $a=m/(2(m+1))$ off the diagonal when at least one index is named. Inside the hidden block use $b=(h(1+a)/2-1)/(h-1)$. Set $G=K^{-1}$, $\beta_i=4/5$ and $c=G\beta$. Standardize the predictors in $G$ and scale their couplings to $T$ accordingly. This changes no residual.

For named coordinates $u$ and hidden coordinates $v$ with sum $t$, the hidden contribution to the quadratic form of $K$ is

$$(1+a)t^2/2+(1-b)\sum_j(v_j-t/h)^2.$$

The cross term is $2at\sum_i u_i$. At fixed $u,t$ the minimum occurs at equal hidden coordinates and is independent of $h$. At $h=2$ the full matrix has common off-diagonal $a$ and is positive definite. Since $1-b>0$, all the enlarged matrices are positive definite.

For any $w$ constant on the hidden block, the maximum of $2w^\top z-z^\top Kz$ is $w^\top G w$ and is independent of $h$ by the same calculation. Use sums and differences of named unit vectors and $\beta$ to recover the named block, its couplings and $\beta^\top G\beta$. At $h=2$ the row sum of $K$ is $(m+2)/2$, giving $\beta^\top G\beta=32/25$. Inverting and standardizing gives the example at $k=m+1$.

**Which withdrawal reveals the count?** The full minimum of $1-2c^\top z+z^\top Gz$ occurs at $\beta$ and equals $-7/25$. Requiring $z_i=0$ changes the minimizer by $-\beta_i K e_i/K_{ii}$. The increase is $\beta_i^2/K_{ii}=16/25$. Every single deletion gives $9/25$. More generally, for positive definite $G$, all single deletions pass strictly while the full proposal fails exactly when

$$0<c^\top G^{-1}c-1<\min_i\frac{((G^{-1}c)_i)^2}{(G^{-1})_{ii}}.$$

Remove two hidden predictors together. The minimizing change is $-4K(e_i+e_j)/(5(1+b))$. It zeros both entries and its image under $G$ vanishes on every remaining coordinate. The increase is $32/[25(1+b)]$. Since $b=(1+a)/2-(1-a)/(2(h-1))$ increases strictly, **this one pair reveals $h$**. A pair involving a named predictor uses $a$ instead and reveals nothing further about $h$. [Probe P31](../verification/probes.py) checks these withdrawals by inverting the remaining matrices directly.

---

## Lie #4 (`M04`): "`False`, `0`, and Missing Values Can Share One Equality Class Without Corrupting Keys"

In Python, `False == 0` and `True == 1`. Equal dictionary keys overwrite the existing value. When the distinction matters, retain the type at the lookup. Here the keys are individual scalars or the empty tuple.

```python
entries = [(False, "off"), (0, "count"), ((), "empty"), (None, "missing")]
raw = dict(entries)
typed = {(type(k), k): v for k,v in entries}
if raw[False] != "count" or len(raw) != 3 or len(typed) != 4:
    raise ValueError("key identity")
witness = {"false_fiber_size": sum(t is bool and k is False for t,k in typed),
           "zero_fiber_size": sum(t is int and k == 0 for t,k in typed)}
```

For compound keys repeat the test inside each tuple. A type tag on the outer tuple alone still equates `(False,)` with `(0,)`.

---

## Lie #5 (`M05`): "A Non-Commuting Obstruction Invalidates Inner-Product Positivity, and Dual Rules Balance at Midpoints"

The Pauli matrices $X,Z$ anticommute, yet $I,X,Y,Z$ are orthonormal for the normalized Hilbert–Schmidt product. In a separate affine comparison the two defect factors are $c/2$ and $(q-c)/2$. For $q=3$ the product vanishes at either endpoint and is largest at $c=3/2$.

```python
from fractions import Fraction as F
P = [((1,0),(0,1)), ((0,1),(1,0)), ((0,-1j),(1j,0)), ((1,0),(0,-1))]
def mul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0,1)) for j in (0,1)) for i in (0,1))
def inner(A,B):
    return sum(x.conjugate()*y for a,b in zip(A,B) for x,y in zip(a,b))/2
if mul(P[1],P[3]) != tuple(tuple(-x for x in r) for r in mul(P[3],P[1])):
    raise ArithmeticError("commutator")
if any(inner(a,b) != int(i == j) for i,a in enumerate(P) for j,b in enumerate(P)):
    raise ArithmeticError("Gram entry")
defect = [c*(3-c)/4 for c in (F(0),F(3,2),F(3))]
if defect != [0,F(9,16),0]:
    raise ArithmeticError("affine defect")
witness = {"affine_midpoint_c3_over_2_defect_prod": defect[1]}
```

Changing the phases of $X,Z$ cannot make them commute. This obstruction to splitting and the sign of a Gram matrix answer different questions.

---

## Lie #6 (`M06`): "If a Partial Sum Exceeds `1` and Every Term Was Exact, the Limit Exceeds `1`"

A partial sum $101/100$ and an absolute tail bound $1/10$ put the total in $[91/100,111/100]$. Can it equal one?

```python
from fractions import Fraction as F
S, theta = F(101,100), 1
def compare(bound):
    if S-bound > theta:
        return "POSITIVE"
    return "NEGATIVE" if S+bound < theta else "AMBIGUOUS"
results = [compare(b) for b in (F(1,10),F(1,100),F(1,200))]
if results != ["AMBIGUOUS","AMBIGUOUS","POSITIVE"]:
    raise ArithmeticError("strict comparison")
witness = {"truncation_enclosure_status": results[0]}
```

At bound $1/100$ the interval touches one. The exact partial sum still cannot certify strict excess. Even finite intersections need care. In $(0,1]$, the relatively closed sets $(0,1/n]$ have every finite intersection nonempty and the whole intersection empty.

---

## Lie #7 (`M07`): "Bitwise Complement `~x` and Arithmetic Negation `-x` Commute"

Complement sends $x$ to $-1-x$. Negate after complementing and get $x+1$. Reverse the order and get $x-1$. The difference is two. At width one it vanishes modulo two, so the operations actually commute there.

```python
def differences(width):
    return sorted({(-(~x) - ~(-x)) % (1 << width) for x in range(1 << width)})
if differences(1) != [0] or differences(4) != [2]:
    raise ArithmeticError("commutator")
witness = {"neg_comp_minus_comp_neg_mod16": differences(4)}
```

A logical negation, a set complement and an integer operation each need a specified domain.

---

## Lie #8 (`M08`): "Observational Conditioning $P(Y \mid X)$ Equals Causal Intervention $P(Y \mid \mathrm{do}(X))$"

Suppose $Z$ is a valid adjustment set for the effect of $X$ on $Y$. Among those with $X=1$ the two strata have sizes 4 and 16. In the population they have equal size. The rates of $Y=1$ in the selected groups are $3/4$ and $4/16$.

```python
from fractions import Fraction as F
counts = {(0,0,1):8,(0,0,0):8,(0,1,1):3,(0,1,0):1,(1,0,1):0,(1,0,0):4,(1,1,1):4,(1,1,0):12}
size = [sum(v for (z,x,y),v in counts.items() if z == k) for k in (0,1)]
treated = [counts[k,1,0]+counts[k,1,1] for k in (0,1)]
obs = F(sum(counts[k,1,1] for k in (0,1)), sum(treated))
adj = sum(F(size[k],sum(size))*F(counts[k,1,1],treated[k]) for k in (0,1))
if (obs,adj,adj-obs) != (F(7,20),F(1,2),F(3,20)):
    raise ArithmeticError("stratum weights")
witness = {"obs_P_y_given_x": obs, "do_P_y_given_do_x": adj}
```

The table supplies both computations. The causal interpretation needs the assumed adjustment conditions. A column computed from the outcome cannot independently establish them.

---

## Lie #9 (`M09`): "If $E x = 2 y$ Solves Over $\mathbb{Z}$ and $E z = y$ Solves Over $\mathbb{Q}$, Then an Even Integer Lift $x \in 2\mathbb{Z}^n$ Exists"

For $E$ with rows $(1,1),(1,3)$ and $y=(1,2)$, the two coordinates of $Ez$ differ by $2z_2$. The target difference is odd. The doubled target has an integer solution, yet halving it leaves the integer lattice.

```python
from fractions import Fraction as F
def E(a,b):
    return a+b, a+3*b
z = (F(1,2), F(1,2))
if E(1,1) != (2,4) or E(*z) != (1,2):
    raise ArithmeticError("doubling")
witness = {"solves_Ex_eq_2y_in_Z": E(1,1) == (2,4),
           "even_lift_in_2Z_possible": (2-1) % 2 == 0}
```

The Smith factors are 1 and 2. The second divisibility condition disappears over the rationals.

---

## Lie #10 (`M10`): "Zero Parity Syndrome Guarantees Clean Transmission, and Bitwise AND Closes Linear Codes"

For the seven-bit Hamming code the syndrome is the XOR of the labels of the set bits. Moving to another codeword leaves the syndrome zero. Any pair of codewords can be added by XOR, but bitwise AND produces 28 distinct invalid words. Complementary inputs always give zero under AND. So do disjoint inputs, including the all-zero pair.

```python
from functools import reduce
from operator import xor
def syndrome(w):
    return reduce(xor, (i for i in range(1,8) if w >> (i-1) & 1), 0)
words = {w for w in range(128) if not syndrome(w)}
bad = {a & b for a in words for b in words} - words
if len(words) != 16 or len(bad) != 28 or any(a ^ b not in words for a in words for b in words):
    raise ArithmeticError("code closure")
if syndrome(7) or any(syndrome(1 << i) == 0 for i in range(7)):
    raise ArithmeticError("one changed bit versus three")
witness = {"raw_and_false_words_on_743": len(bad)}
```

[Rerun the intersection with positions hidden](https://github.com/TheCosmicPattern/Rubicon/blob/main/HORIZON_AND_EVERSION.md). In a different example, joining `["ab","c"]` and `["a","bc"]` gives `"abc"` both ways. Transmitting the cut position distinguishes the two. Framing by delimiters such as FS, GS, RS and US requires reserving or escaping them.

---

## Lie #11 (`M11`): "Coordinate Difference `t2 - t1` Measures Elapsed Path Extent, and Zero Node Motion Fixes the Barycenter"

The walk $0,3,-1,0$ returns to its start after eight units of travel. Can the average position change even if **no** point moves?

```python
from fractions import Fraction as F
path = [0,3,-1,0]
travel = sum(abs(b-a) for a,b in zip(path,path[1:]))
center = lambda w: sum(i*mass for i,mass in enumerate(w))
shift = center([0,F(1,2),F(1,2),0]) - center([1,0,0,0])
if (path[-1]-path[0],travel,shift) != (0,8,F(3,2)):
    raise ArithmeticError("path and weights")
witness = {"closed_loop_path_extent": travel, "moving_frame_barycenter_shift_dx0": shift}
```

The points remain at $0,1,2,3$. Only the weights move. For differentiable normalized weights the derivative of the center $b$ includes $\sum_i\dot w_i(x_i-b)$ as well as $\sum_i w_i\dot x_i$.

---

## Lie #12 (`M12`): "Zero Cycle Curl Guarantees Zero Edge Drift, and Area-Preserving Maps Preserve Angles"

Add 100 to the potential at site 1 only. The change cancels along every closed walk because each arrival at 1 has a corresponding departure. Even the three independent triangles through site 0 report zero. Which edges now exceed 20 in absolute value?

```python
from itertools import combinations
values = [0,5,-2,11]
values[1] += 100
rise = {(i,j): values[j]-values[i] for i,j in combinations(range(4),2)}
if any(rise[0,i]+rise[i,j] != rise[0,j] for i,j in combinations(range(1,4),2)):
    raise ArithmeticError("triangle")
bad = [k for k,r in enumerate(rise.values()) if abs(r)>20]
if bad != [0,3,4]:
    raise ArithmeticError("edge bounds")
witness = {"violated_k4_edges": bad}
```

In lexicographic edge order the failures are 01, 12 and 13. To test angles, apply diagonal scaling $(2,1/2)$ to $(1,1),(1,-1)$. The determinant is one but the new dot product is $15/4$.

---

## Lie #13 (`M13`): "Two Subsystems With the Same Static Schur Complement Have the Same Dynamic Memory"

Write $K$ with rows $(a,c),(c,d)$ and let $(\dot x,\dot y)=-K(x,y)$ in column notation. Eliminate the single interior coordinate $y$. The stiffness $S=a-c^2/d$ is the same for the two matrices below. The [past position and past velocity](../relations/time_timing_rhythm_and_coupled_choreography.md#memory) enter with different kernels. Which one are you measuring?

```python
from fractions import Fraction as F
def initial(a,c,d):
    shift = F(c*c,d)
    return a-shift, c*c, shift
two = initial(3,-1,2)
eight = initial(F(9,2),-4,8)
if two != (F(5,2),1,F(1,2)) or eight != (F(5,2),16,2):
    raise ArithmeticError("stiffness, position kernel, velocity kernel")
witness = {"schur_K2_static_E1": two[0], "schur_K8_static_E2": eight[0],
           "position_kernel_at_zero": (two[1],eight[1]),
           "velocity_kernel_at_zero": (two[2],eight[2])}
```

Both kernels decay as $e^{-dt}$. At zero lag the position coefficients differ by a factor of sixteen and the velocity coefficients by four. You can even keep the static shift fixed. Take $a=3$ and $(c^2,d)=(1/2,1),(2,4)$. Both velocity kernels start at $1/2$, yet their rates differ.

---

## Lie #14 (`M14`): "Positive Diagonal Moment Blocks and $L_1 \ge 0$ Certify Global Positivity"

A nonnegative measure of total mass zero has zero first moment. The signed measure $-2\delta_1+\delta_2+\delta_3$ violates this implication even though both diagonal entries of its moment matrix are nonnegative.

```python
from fractions import Fraction as F
atoms = [(1,-2),(2,1),(3,1)]
s0,s1,s2 = (sum(w*x**i for x,w in atoms) for i in range(3))
det = s0*s2 - s1*s1
if (s0,s1,s2,det) != (0,3,11,-9):
    raise ArithmeticError("moment matrix")
witness = {"singular_boundary_cross_coupling_det": F(det)}
```

For a positive semidefinite block matrix the off-diagonal block $C$ must satisfy $\mathrm{im}(C)\subseteq\mathrm{im}(H_k)$ for the leading block $H_k$. Any cross term along a null direction could otherwise take either sign and dominate the quadratic term. [Compare the additional restrictions from later moments](https://github.com/TheCosmicPattern/notes/blob/main/notes/B3_SYMPY_CONFLUENT_AUDIT.md#positive-support-without-a-supplied-pole-count).

One Laguerre inequality can also pass everywhere while the next fails. Let $L_j(x)$ denote the coefficient of $y^{2j}$ in $f(x+iy)f(x-iy)$. Take $f(x)=x^3+x$. Then $L_1=(f')^2-ff''=3x^4+1$. At $x=0$ the product is $y^2(1-y^2)^2$, so $L_2(0)=-2$. [M14](../atlas/MISUNDERSTANDINGS.md#m14-single-edge-real-slices-single-laguerre-signs-and-uncoupled-diagonal-blocks) gives a different example with an even polynomial.

---

## Lie #15 (`M15`): "`float32` Preserves `+1.0` Against `2^24`, and Linear `(1 +- c)/2` Character Masks Handle Ramified Zero"

In this experiment **the loss at each addition is the measurement**. At $2^{24}$ adjacent larger binary32 numbers differ by two. Track the signed difference from the integer sum after each step. Under nearest-even rounding all three final values below occur.

```python
import itertools, struct
from fractions import Fraction as F
def losses(order):
    stored = exact = 0
    for term in order:
        exact += term
        stored = struct.unpack("!f", struct.pack("!f", stored+term))[0]
        yield exact - int(stored)
records = {p:tuple(losses(p)) for p in itertools.permutations((2**24,1,1,-2**24))}
if {2-r[-1] for r in records.values()} != {0,1,2}:
    raise ArithmeticError("addition order")
step = F(1, 2*86400*10**9)
selectors = lambda c: ((c*c+c)//2, (c*c-c)//2, 1-c*c)
if not (0 < step < F(1,2**32)) or [selectors(c) for c in (1,-1,0)] != [(1,0,0),(0,1,0),(0,0,1)]:
    raise ArithmeticError("lost half step or character zero")
witness = {"subnanosecond_step_days": step}
```

At the integer day 2,460,000 the binary64 spacing above it is $2^{-31}$ days. The half-nanosecond step above is smaller than half that spacing. As a separate fraction it remains available. For another exact distinction take a character $c\in\{-1,0,1\}$. At zero, $(1+c)/2$ assigns half weight. The selectors $(c^2+c)/2,(c^2-c)/2,1-c^2$ instead return $(0,0,1)$ and distinguish all three cases.

---

## Lie #16 (`M16`): "Case-Folding a Letter Is Always `ch ^ 0x20` Because `lower - upper == 32`"

Compare a single uppercase letter with its lowercase form. At Greek capital pi (U+03A0), adding 32 carries into bit 6. The integer difference stays 32 while XOR becomes 96. In $a+b=(a\mathbin{\mathrm{xor}}b)+2(a\mathbin{\&}b)$ the last term measures the overlap.

```python
def pair(ch):
    upper,lower = ord(ch),ord(ch.lower())
    return lower-upper,lower^upper
latin = [pair(chr(n)) for n in range(65,91)]
greek = [pair(c) for c in "ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ"]
if latin != [(32,32)]*26 or greek != [(32,32)]*15 + [(32,96)]*9:
    raise ArithmeticError("carry at Π")
if (ord("ς")-ord("Σ"),ord("ς")^ord("Σ")) != (31,97):
    raise ArithmeticError("final sigma")
if "ΟΣ".lower() != "ος" or "ς".casefold() != "σ":
    raise ArithmeticError("lowercase and case folding")
witness = {"greek_post_seam_0x60_count": greek.count((32,96))}
```

Final sigma is a separate comparison. A lone `Σ` becomes `σ` on lowercasing, while `ΟΣ` becomes `ος`. Case folding identifies both forms of lowercase sigma. A search can use that equivalence. Quoting what was actually written requires the original occurrence.
