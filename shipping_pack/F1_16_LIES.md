# 16 Silent Mathematical Traps in Code (With 5-Line Exact Counterexamples)

> **Standalone Guide (`M01–M16`):** Zero installs, zero external dependencies, vanilla Python 3 (`-O`-safe), standard mathematical terminology first, and every counterexample directly executable in under 10 lines. Each card corresponds 1-to-1 to `M01–M16` in [`../atlas/MISUNDERSTANDINGS.md`](../atlas/MISUNDERSTANDINGS.md) and `python3 -B -m pure_relations --explain-misunderstandings all`.

---

## Lie #1 (`M01`): "Binary or Decimal Digit Summaries Preserve the Order Identity of Integers"

Choosing one radix (base 2 or base 10) as a root representation feels neutral, yet digit-weight summaries collapse distinct integers many-to-one. On the first 128 odd integers $\{1, 3, \dots, 255\}$, binary popcount $s_2(x)$ collapses 128 numbers into `8` buckets and ternary digit sum $s_3(x)$ into `5` buckets (`27` joint pairs), whereas the pure downward inversion count under $f(x) = (3x + 1)/2$ (odd) / $x/2$ (even) is strictly 1-to-1 ($\operatorname{Inv}^{\mathrm{down}}(x) = x$, summing to $128^2 = 16{,}384$).

```python
odds = range(1, 256, 2)
s2 = {bin(x).count("1") for x in odds}
s3 = {sum(int(c) for c in __import__("functools").reduce(lambda a, _: (a[0] // 3, a[1] + str(a[0] % 3)), range(6), (x, ""))[1]) for x in odds}
inv_down = [sum(1 for y in range(x + 1, 3 * x + 2) if (y // 2 if y % 2 == 0 else (3 * y + 1) // 2) < (3 * x + 1) // 2) for x in odds]
assert len(s2) == 8 and len(s3) == 5 and all(v == x for v, x in zip(inv_down, odds)) and sum(inv_down) == 128**2
```

**Why it matters:** No single numeral base is an intrinsic foundation; check pure order and equivalence structure before compressing numbers into radix features.

---

## Lie #2 (`M02`): "Discarding Overflow Carries Only Affects Display Width"

Dropping wrap carries keeps integers inside fixed-width registers until boundary negation fails: in 8-bit two's complement, `-(-128)` wraps back to `-128`. Retaining the exact integer winding quotient `w` alongside the canonical residue `r = x % 256` makes negation exact across all of $\mathbb{Z}$ with carry $\kappa_s^-(-128) = +1$.

```python
wrap8 = lambda x: ((x + 128) % 256) - 128
assert wrap8(-wrap8(-128)) == -128          # fixed-width negation fails at -128
# Lossless sectioned representation: x = 256*w + r with r in [-128, 127]
w, r = divmod(-128 + 128, 256); r -= 128    # w = 0, r = -128
neg_x = -(256 * w + r)                      # exact +128 with zero wrap defect
assert neg_x == 128
```

**Why it matters:** Every lossless modular or quotient view is a triple `(quotient, section, residual)`; discarding the carry turns an invertible group operation into a silent collision.

---

## Lie #3 (`M03`): "If Every Pair of Variables Has a Valid Positive Correlation Matrix, the Trio Is Globally Consistent"

Many validation pipelines check pairwise covariance blocks ($2 \times 2$ minors) and assume the joint $3 \times 3$ matrix is positive semidefinite. Take the $3 \times 3$ equicorrelation matrix $C_F = (1 - \rho) I_3 + \rho J_3$ (where $I_3$ is the identity and $J_3$ is the all-ones matrix) at $\rho = -1/5$, bordered by a target vector $b = (c, c, c)^\top$ with $c^2 = v_0^2 = 32/125$ in the $4 \times 4$ block matrix $\bigl(\begin{smallmatrix} C_F & b \\ b^\top & 1 \end{smallmatrix}\bigr)$: every $2 \times 2$ principal subblock gives a strictly positive Schur residual (`+9/25`), yet the full $3 \times 3$ Schur complement $1 - b^\top C_F^{-1} b$ is strictly negative (`-7/25`).

