# Finite Galois Frobenius Extensions, Čech $H^1$, Lie Killing Forms & Quadratic Rings

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Toric Interworking`](../axioms/toric_phase_interworking.md) · [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) · [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) · Terminology: [Algebraic Fields, Quotients & Holonomy](../terminology/GLOSSARY.md) (`TR06`, `TR07`, `TR43`) · Companion Engine: `GaloisSheafLieAndNumberTheoryEngine` (`--audit-galois-lie-and-rings`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Finite fields, finite cover holonomies, Lie algebras, and algebraic integer rings routinely defeat naive scalar intuition in opposite ways: polynomial factorization in residue fields can fail on every monogenic generator (`f(x) = x^3 + x^2 - 2x + 8` at `p = 2`), element-level unique factorization breaks in $\mathbb{Z}[\sqrt{-5}]$ where ideal factorization succeeds, and identical Betti or graded-dimension profiles conceal nontrivial cocycle twists and maximal-ideal annihilators. Each section below extracts exact integer and rational obstructions across these four algebraic structures.

## 1. Finite Galois Frobenius Orbits, Traces & Norms

**Generating Core Faces**: [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`), [`Toric Interworking`](../axioms/toric_phase_interworking.md) (`Face VII`).

1. **Exact Frobenius Correspondence Over $\mathbb{F}_8 / \mathbb{F}_2$:** Realize the 8-element field as $\mathbb{F}_8 \cong \mathbb{F}_2[x]/(x^3 + x + 1)$ with primitive root $\alpha = x \bmod (x^3 + x + 1)$. The Frobenius endomorphism $\Phi(\beta) = \beta^2$ generates the cyclic Galois group $\operatorname{Gal}(\mathbb{F}_8/\mathbb{F}_2) \cong C_3$ of order `3`:
   - *Fixed subfield*: $\Phi(\beta) = \beta$ holds **if and only if** $\beta \in \mathbb{F}_2 = \{0, 1\}$, certifying the fundamental Galois subfield correspondence directly over finite tables;
   - *Conjugate permutation*: For every irreducible root $\alpha \notin \mathbb{F}_2$, the orbit $\{\alpha, \alpha^2, \alpha^4\}$ exhausts all three roots of $x^3 + x + 1 = 0$ transitively with minimal polynomial unchanged.
2. **Exact Field Norm and Galois Trace Invariants:** Defining norm $N(\beta) = \prod_{\sigma \in \mathrm{Gal}} \sigma(\beta) = \beta^{1 + 2 + 4} = \beta^7$ and trace $\operatorname{Tr}(\beta) = \sum_{\sigma \in \mathrm{Gal}} \sigma(\beta) = \beta + \beta^2 + \beta^4$, every nonzero element obeys $N(\beta) = 1 \in \mathbb{F}_2^\times$, while $\operatorname{Tr}(\beta) \in \mathbb{F}_2$ defines the nondegenerate symmetric bilinear pairing on $\mathbb{F}_8$ used throughout coding and trace algebra ([Codes, Trace Algebra & Combinatorics](codes_trace_algebra_and_combinatorics.md)).

- **Reason:** Because $\operatorname{char}(\mathbb{F}_8) = 2$ makes $(u + v)^2 = u^2 + v^2$ additive and multiplicative simultaneously, $\Phi^3(\beta) = \beta^8 = \beta$ fixes every element by Fermat's finite-field identity while fixing solely prime subfield roots $\beta^2 = \beta \iff \beta \in \mathbb{F}_2$.
- **Space Bridged:** Bridges finite-field Frobenius orbits in $\mathbb{F}_8 / \mathbb{F}_2$ and nondegenerate trace-norm pairings, separating characteristic-2 field automorphisms from zero-divisor modular rings such as $\mathbb{Z}/8\mathbb{Z}$.
- **Failing Twin:** Applying $\beta \mapsto \beta^2$ as a Frobenius automorphism modulo a reducible or non-characteristic polynomial ring such as $\mathbb{Z}/8\mathbb{Z}$ fails additivity (`(1 + 1)^2 = 4 != 1^2 + 1^2 = 2`) and fails invertibility on even zero divisors.

