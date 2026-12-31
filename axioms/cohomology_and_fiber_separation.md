# Face XII — Extension Cohomology, Exact Algebraic Separation & Artifact-Stripping Multi-Perspective Discovery

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V1, V5)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Two groups can have the same kernel, quotient and commutators. Which [squares](#squares-of-lifts) distinguish them? Two columns can contain the very same labels. Which [measurement](#which-observation-do-we-still-need) would be available before the answer?
>
> **Misunderstanding Addressed**: A failed splitting can coexist with a positive Gram matrix. A successful prediction can owe everything to a copy of its target. Try [M05 and M08](../atlas/MISUNDERSTANDINGS.md) alongside the tests of joint positivity (M03, M14), pinned parity (M10) and changes of interpretation (M16).

---

## 1. Primitive Axioms

- **Axiom XII.1 (Central & Twisted Finite-Group Extension Cohomology):** For quotient $Q$, abelian kernel $A = \mathbb{Z}/m\mathbb{Z}$, and action $\phi : Q \to (\mathbb{Z}/m\mathbb{Z})^\times$, product $(a, g) \cdot (b, h) = (a + \phi(g)\,b + \omega(g, h) \bmod m,\; g h)$ is associative iff $\omega$ obeys
  $$\phi(g)\,\omega(h, k) - \omega(gh, k) + \omega(g, hk) - \omega(g, h) \equiv 0 \pmod m \qquad (\forall\, g, h, k \in Q).$$
  Changing the section by $u:Q\to A$ adds $(\delta_\phi u)(g,h)=\phi(g)u(h)-u(gh)+u(g)$. With kernel, quotient and action fixed, $H^2(Q,A_\phi)$ classifies extensions up to equivalences inducing the identity on both ends.
- **Axiom XII.2 (Grid addresses).** For distinct odd primes $p,q$, write $0\le i<p$ and $0\le j<q$. Compare row number $\alpha=qi+j$, column number $\beta=pj+i$ and the unique $\gamma$ in $[0,pq)$ with residues $i$ modulo $p$ and $j$ modulo $q$.
- **Axiom XII.3 (Exact comparisons).** In rational linear programming compare feasible primal and dual values. For a rational polynomial compare signs in its signed remainder chain.
- **Axiom XII.4 (Independent observations).** In a `Whole` retain each occurrence, the domain of each observation and its declared sources. Relabeling preserves the partition when it is bijective on the same domain. The size of the smallest alphabet resolving a tie can be invariant even when the assigned labels change.

---

## 2. Universal Laws (Derived With Reasons)

1. **Split vs. Non-Split $H^2$ Extensions, Projective-Multiplier Positivity & Gauge-Invariant Holonomy:**
   - A section preserving multiplication exists exactly when $\delta_\phi u=\omega$ is solvable. Shift by $-u$. In the [Smith form](refinement_holonomy_and_torsion.md) $UD_{\mathrm{cob},\phi}V=\operatorname{diag}(d_1,\ldots,d_k,0,\ldots)$, check $\gcd(d_i,m)\mid (U\omega)_i$ for the nonzero entries and $m\mid(U\omega)_i$ for remaining rows.
   - In a central extension, **if $gh=hg$**, the two products of lifts lie over the same point. Their difference in the kernel is $\omega(g,h)-\omega(h,g)$. For $[x,y]=xy(yx)^{-1}$ the resulting pair is $(\omega(g,h)-\omega(h,g)-\omega(e,e),e)$ since the identity is $(-\omega(e,e),e)$. Otherwise the commutator already projects to $[g,h]\ne e$. The table `commutator_antisym` always gives the difference of cochain entries. It takes these hypotheses to interpret it as a central commutator.
   - The real representatives $I,X,Z,XZ$ anticommute at $X,Z$ and have normalized Hilbert–Schmidt Gram matrix $I_4$. Replacing $XZ$ by $Y=iXZ$ preserves the Gram matrix under $G_{ab}=\tfrac12\mathrm{tr}(U_a^\dagger U_b)$. Plain transpose agrees on the real representatives. At $Y$ it gives a diagonal entry of $-1$, while the adjoint gives $+1$. Positive definiteness and the obstruction to a group splitting coexist here.
   - For a Hermitian matrix with unit diagonal, each vertex phase cancels with its conjugate around a closed cycle. Thus diagonal unitary changes $G\mapsto DGD^\dagger$ preserve every term of the determinant even for unequal complex edge weights. On a cycle of length $n\ge3$ with common magnitude $r>0$ and total phase $\theta$, [pairing each orientation with its reverse](../relations/universal_transition_connections_and_relative_offsets.md) gives $2r^n[T_n(1/(2r))-(-1)^n\cos\theta]$. On a triangle the minimum is $(1-2r)(1+r)^2$, so every phase is admissible for a positive semidefinite Gram matrix exactly up to $r=1/2$, including $r=0$ by continuity.

2. **Quadratic reciprocity from grid transposition.** Multiplication by a nonzero residue modulo $p$ has sign given by its Legendre symbol. A primitive root cycles all nonzero residues, so its sign is $-1$, and taking powers proves the claim. For fixed $j$, writing $\gamma=qk+j$ gives $k=(i-j)q^{-1}\pmod p$. Translation has positive sign and inversion of a permutation preserves its sign. Each of the odd number $q$ of blocks thus contributes $(q/p)$. Exchanging $p,q$ gives $(p/q)$ for the other ordering. Their product is the sign of transposition, which reverses exactly the pairs $i_1<i_2,\ j_1>j_2$.

   $$\left(\frac qp\right)\left(\frac pq\right)=(-1)^{\binom p2\binom q2}=(-1)^{(p-1)(q-1)/4}.$$

3. **Three certificates for $\max c^Tx$ with $Ax\le b,\ x\ge0$.** A feasible $x$ and $y\ge0$ with $A^Ty\ge c$ satisfy $c^Tx\le y^TAx\le b^Ty$. Equality certifies optimality and complementary slackness. If $y\ge0,\ y^TA\ge0,\ y^Tb<0$, no feasible $x$ exists. To prove unboundedness supply **both** a feasible point and a direction $d\ge0$ with $Ad\le0,\ c^Td>0$. The ray from that point stays feasible and improves indefinitely. Two-phase simplex with Bland’s rule terminates in exact arithmetic. Exhausting the program’s pivot budget gives no such certificate.

4. **Signed Remainder-Chain Root Isolation, Multivariate Reduced Ideals ($S$-Polynomials) & Lie-Jet Stabilization:**
   - For nonconstant $P$ start with $F=P/\gcd(P,P')$ and $F'$. Each next entry is the negative remainder of its two predecessors. At an interior zero of the chain the neighboring signs oppose each other. At a root of $F$ the first signs change from opposite to equal. Ignoring zeros therefore gives the right-hand variation $V$. For $a<b$ the drop $V(a)-V(b)$ counts distinct roots in $(a,b]$. Subtract $[F(b)=0]$ for the open interval or add $[F(a)=0]$ for the closed interval. Adjacent half-open counts add without losing a shared root. The zero polynomial has infinitely many roots, a nonzero constant none.
   - Over $\mathbb Q$ fix the monomial order before computing the unique reduced Gröbner basis. A nonzero reduced $S$-polynomial enlarges the leading ideal. For polynomial $F,D$ the ideals generated by $D,L_F D,\ldots,L_F^k D$ also form an ascending chain. Both stabilize by Noetherianity. Radical membership has its own test, $h\in\sqrt I$ exactly when $1\in(I,1-th)$ with a fresh variable $t$.

5. **Integer bases.** Lagrange reduction in the plane ends with $2|u_1\cdot u_2|\le\|u_1\|^2\le\|u_2\|^2$. Every nonzero integer combination has squared length at least $(a^2-|ab|+b^2)\|u_1\|^2\ge\|u_1\|^2$. In higher rank, exact LLL with Lovász parameter $3/4$ uses rational Gram–Schmidt coefficients. Subtracting a nearest integer multiple of an earlier basis vector leaves each prefix volume unchanged and gives a coefficient of magnitude at most $1/2$. A swap on a failed Lovász test decreases the product of squared prefix volumes, a positive integer for independent integer rows. Both operations preserve the lattice by unimodular changes of basis. Preserve the exact remainder at a tie. Either choice is valid and the resulting bases can differ. A short relation still needs verification before it identifies a minimal polynomial.

6. **Which observation do we still need?** <a id="which-observation-do-we-still-need"></a>

   Group rows by their known values $S$. How many labels would let us recover the target $t$ with $S$? Each different target in one group needs a different label. Number them in order of first appearance, reusing numbers across groups. This attains the lower bound, the largest number of different targets in any group. On the rows with exact values for both $S$ and $t$ the new label $q$ gives $|D(S \cup \{q\};t)|=0$. No such row means no label was needed or assigned. A missing value elsewhere remains open.

   **One bit to describe, five observations to obtain.** Take every binary word of length five and let $t$ be its parity. Start with no known bits and allow inspection of one position at a time. Flip any unread bit. The target changes and all observed bits agree. Thus all five positions are necessary, even if earlier replies guide later choices. Together they suffice. At every positive length the construction above uses just two labels. It had access to the answer.

   Try the [sum experiment](../shipping_pack/PURE_RELATIONS_QUICKSTART.md#does-a-lookup-still-work-when-another-record-arrives). With `minimal_acquisition` a position counts for a disagreement only if both rows have exact, different values there. The minimal sets hit all these requirements. A separate sensor could yield precisely the numbers on the constructed labels. Its availability would change the minimum even with every number unchanged. Declare what each column used in `derivation_graph`. The search excludes target descendants by default and identifies any already given in `target_derived_known`.

   Hide the middle column in $t\to m\to z$. The rule from $t$ through $m$ still derives $z$. Hide $y$ in a rule requiring both $x,y$ for $z$. Now $x$ remains an ancestor but the rule cannot run on $x$ alone. Projection keeps the hidden premise. Adding another column named $y$ cannot supply it. Probe P8 tests both changes and distinguishes an unresolved comparison from a size limit, an output limit and a demonstrated failure.

   In $(x,y,t)=(0,\mathrm{VOID},0),(0,1,1)$ the partitions by $x$ and $y$ agree where both are defined. Dropping $y$ as a duplicate would destroy the experiment. In the CSV audit use `--known y --target t`. Only row 1 supports the comparison. Enter 0 in the blank and both rows support it. Enter 1 and they contradict it. Inspect `known_target_scope` and `known_target_rows`. Each determining basis uses its own readable rows. On the common full domain a change of labels can preserve, refine, coarsen or cut across a partition. `audit_chart_invariance` reports a partial comparison separately.

   **Which information survives algebraic compression?**

   Two algebras with graded dimensions $(1,2,1)$ can differ on multiplication. In $\mathbb Q[x,y]/(x^2,y^2)$ only multiples of $xy$ are killed by both generators. In $\mathbb Q[x,y]/(x^2,xy,y^3)$ both $x$ and $y^2$ are killed. Compare [the annihilators](../relations/galois_sheaves_lie_and_number_rings.md). In a monoid with an absorbing element, $z+x=z$ becomes $x=0$ in the group completion, so $K_0(M)$ vanishes. For [finite automata](../relations/logic_categories_games_and_optimization.md), two prefixes can share a state only if all continuations agree on acceptance. The prefixes $0^j$ for different $j$ cannot share one for $\{0^n1^n:n\ge0\}$, as appending $1^j$ shows. For polynomial descriptions over $\mathbb Q$, `SymbolicDiscoveryEngine` tests recurrences and bivariate annihilators on the supplied values.

---

## 3. Structural Obstructions & Impossibility Laws

1. A kernel and quotient alone can allow different groups. Changing the section cannot remove a nonzero extension class.
2. For a central extension of a commutative group, symmetry of the cocycle is equivalent to commutativity. In characteristic two a skew-symmetric matrix is symmetric, so that word cannot explain the quaternion example below.
3. For any positive tolerance choose a smaller rational $\varepsilon>0$. Accepting $x=0$ in $x\ge\varepsilon,\ x\le0$ would admit an infeasible system. Likewise $x^2$ and $x^2-\varepsilon$ have different numbers of real roots however small the coefficient change.
4. Removing a column can preserve a lookup and destroy the only independent way to test it.
5. Shortening a basis preserves the quotient’s torsion. The Smith form reports which invariant factors exceed one.

---

<a id="squares-of-lifts"></a>
## 4. Canonical Minimal Realizations & Exact Witnesses

- **What commutators miss.** With both ends $\mathbb Z/2$, the zero cocycle gives the Klein four-group and the normalized carry $\omega(1,1)=1$ gives $\mathbb Z/4$. Both groups commute. For a noncommutative pair take $g=(a,b)$ and $h=(c,d)$ in the Klein group with binary coordinates. The two central cocycles $bc$ and $bc+ac+bd$ are bilinear, so satisfy the cocycle identity. Both give the commutator $bc+ad$. But the square of either lift of $g$ has kernel value $\omega(g,g)$. On the three nonzero elements in order $(1,0),(0,1),(1,1)$ the square values are $(0,0,1)$ and $(1,1,1)$. The first group has five involutions and the second just one. These are the dihedral and quaternion groups of order eight. Probe P29 compares both with the same marked commutators.
- **Grid signs.** For distinct primes in `{3,5,7,11,13}`, try $(3,7)$ and $(5,7)$. Transposition has sign $-1$ in the first example and $+1$ in the second.
- **Optimality and infeasibility.** Maximize $3x_1+5x_2$ under $x_1\le4,\ 2x_2\le12,\ 3x_1+2x_2\le18$ and nonnegativity. The point $(2,6)$ and multipliers $(0,3/2,1)$ both give 36. By contrast adding $x_1+x_2\le2$ to $-x_1-x_2\le-5$ gives $0\le-3$.
- **Exact Root Isolation & 2D LLL Witness:** $(x - 1)(x - 3)(x - 5)$ gives $\mathrm{Res} = -256 \neq 0$ (`3` roots in `(0, 6)`), vs. $(x - 2)^2(x - 5)$ (`Res = 0`, `2` distinct roots); skewed basis `(17, 12), (24, 17)` ($\det = 1$) reduces unimodularly to $\|u_1\|^2 = 1$.

---

## 5. Applied Operational Procedures (How to Use Face XII)

1. **Classify Finite-Group 2-Cocycle Extensions:** Verify 2-cocycle closure across all $|Q|^3$ triples and reduce $D_{\mathrm{cob},\phi}$ via Smith reduction (`Face XI`) to return splitting $u$ or $[\omega] \neq 0$.
2. **Solve Linear Programs Exactly Over $\mathbb{Q}$:** Run rational two-phase simplex to certify $(x^*, y^*)$ with $c^T x^* = b^T y^*$ or emit Farkas proof / unbounded ray.
3. **Recover multiplicities.** Start with a nonconstant $P_0$ and replace $P_j$ by $\gcd(P_j,P'_j)$. Each positive multiplicity drops by one. If $n_j$ counts distinct roots on the chosen interval, $n_{j-1}-n_j$ counts those of multiplicity exactly $j$. Apply the rule separately at endpoints. Odd multiplicities count the interior sign reversals for [elapsed time with instantaneous zero rate](https://github.com/TheCosmicPattern/dossiers/blob/e7267fe70af2317bd6900113c228fb96e9bef0a5/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-rates-belong-to-the-interval). The resultant $\operatorname{Res}(P_0,P'_0)$ vanishes for any repeated root, including a nonreal one.
4. **Try the next observation.** Inspect `emit_next_coordinate`, withhold the target and ask which remaining columns distinguish all the original conflicting rows. A change of grouping can change which disagreements need a witness.
5. **Find indispensable observations.** For an injective binary packet map $T$ with $\ker K=\mathrm{im}\, T$, a zero column of the check matrix $K$ allows the corresponding packet bit to change alone. Deleting that output row of $T$ lowers its rank by one. The column is a loop of the checks and the row is a coloop of the observations.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V1, V5)` — 4 Triangles, 8 Links)

Each comparison below asks what can be recovered after a change of representation. The group extension, the feasible point and the lost observation require different witnesses.

- The extension calculation takes the section and carry questions of Faces I and VI to groups that need not commute. Face VII supplies a comparison of grid addresses. The tests of independent observations also use the change of reference in Face IX.
- For causal intervention, see [Face XIV](information_and_causal_intervention.md). For changes of description, compare [Face XV](typed_categories_and_functoriality.md), [Residual Transport](../relations/residual_transport_and_compactification_walls.md) and [Logic, Categories & Games](../relations/logic_categories_games_and_optimization.md).
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V1, V5)` of $K_6$, Face XII closes four opposite triangles:
  - **`V0` triangle:** [Face I](relational_whole.md) `(V0, V1)` $\leftrightarrow$ [Face XI](refinement_holonomy_and_torsion.md) `(V0, V5)` — which fibers remain unresolved under the observations, and which congruences survive reduction?
  - **`V2` triangle:** [Face V](source_substantiation.md) `(V1, V2)` $\leftrightarrow$ [Face XIII](certified_archimedean_completion.md) `(V2, V5)` — test whether deleting a packet coordinate changes rank, or whether removing an endpoint changes the root count.
  - **`V3` triangle:** [Face VI](sectioned_quotient_folds.md) `(V1, V3)` $\leftrightarrow$ [Face XIV](information_and_causal_intervention.md) `(V3, V5)` — arithmetic 2-cocycles and causal intervention distinguish chart shifts from structural dependence;
  - **`V4` triangle:** [Face VIII](paired_evidence_and_exclusion.md) `(V1, V4)` $\leftrightarrow$ [Face XV](typed_categories_and_functoriality.md) `(V4, V5)` — paired refutation warrants and relabeling invariance keep genuine algebraic obstructions separate from chart artifacts.