```python
from fractions import Fraction as F
rho, v0_sq = F(-1, 5), F(32, 125)
schur_2way = 1 - 2 * v0_sq / (1 + rho)      # Fraction(9, 25)  > 0 (every pair passes)
schur_3way = 1 - 3 * v0_sq / (1 + 2 * rho)  # Fraction(-7, 25) < 0 (joint matrix is indefinite)
assert schur_2way == F(9, 25) and schur_3way == F(-7, 25)
```

**Why it matters:** Local pairwise checks miss 3-way frustration. Evaluate the full joint Schur complement or minimum eigenvalue whenever more than two correlated channels interact.

---

## Lie #4 (`M04`): "`False`, `0`, and Missing Values Can Share One Equality Class Without Corrupting Keys"

Dynamic languages equate `False == 0` and `True == 1` (`hash(False) == hash(0)`), silently merging boolean flags with integer counts inside dictionary keys and database joins. Typing every value by `(type(v), v)` keeps `False`, `0`, `()`, and out-of-scope sentinels strictly disjoint.

```python
raw = {False: "flag_off", 0: "count_zero"}
typed = {(type(k), k): v for k, v in [(False, "flag_off"), (0, "count_zero"), ((), "empty")]}
assert len(raw) == 1 and raw[False] == "count_zero"   # silent key overwrite
assert len(typed) == 3                                # disjoint typed fibers
```

**Why it matters:** Shared display tokens or untyped dictionary hashes collapse distinct mathematical objects; always carry explicit value types across boundaries.

---

## Lie #5 (`M05`): "A Non-Commuting Obstruction Invalidates Inner-Product Positivity, and Dual Rules Balance at Midpoints"

Anticommuting Pauli matrices $X, Z$ satisfy $XZ = -ZX$ (a nontrivial 2-cocycle blocking homomorphic splitting), yet their normalized Hilbert–Schmidt Gram matrix is the identity $I_4 \succ 0$. Independently, reflecting affine dynamics with shift $q = 3$ at midpoint $c = 3/2$ leaves nonzero equivariance defect $c(q - c)/4 = 9/16$, vanishing **if and only if** $c \in \{0, q\}$.

```python
from fractions import Fraction as F
# Actual 2x2 Pauli matrices {I, X, Y, Z}: verify XZ = -ZX and (1/2) tr(A^dagger B) == I_4
P = [((1,0),(0,1)), ((0,1),(1,0)), ((0,-1j),(1j,0)), ((1,0),(0,-1))]
mm = lambda A, B: tuple(tuple(sum(A[i][k]*B[k][j] for k in (0,1)) for j in (0,1)) for i in (0,1))
dag = lambda A: tuple(tuple(A[j][i].conjugate() for j in (0,1)) for i in (0,1))
gram = [[(mm(dag(A), B)[0][0] + mm(dag(A), B)[1][1]) / 2 for B in P] for A in P]
defect = lambda c, q: c * (q - c) / 4
assert mm(P[1], P[3]) == tuple(tuple(-x for x in r) for r in mm(P[3], P[1]))
assert gram == [[1 if i == j else 0 for j in range(4)] for i in range(4)]
assert defect(F(3, 2), F(3)) == F(9, 16) and defect(F(0), F(3)) == 0 and defect(F(3), F(3)) == 0
```

**Why it matters:** Separate coboundary repairability, cohomological non-splitting (`DISPLACEABLE`), and negative Sylvester inertia (`INCOMPATIBLE`); do not force midpoint symmetry onto asymmetric duals.

---

## Lie #6 (`M06`): "If a Partial Sum Exceeds `1` and Every Term Was Exact, the Limit Exceeds `1`"

A partial sum $S_N = 101/100 > 1$ paired with proved tail bound $R_N = 1/10$ only certifies that the true limit lies in $[91/100, 111/100]$, which straddles `1` (`AMBIGUOUS`). Similarly, a decreasing family of open intervals $A_n = (0, 1/n]$ inside non-compact $B = (0, 1]$ satisfies every finite intersection while having empty infinite intersection $\bigcap_{n \ge 1} A_n = \varnothing$.

```python
from fractions import Fraction as F
S, R, theta = F(101, 100), F(1, 10), F(1)
lo, hi = S - R, S + R                       # [91/100, 111/100] straddles 1
status = "POSITIVE" if lo > theta else ("NEGATIVE" if hi < theta else "AMBIGUOUS")
assert S > theta and status == "AMBIGUOUS"
```

**Why it matters:** Never promote a finite partial sum or finite intersection into a global limit without proving $|S - \theta| > R$ (or compactness plus closed slices).