---

## 2. Čech $1$-Cohomology on Finite Covers & Non-Splitting Holonomy

**Generating Core Faces**: [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) (`Face XI`), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).

1. **Cochains, Triple Compatibility & Cohomology Quotient $Z^1 / B^1$:** Let $\mathcal{U} = \{U_i\}$ be a finite open cover of a simplicial or discrete topological space with coefficient abelian group $A = \mathbb{Z}/m\mathbb{Z}$. A $1$-cochain assigns antisymmetric transition shifts $g_{ij} = -g_{ji} \in A$ on nonempty double overlaps $U_i \cap U_j$. It is a valid **Čech $1$-cocycle** ($g \in Z^1(\mathcal{U}, A)$) iff every triple overlap $U_i \cap U_j \cap U_k \neq \varnothing$ obeys the loop compatibility condition
   $$(\delta^1 g)_{ijk} := g_{jk} - g_{ik} + g_{ij} = 0.$$
   It is a **trivial coboundary** ($g \in B^1(\mathcal{U}, A)$) iff local gauge re-sectioning $f_i \in A$ splits $g_{ij} = f_j - f_i$ globally.
2. **Genuine Loop Holonomy Witness ($H^1(S^1; \mathbb{Z}/2\mathbb{Z}) \cong \mathbb{Z}/2\mathbb{Z}$):** Covering the circle $S^1$ by three overlapping arcs $\{U_0, U_1, U_2\}$ with no triple intersection ($U_0 \cap U_1 \cap U_2 = \varnothing$) automatically makes every antisymmetric assignment $g_{ij}$ a closed $1$-cocycle. Around the closed cycle $0 \to 1 \to 2 \to 0$, total holonomy equals $g_{01} + g_{12} + g_{20} \in \mathbb{Z}/2\mathbb{Z}$: trivial $(0, 0, 0)$ lies inside $B^1$ (`0`), whereas the Möbius twist `(0, 0, 1)` sums to `1` (`mod 2`), exhibiting an irreducible non-splitting bundle class in $H^1(\mathcal{U}, \mathbb{Z}/2\mathbb{Z}) = Z^1 / B^1$.

- **Reason:** Because $\delta^0$ sums $(f_j - f_i)$ around every closed cover loop to identically zero, any non-zero loop holonomy lies strictly in $Z^1 \setminus B^1$ and proves no global section $(f_0, f_1, f_2)$ exists.
- **Space Bridged:** Bridges pairwise-consistent open-cover transitions and global sections through Čech $1$-cohomology $H^1(\mathcal{U}, A) = Z^1 / B^1$, isolating non-splitting Möbius twists invisible to local overlap checks.
- **Failing Twin:** Evaluating only local consistency on pairwise overlaps without computing the closed-loop sum ($g_{01} + g_{12} + g_{20}$) confuses a twisted Möbius transition in $Z^1 \setminus B^1$ with a globally trivial coboundary in $B^1$, just as admitting a triple overlap where $g_{jk} - g_{ik} + g_{ij} \neq 0$ violates cocycle associativity.

---

## 3. Lie Algebra Killing Determinants, Cartan Matrices, Free-Bracket Series & $\mathrm{SL}_2(\mathbb{Z})$

**Generating Core Faces**: [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md) (`Face IX`, Law 5), [`Residual Closure`](../axioms/residual_closure.md) (`Face IV`, Law 10).