---

## Lie #7 (`M07`): "Bitwise Complement `~x` and Arithmetic Negation `-x` Commute"

Because two's-complement hardware uses `~x + 1 == -x`, programmers often treat complement and negation as interchangeable. On any $w$-bit integer ring $\mathbb{Z}/2^w\mathbb{Z}$, $\operatorname{Comp}(x) = -1 - x$ and $\operatorname{Neg}(x) = -x$ fail to commute by the exact constant **`+2`** at every single input $x$.

```python
comp = lambda x: -1 - x
neg  = lambda x: -x
diffs = {(neg(comp(x)) - comp(neg(x))) % 16 for x in range(16)}
assert diffs == {2}                         # constant +2 commutator across all x
```

**Why it matters:** Complement (`-1 - x`), negation (`-x`), set complement (`A - B`), and logical NOT are distinct operators with nonzero commutators unless bridged explicitly.

---

## Lie #8 (`M08`): "Observational Conditioning $P(Y \mid X)$ Equals Causal Intervention $P(Y \mid \mathrm{do}(X))$"

On a confounded table $P(Z, X, Y)$, conditioning on observed $X = 1$ weights strata by $P(Z \mid X = 1)$ instead of the marginal $P(Z)$, reversing or shifting the true causal effect. On exact integer counts, $P(Y = 1 \mid X = 1) = 7/20$ while backdoor adjustment gives $P(Y = 1 \mid \mathrm{do}(X = 1)) = 1/2$ (an exact `3/20` confounding gap).

```python
from fractions import Fraction as F
c = {(0,0,1):8,(0,0,0):8,(0,1,1):3,(0,1,0):1,(1,0,1):0,(1,0,0):4,(1,1,1):4,(1,1,0):12}
tot = sum(c.values())
p_obs = F(c[(0,1,1)] + c[(1,1,1)], sum(v for (z,x,y),v in c.items() if x == 1))
p_do  = sum(F(sum(v for (z2,x,y),v in c.items() if z2 == z), tot) * F(c[(z,1,1)], c[(z,1,0)] + c[(z,1,1)]) for z in (0, 1))
assert p_obs == F(7, 20) and p_do == F(1, 2) and p_do - p_obs == F(3, 20)
```

**Why it matters:** Correlation summaries and derived target copies never establish causal effects; compute exact backdoor adjustment and block target descendants in the derivation graph.

---

## Lie #9 (`M09`): "If $E x = 2 y$ Solves Over $\mathbb{Z}$ and $E z = y$ Solves Over $\mathbb{Q}$, Then an Even Integer Lift $x \in 2\mathbb{Z}^n$ Exists"

Rational Gaussian elimination divides freely by $\det(E) = 2$, hiding integral torsion. For $E = \bigl(\begin{smallmatrix} 1 & 1 \\ 1 & 3 \end{smallmatrix}\bigr)$ and $y = (1, 2)$, $E x = 2 y$ holds at odd $x = (1, 1)$ and $E z = y$ holds over $\mathbb{Q}$ at $z = (1/2, 1/2)$, yet **no** integer vector $z \in \mathbb{Z}^2$ satisfies $E z = y$ (Smith Normal Form invariant factors `(1, 2)`).

```python
from fractions import Fraction as F
# E = [[1, 1], [1, 3]], det(E) = 2, y = (1, 2)
x_odd = (1, 1)
assert (x_odd[0] + x_odd[1], x_odd[0] + 3 * x_odd[1]) == (2 * 1, 2 * 2)
z_Q = (F(3 * 1 - 1 * 2, 2), F(-1 * 1 + 1 * 2, 2))   # (1/2, 1/2) not in Z^2
assert z_Q == (F(1, 2), F(1, 2)) and any(v.denominator != 1 for v in z_Q)
```

**Why it matters:** Rational solvability and rational Betti numbers annihilate finite torsion; integral lifting requires unimodular Smith Normal Form over $\mathbb{Z}$.

---

## Lie #10 (`M10`): "Zero Parity Syndrome Guarantees Clean Transmission, and Bitwise AND Closes Linear Codes"

On the binary `[7, 4, 3]` Hamming code, pairwise bitwise AND of valid codewords fabricates **`28`** non-codewords (dropping to **`0`** only under complement pairing $(c, c \oplus \mathtt{0x7F})$). Independently, concatenating unframed strings `["ab", "c"]` and `["a", "bc"]` collides onto `"abc"` unless explicit framing delimiters (`FS/GS/RS/US`, `0x1C..0x1F`) are serialized.