1. **Exact Rational Killing Trace Matrices & Cartan Classification:** Given basis $\{e_i\}$ with rational structure constants $[e_i, e_j] = \sum_k c^k_{ij} e_k$ obeying antisymmetry and the Jacobi identity $[x,[y,z]] + [y,[z,x]] + [z,[x,y]] = 0$, the symmetric adjoint trace matrix $K_{ij} = \operatorname{Tr}(\operatorname{ad}_{e_i}\operatorname{ad}_{e_j}) \in \mathbb{Q}$ separates semisimple Lie algebras from nilpotent algebras with zero approximation:
   $$\det K(\mathfrak{sl}_2) = -128 \neq 0, \qquad \det K(\mathfrak{so}_3) = -8 \neq 0, \qquad \det K(\mathfrak{heis}_3) = 0.$$
   Corresponding rank-2 Cartan integer matrices $A_2 = \bigl(\begin{smallmatrix}2 & -1\\ -1 & 2\end{smallmatrix}\bigr)$ ($\det = 3$), $B_2 = \bigl(\begin{smallmatrix}2 & -2\\ -1 & 2\end{smallmatrix}\bigr)$ ($\det = 2$), and $G_2 = \bigl(\begin{smallmatrix}2 & -3\\ -1 & 2\end{smallmatrix}\bigr)$ ($\det = 1$) generate exact finite Weyl reflection groups ($S_3$, $D_4$, $D_6$) and root-string lengths over $\mathbb{Z}$.
2. **Free-Bracket Necklace Dimensions & Cyclotomic Product Identity:** Over a $k$-letter alphabet, the degree-$n$ free Lie algebra / aperiodic necklace dimension $W_n(k) = \frac{1}{n}\sum_{d \mid n} \mu(n/d)\, k^d$ (`(2, 1, 2, 3, 6, 9)` for $k = 2$, $n = 1 \dots 6$) satisfies the exact formal identity ([`Face IX`](../axioms/chiral_orientation_and_horizon.md))
   $$\prod_{n \ge 1} (1 - t^n)^{-W_n(k)} = \frac{1}{1 - k t},$$
   which breaks immediately if any single homogeneous dimension $W_n(k)$ is altered.
3. **Exact Word Relations in the Modular Group $\mathrm{SL}_2(\mathbb{Z})$:** Generating integer determinant-1 matrices via $S = \begin{pmatrix}0 & -1\\ 1 & 0\end{pmatrix}$ and $T = \begin{pmatrix}1 & 1\\ 0 & 1\end{pmatrix}$ satisfies exact finite-order torsion relations $S^2 = -I$ and $(S T)^3 = -I$ ($S^4 = (S T)^6 = I$) directly over $\mathbb{Z}$.

- **Reason:** Strict upper-triangularity of $\operatorname{ad}$ in nilpotent algebras such as $\mathfrak{heis}_3$ makes every adjoint trace vanish ($\det K = 0$), whereas nondegeneracy $\det K \neq 0$ characterizes semisimplicity over $\mathbb{Q}$; logarithmic differentiation of $\prod(1 - t^n)^{-W_n}$ equates $[t^n]$ to divisor sum $\sum_{d \mid n} d W_d(k) = k^n$.
- **Space Bridged:** Bridges exact rational Killing trace determinants, rank-2 integer Cartan Weyl groups, free Lie necklace series, and $\mathrm{SL}_2(\mathbb{Z})$ torsion words without floating-point diagonalization.
- **Failing Twin:** Feeding a structure tensor that violates the Jacobi identity (`[x,[y,z]] + [y,[z,x]] + [z,[x,y]] != 0`) into adjoint-trace matrices fabricates invalid bracket algebra, and perturbing even one degree dimension $W_3(2)$ from `2` to `1` immediately breaks $\prod (1 - t^n)^{-W_n} = (1 - 2t)^{-1}$ at $[t^3]$.

---

## 4. Quadratic Rings, Non-UFD Ideal Factorization, Pell Units & Essential Index Splitting

**Generating Core Faces**: [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`, Law 9), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`, Law 6).