```python
H = (0x55, 0x66, 0x78)
syn = lambda w: sum(((bin(w & row).count("1") & 1) << i) for i, row in enumerate(H))
cws = {w for w in range(128) if syn(w) == 0}
raw_and_false = {a & b for a in cws for b in cws if (a & b) not in cws}
assert len(cws) == 16 and len(raw_and_false) == 28
assert "".join(["ab", "c"]) == "".join(["a", "bc"]) == "abc"
```

**Why it matters:** Linear codes are closed under XOR, not AND; and syndrome zero catches single-bit errors while remaining blind to codeword-to-codeword slips without dual-channel checks.

---

## Lie #11 (`M11`): "Coordinate Difference `t2 - t1` Measures Elapsed Path Extent, and Zero Node Motion Fixes the Barycenter"

On a closed path `0 -> 3 -> -1 -> 0`, the endpoint difference is `0` while the path-integrated extent is `8`. Independently, redistributing normalized weights from `(1, 0, 0, 0)` to `(0, 1/2, 1/2, 0)` across stationary coordinates `(0, 1, 2, 3)` has $\Delta x_i = 0$ everywhere yet moves the weighted barycenter by **`+3/2`**.

```python
from fractions import Fraction as F
path = [0, 3, -1, 0]
endpoint_diff = path[-1] - path[0]
path_extent = sum(abs(b - a) for a, b in zip(path, path[1:]))
xs = [0, 1, 2, 3]
b0 = sum(w * x for w, x in zip([F(1), F(0), F(0), F(0)], xs))
b1 = sum(w * x for w, x in zip([F(0), F(1, 2), F(1, 2), F(0)], xs))
assert endpoint_diff == 0 and path_extent == 8 and (b1 - b0) == F(3, 2)
```

**Why it matters:** Separate exact coboundary differences from path-integrated 1-cochains, and retain weight-derivative terms $\sum \dot{w}_i (x_i - b)$ whenever differentiating moving frames.

---

## Lie #12 (`M12`): "Zero Cycle Curl Guarantees Zero Edge Drift, and Area-Preserving Maps Preserve Angles"

Adding a vertex potential shift $\beta = (0, 100, 0, 0)$ to every edge $(u, v)$ via $y'_{uv} = y_{uv} + \beta_v - \beta_u$ leaves **every** closed-cycle curl identically `0` while injecting a `100`-unit bias onto every incident edge. Likewise, diagonal scaling $(2, 1/2)$ preserves area ($\det = 1$) while distorting angles (`4x` aspect ratio).

```python
edges = [(0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 3)]
beta = [0, 100, 0, 0]
y = [beta[v] - beta[u] for u, v in edges]
curl_012 = y[0] + y[1] + y[2]               # 100 + (-100) + 0 == 0
assert curl_012 == 0 and max(abs(e) for e in y) == 100
```

**Why it matters:** Closed-loop curl annihilates vertex potentials ($\ker(\operatorname{curl}) \supseteq \operatorname{im}(d_0)$); combine cycle checks with explicit per-edge bounds.

---

## Lie #13 (`M13`): "Two Subsystems With the Same Static Schur Complement Have the Same Dynamic Memory"

Eliminating interior coordinates turns hidden degrees of freedom into a causal memory kernel $M(t) = C e^{-D t} C^\top$ whose integral is the static Schur shift $C D^{-1} C^\top$. A 1-mode interior $(c = 1/\sqrt{2}, d = 1)$ and a 4-times-faster interior $(c = \sqrt{2}, d = 4)$ yield the **identical** static Schur complement **`5/2`**, yet differ by a **`4x`** factor in initial memory amplitude $M(0) \in \{1/2, 2\}$.

```python
from fractions import Fraction as F
A = F(3)
# System 1: c^2 = 1/2, d = 1  -> static shift c^2/d = 1/2, M(0) = c^2 = 1/2
# System 2: c^2 = 2,   d = 4  -> static shift c^2/d = 1/2, M(0) = c^2 = 2
E1, M0_1 = A - F(1, 2) / F(1), F(1, 2)
E2, M0_2 = A - F(2) / F(4), F(2)
assert E1 == E2 == F(5, 2) and M0_2 == 4 * M0_1
```