1. **Element Non-UFD vs. Unique Ideal Factorization in $\mathbb{Z}[\sqrt{-5}]$ & Pell Units:** In the imaginary quadratic integer ring $\mathbb{Z}[\sqrt{-5}]$, norm $N(a + b\sqrt{-5}) = a^2 + 5 b^2$ has no solutions for $N = 2$ or $N = 3$, proving $2, 3, 1 \pm \sqrt{-5}$ are irreducible elements and exposing two distinct element factorizations of `6`:
   $$6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}).$$
   Passing to ideals restores unique prime factorization via $\mathfrak{p}_2^2 \mathfrak{p}_3 \overline{\mathfrak{p}}_3 = (6)$ where $\mathfrak{p}_2 = (2, 1+\sqrt{-5})$ and $\mathfrak{p}_3 = (3, 1+\sqrt{-5})$, measuring class-group obstruction $h(-5) = 2$. In real quadratic rings $\mathbb{Z}[\sqrt{D}]$, periodic continued fractions extract exact integer Pell units $x_1^2 - D y_1^2 = 1$ (e.g., $D = 7 \mapsto (8, 3)$ with $8^2 - 7\cdot 3^2 = 1$).
2. **Essential Index Divisor Obstruction ($f(x) = x^3 + x^2 - 2x + 8$ at $p = 2$):** Over $\mathbb{F}_2$, only two linear polynomials ($x$ and $x + 1$) exist, so no single polynomial ring quotient $\mathbb{F}_2[x]/(f(x))$ can split into three distinct linear primes. In the cubic integer ring of $f(\theta) = \theta^3 + \theta^2 - 2\theta + 8 = 0$, Dedekind's monogenic order $\mathbb{Z}[\theta]$ leaves index `2` non-maximal; passing to the maximal order $\mathcal{O}_K = \mathbb{Z} + \mathbb{Z}\theta + \mathbb{Z}\omega$ ($\omega = (\theta^2 + \theta)/2$) obeys $\theta^2 \equiv \theta$, $\theta\omega \equiv \theta$, $\omega^2 \equiv \omega \pmod 2$ and exposes three orthogonal modulo-`2` idempotents $u_1 = \theta$, $u_2 = \omega + \theta$, $u_3 = 1 + \omega$ ($\mathcal{O}_K / 2\mathcal{O}_K \cong \mathbb{F}_2^3$) unreachable from any single generator $\mathbb{Z}[\alpha]$.
3. **Graded Algebra Dimension Blindness vs. Maximal-Ideal Annihilators:** Two commutative graded $\mathbb{Q}$-algebras can share the identical per-degree dimension profile `(1, 2, 1)` — explicitly $\mathbb{Q}[x, y]/(x^2, y^2)$ (dim-1 maximal-ideal socle $\operatorname{span}\{x y\}$) versus $\mathbb{Q}[x, y]/(x^2, x y, y^3)$ (dim-2 socle $\operatorname{span}\{x, y^2\}$) — separating strictly only via exact intersection $\bigcap_i \ker(M_{x_i})$ ([`Face XII`](../axioms/cohomology_and_fiber_separation.md)).

- **Reason:** Because $\mathbb{F}_2$ contains only `2 < 3` elements, essential prime splitting into three $\mathbb{F}_2$ components cannot live inside any monogenic quotient $\mathbb{Z}[\alpha]/2\mathbb{Z}[\alpha]$, requiring half-integer element $\omega = (\theta^2 + \theta)/2$; similarly, ideal multiplication in $\mathbb{Z}[\sqrt{-5}]$ captures fractional gcd witnesses absent from principal elements, and graded Hilbert dimensions drop multiplication-table kernel structure.
- **Space Bridged:** Bridges element-level factorization vs. Dedekind ideal factorization, monogenic orders vs. essential-index maximal orders, and graded dimension counts vs. maximal-ideal annihilator socles.
- **Failing Twin:** Claiming $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ has an element greatest common divisor in $\mathbb{Z}[\sqrt{-5}]$ fails immediately (`gcd = 1` despite shared non-principal ideal $\mathfrak{p}_2$), just as testing prime splitting of $x^3 + x^2 - 2x + 8$ at $p = 2$ inside monogenic $\mathbb{Z}[\theta]$ misses the index-2 splitting $\mathbb{F}_2^3$.