**Why it matters:** Static boundary stiffness forgets interior relaxation rates; retain the dynamic memory kernel $M(t)$ and skew circulation $J$ alongside the Schur complement.

---

## Lie #14 (`M14`): "Positive Diagonal Moment Blocks and $L_1 \ge 0$ Certify Global Positivity"

For the signed discrete measure $\nu = -2\delta_1 + \delta_2 + \delta_3$, the uncoupled diagonal Hankel blocks $H_1 = [s_0] = [0] \succeq 0$ and $H_1^{(z^2)} = [s_2] = [11] \succ 0$ are both positive semidefinite, yet the cross-moment $s_1 = 3$ touches $\ker(H_1)$ and forces $\det H_2 = 0 \cdot 11 - 3^2 = -9 < 0$.

```python
atoms = [(1, -2), (2, 1), (3, 1)]
s0 = sum(w for x, w in atoms)               # 0  (H_1 = [0] >= 0)
s1 = sum(w * x for x, w in atoms)           # 3
s2 = sum(w * x * x for x, w in atoms)       # 11 (H_1^(z^2) = [11] > 0)
det_H2 = s0 * s2 - s1 * s1                  # -9 < 0
assert s0 >= 0 and s2 > 0 and det_H2 == -9
```

**Why it matters:** Checking diagonal blocks separately overlooks cross-coupling into a singular boundary kernel; always verify column-space inclusion $\operatorname{im}(C) \subseteq \operatorname{im}(H_k)$ and the coupled Schur complement.

---

## Lie #15 (`M15`): "`float32` Preserves `+1.0` Against `2^24`, and Linear `(1 +- c)/2` Character Masks Handle Ramified Zero"

In IEEE 754 `float32` (24-bit significand, where `ulp(2^24) = 2.0`), summing `(+2^24, +1, +1, -2^24)` returns `0.0`, `1.0`, or `2.0` depending purely on loop order. Independently, for a three-valued Dirichlet character $c \in \{-1, 0, +1\}$, the linear mask $(1 + c)/2$ falsely assigns weight `1/2` to ramified `c = 0`, whereas quadratic idempotents $(c^2 \pm c)/2$ and $1 - c^2$ separate all three states.

```python
import struct, itertools
f32 = lambda x: struct.unpack("f", struct.pack("f", x))[0]
terms = [f32(2**24), f32(1.0), f32(1.0), f32(-2**24)]
mac32 = lambda seq: __import__("functools").reduce(lambda a, t: f32(a + t), seq, f32(0.0))
assert sorted({mac32(p) for p in itertools.permutations(terms)}) == [0.0, 1.0, 2.0]
assert (1 + 0) / 2 != 0 and ((0**2 + 0) // 2, (0**2 - 0) // 2, 1 - 0**2) == (0, 0, 1)
```

**Why it matters:** Exact rational or exponent-bucket accumulators keep permutation drift at `0.0`, and three-state characters require quadratic idempotents so ramified zero stays isolated.

---

## Lie #16 (`M16`): "Case-Folding a Letter Is Always `ch ^ 0x20` Because `lower - upper == 32`"

Every ASCII tutorial teaches that toggling bit 5 (`ch ^ 0x20`) flips uppercase and lowercase because `'a' - 'A' == 32`. That holds for all 26 Latin letters and the first 15 Greek letters (`Α..Ο`). At Greek **`Π`** (`U+03A0`), `lower - upper` stays `32`, **yet `lower ^ upper` jumps to `96` (`0x60`)** because adding `32` triggers a binary carry from bit 5 into bit 6 (and final sigma `ς`, at `U+03C2`, has `diff = 31` and `xor = 0x61`).

```python
rows = [(ch, ord(ch.lower()) - ord(ch), ord(ch.lower()) ^ ord(ch)) for ch in ("A", "O", "Ο", "Π", "Ω")]
assert rows == [("A", 32, 0x20), ("O", 32, 0x20), ("Ο", 32, 0x20), ("Π", 32, 0x60), ("Ω", 32, 0x60)]
```

**Why it matters:** Integer addition and bitwise XOR agree iff there is zero carry overlap (`a + b = (a ^ b) + 2*(a & b)`). Bit-mask case-folding silently corrupts non-ASCII Unicode text right at the `0x0F -> 0x10` hex seam.
