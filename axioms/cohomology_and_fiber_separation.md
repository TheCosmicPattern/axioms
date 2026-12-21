# Face XII — Extension Cohomology, Exact Algebraic Separation & Artifact-Stripping Multi-Perspective Discovery

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V1, V5)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Occupying edge `(V1, V5)` of the symmetric $K_6$ 15-face geometry, this face classifies **split vs. non-split finite-group extensions via exact 2-cocycle cohomology ($H^2$)**, derives **quadratic reciprocity as the parity 2-cocycle of coprime toric grid transposition**, unifies **rational linear strong duality with infeasibility certificates**, isolates **exact real polynomial roots, reduced ideal bases, and Lie-jet stabilization**, reduces **integer lattices unimodularly**, and formalizes **artifact-stripping discovery with automatic next-coordinate blind-fiber synthesis**.
>
> **Misunderstanding Addressed**: Connecting shared observations (`V1`) to completion and holonomy (`V5`), this edge refutes local-sign and total-failure illusions (`M03`, `M05`, `M10`, `M14`, `M16`): that $L_1 \ge 0$ or uncoupled PSD diagonal blocks prove global positivity (`det H_2 = -9`), that nonzero $H^2$ breaks PD Gram forms (Pauli $I_4 \succ 0$), and that one zero pin resolves odd parity ($s_a \oplus s_b \oplus s_c = m$).

---

## 1. Primitive Axioms

- **Axiom XII.1 (Central & Twisted Finite-Group Extension Cohomology):** For quotient $Q$, abelian kernel $A = \mathbb{Z}/m\mathbb{Z}$, and action $\phi : Q \to (\mathbb{Z}/m\mathbb{Z})^\times$, product $(a, g) \cdot (b, h) = (a + \phi(g)\,b + \omega(g, h) \bmod m,\; g h)$ is associative iff $\omega$ obeys
  $$\phi(g)\,\omega(h, k) - \omega(gh, k) + \omega(g, hk) - \omega(g, h) \equiv 0 \pmod m \qquad (\forall\, g, h, k \in Q).$$
  Section re-charting $u : Q \to A$ shifts $\omega$ by $(\delta_\phi u)(g, h) = \phi(g)\,u(h) - u(gh) + u(g) \pmod m$, classifying extensions strictly by cohomology class $[\omega] \in H^2(Q, A_\phi)$.
- **Axiom XII.2 (Coprime Toric Transposition Parity):** On the $p \times q$ grid ($\gcd(p, q) = 1$, $p, q$ odd primes), row-major $\alpha(i, j) = q i + j$, column-major $\beta(i, j) = p j + i$, and diagonal torus $\gamma(i, j) = (e_p i + e_q j) \bmod pq$ compare strictly by permutation sign.
- **Axiom XII.3 (Exact Rational Linear Duality & Remainder-Chain Root Isolation):** Every rational linear program ($\max c^T x$ s.t. $Ax \le b, x \ge 0$) pairs primal $x \in \mathbb{Q}^n$ with dual $y \in \mathbb{Q}^m_{\ge 0}$; every non-constant $P(x) \in \mathbb{Q}[x]$ generates an exact signed remainder chain $p_0, \dots, p_s$ and resultant $\operatorname{Res}(P, P')$ over $\mathbb{Q}$.
- **Axiom XII.4 (Chart-Invariant Artifact Stripping & Blind-Fiber Synthesis):** Given `Whole` $W = (K, \Omega)$ and derivation DAG $G_{\mathrm{deriv}}$, source invariants separate strictly from chart artifacts under relabeling/rezoning, while unresolved alias fibers synthesize canonical **next-coordinate readers** extending $\Omega$.

---

## 2. Universal Laws (Derived With Reasons)

1. **Split vs. Non-Split $H^2$ Extensions, Projective-Multiplier Positivity & Gauge-Invariant Holonomy:**
   - Reducing coboundary matrix $U D_{\mathrm{cob},\phi} V = \operatorname{diag}(d_1, \dots, d_k, 0, \dots, 0)$ via `Face XI` separates split semidirect products ($\gcd(d_i, m) \mid (U \omega)_i$, $m \mid (U \omega)_i$ for $i > k$) from non-split $H^2$ classes (`[omega] != 0`); central extension commutator equals $[(0, g), (0, h)]_E = (\omega(g, h) - \omega(h, g) - \omega(1_Q, 1_Q), 1_Q)$.
   - The real representatives $I,X,Z,XZ$ anticommute at $X,Z$ and have normalized Hilbert–Schmidt Gram matrix $I_4$. Replacing $XZ$ by $Y=iXZ$ preserves the Gram matrix under $G_{ab}=\tfrac12\operatorname{tr}(U_a^\dagger U_b)$. Plain transpose agrees on the real representatives. At $Y$ it gives a diagonal entry of $-1$, while the adjoint gives $+1$. Positive definiteness and the obstruction to a group splitting coexist here.
   - For general Hermitian graph Grams $G_\Gamma$ with arbitrary unequal complex edges $g_e \in \mathbb{Q}[i]$ (zero privileged real edges), vertex gauges $D G D^\dagger$ leave $\det G_\Gamma$ invariant identically as the Sachs cycle-cover holonomy expansion ($\det G_{C_n}(r, \theta) = 2 r^n [T_n(1/(2r)) - (-1)^n \cos\theta]$, locking 3-cycle all-phases threshold $r_* = 1/2$; [Universal Transition Connections](../relations/universal_transition_connections_and_relative_offsets.md) §2). *(Reason: unimodular $U, V$ decouple congruences mod $m$, trace inner products cancel vertex unitary gauges $D$, and cycle covers retain closed loop holonomies.)*

2. **Quadratic Reciprocity as Pure Toric Grid-Transposition Parity Cocycle:**
   - Multiplication $\pi_a(x) = a x \bmod p$ has permutation sign equal to the Legendre symbol $\operatorname{sgn}(\pi_a) = a^{(p-1)/2} \bmod p \in \{-1, +1\}$. On the $p \times q$ grid, composition $\operatorname{sgn}(\alpha \to \gamma)\cdot\operatorname{sgn}(\beta \to \gamma) = \operatorname{sgn}(\alpha \to \beta) = (-1)^{\binom{p}{2}\binom{q}{2}}$ evaluates identically to
     $$\left(\frac{q}{p}\right)\left(\frac{p}{q}\right) = (-1)^{\frac{p-1}{2}\frac{q-1}{2}}.$$
     *(Reason: a primitive root acts as a $(p-1)$-cycle of sign $-1$, and grid transposition reverses pairs $i_1 < i_2, j_1 > j_2$ counting $\binom{p}{2}\binom{q}{2}$.)*

3. **Exact Rational Linear Strong Duality vs. Infeasibility Certificate:**
   - Rational pivoting on $\max c^T x$ s.t. $Ax \le b, x \ge 0$ terminates finitely in one of three exact outcomes: optimal $(x^*, y^*) \ge 0$ with zero duality gap $c^T x^* = b^T y^*$ and complementary slackness; Farkas infeasibility $y \ge 0, y^T A \ge 0, y^T b < 0$; or unbounded ray $Ad \le 0, c^T d > 0$. *(Reason: $0 \le (y^T A)x \le y^T b < 0$ is impossible.)*

4. **Signed Remainder-Chain Root Isolation, Multivariate Reduced Ideals ($S$-Polynomials) & Lie-Jet Stabilization:**
   - *Univariate root isolation & resultants:* For a nonconstant polynomial $P$, use its square-free part $P_{\mathrm{sf}}=P/\gcd(P,P')$ and signed remainder chain $p_{k+1}=-\operatorname{rem}(p_{k-1},p_k)$. The sign variation $V$ ignoring zero entries is the **right-hand variation** at a square-free root: the first two entries $P_{\mathrm{sf}}$ and $P'_{\mathrm{sf}}$ change from opposite signs to the same sign across that root, while the other chain zeros do not change the variation. Thus $V(a)-V(b)$ counts distinct roots in $(a,b]$, including a root at $b$ but excluding one at $a$. Subtract $[P_{\mathrm{sf}}(b)=0]$ for the open interval; add $[P_{\mathrm{sf}}(a)=0]$ for the closed interval. This gives exact partition accounting across any finite collection of consecutive intervals: half-open counts add directly, whereas open counts must retain actual shared boundary roots. Repeated roots are a separate discernment, detected by $\operatorname{Res}(P,P')=0$; the zero polynomial, unlike a nonzero constant, has infinitely many real roots. The shared polynomial engine now supplies these distinctions to both root isolation and the spectral/Laguerre checks.
   - *Multivariate reduced ideals & Lie-jet stabilization:* Iterated $S$-polynomial reduction closes generating ideals into unique canonical reduced bases over $\mathbb{Q}$, Rabinowitsch radical membership tests $h \in \sqrt{I}$ via $\langle I, 1 - t h\rangle = \langle 1 \rangle$, and ascending Lie-derivative ideal chains $I_k = \langle D, L_F D, \dots, L_F^k D \rangle$ stabilize finitely over $\mathbb{Q}$. *(Reason: interior remainder sign transitions preserve $V$, $S$-polynomial closure eliminates leading monomials, and Noetherian polynomial rings stabilize ascending chains finitely.)*

5. **Unimodular 2D Lagrange & Multi-Dimensional Rational LLL Lattice Reduction:**
   - Exact rational Gram–Schmidt orthonormalization paired with nearest-integer size reduction ($|\mu_{ij}| \le 1/2$) and Lovász condition ($\delta = 3/4 \in \mathbb{Q}$) terminates finitely with unimodular $U \in \mathrm{GL}_m(\mathbb{Z})$ giving $B_{\mathrm{red}} = U B$ (shortest nonzero 2D vector when $2|u_1 \cdot u_2| \le \|u_1\|^2 \le \|u_2\|^2$, and exact algebraic minimal polynomials in higher dimension). *(Reason: elementary integer row steps multiply by $\det \pm 1$ while strictly lowering integer lattice potential.)*

6. **Artifact Stripping, Blind-Fiber Synthesis, Graded Annihilators, $K_0(M)$ Collapse & Minimal Quotient Automata:**
   - *Artifact stripping & next-coordinate synthesis:* Deduplicating `MUTUAL_EQUIVALENCE` views and filtering $G_{\mathrm{deriv}}$ descendants distinguishes `REDISPLAY`, `GENUINE_REFINEMENT`, `COARSENING`, and `CHART_ARTIFACT`; whenever $|D(S; t)| > 0$, partitioning alias blocks $[x]_{E(S)}$ by target values constructs an explicit minimal-image next reader $q_{\mathrm{next}}$ closing $|D(S \cup \{q_{\mathrm{next}}\}; t)| = 0$ openly across unbounded refinement steps, while `SymbolicDiscoveryEngine` extracts overdetermined minimal recurrences and bivariate polynomial annihilators over $\mathbb{Q}$.
   - *Algebraic annihilator, $K_0(M)$ & minimal DFA separation:* Graded dimension profiles such as `(1, 2, 1)` fail to distinguish $\mathbb{Q}[x, y]/(x^2, y^2)$ from $\mathbb{Q}[x, y]/(x^2, x y, y^3)$ until maximal-ideal annihilator intersection $\bigcap_i \ker M_{x_i}$ separates dimension `1` vs. `2` ([Galois & Number Rings](../relations/galois_sheaves_lie_and_number_rings.md) §2); absorbing monoid elements ($z + x = z$) collapse universal group completion $K_0(M)$ completely to `{0}`; and right-congruence refinement collapses redundant finite acceptors to minimal state quotients while proving non-regularity of $\{0^n 1^n : n \ge 0\}$ ([Logic & Games](../relations/logic_categories_games_and_optimization.md) §1). *(Reason: partitioning unresolved fibers guarantees within-block $q_{\mathrm{next}}$ agreement iff target agrees, and graded counts alone erase generator multiplication structure.)*

   The four kernel comparisons presuppose a common domain. In rows $(x,y,t)=(0,\mathrm{VOID},0),(0,1,1)$ the intersection has one row. Its kernels coincide. One completion of the missing cell distinguishes the targets and another identifies them. Removing $y$ as a duplicate of $x$ would destroy a live experimental question. The discovery tool records both row domains and retains these views.

   In the CSV audit, select `y` with `--known y` and `t` with `--target t`. The two data rows have indices 0 and 1. Only row 1 supports the comparison. Enter 0 in the blank and both rows support the dependency. Enter 1 and the rows contradict it. `known_target_scope` distinguishes these outcomes and `known_target_rows` identifies the evidence for each. A domain with no jointly observed row has its own status. The determining bases are computed on the rows readable for each proposed basis.

---

## 3. Structural Obstructions & Impossibility Laws

1. **Equal Quotient & Kernel Never Determine the Extension Group:** Both $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ (`[omega] = 0`) and $\mathbb{Z}/4\mathbb{Z}$ (`[omega] != 0`) extend $\mathbb{Z}/2\mathbb{Z}$ by $\mathbb{Z}/2\mathbb{Z}$; discarding $\omega$ erases group structure.
2. **Symmetric 2-Cocycles Cannot Yield Non-Commutative Central Extensions:** When $\omega(g, h) = \omega(h, g)$ over commutative $Q$, central extension $E$ remains commutative (`Q_8` requires antisymmetric defect).
3. **Floating-Point Simplex & Root-Finding Fabricate Feasibility and Miss Coalesced Roots:** Tolerance arithmetic accepts infeasible cones and miscounts roots near $\operatorname{Res}(P, P') = 0$.
4. **Circular Readers & Unstripped Redisplays Corrupt Model Discovery:** Omitting $G_{\mathrm{deriv}}$ cycle guards or equivalence collapsing ranks tautological re-encodings above true independent coordinates.
5. **Unimodular 2D Reduction Leaves Higher-Rank Torsion Intact:** General integer lattices require full unimodular diagonalization (`Face XI`) to surface invariant factors $d_i > 1$.

---

## 4. Canonical Minimal Realizations & Exact Witnesses

- **Split vs. Non-Split $H^2$ Witnesses:** $\omega = 0$ splits $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$, while $\omega(1, 1) = 1$ yields non-split $\mathbb{Z}/4\mathbb{Z}$; over $V_4$, antisymmetric $\omega$ realizes order-8 quaternion extension $Q_8$.
- **Toric Quadratic Reciprocity Witness:** On distinct primes in `{3, 5, 7, 11, 13}`, grid signs satisfy $\operatorname{sgn}(\alpha \to \gamma)\operatorname{sgn}(\beta \to \gamma) = (-1)^{\frac{p-1}{2}\frac{q-1}{2}}$ (`(3, 7) -> -1`, `(5, 7) -> +1`).
- **Linear Strong Duality vs. Infeasibility Twin Witness:** $\max 3x_1 + 5x_2$ yields $x^* = (2, 6), y^* = (0, 3/2, 1)$ with $c^T x^* = b^T y^* = 36$; infeasible system $x_1 + x_2 \le 2, -x_1 - x_2 \le -5$ yields certificate $y = (1, 1) \ge 0$ (`y^T A = 0, y^T b = -3 < 0`).
- **Exact Root Isolation & 2D LLL Witness:** $(x - 1)(x - 3)(x - 5)$ gives $\operatorname{Res} = -256 \neq 0$ (`3` roots in `(0, 6)`), vs. $(x - 2)^2(x - 5)$ (`Res = 0`, `2` distinct roots); skewed basis `(17, 12), (24, 17)` ($\det = 1$) reduces unimodularly to $\|u_1\|^2 = 1$.

---

## 5. Applied Operational Procedures (How to Use Face XII)

1. **Classify Finite-Group 2-Cocycle Extensions:** Verify 2-cocycle closure across all $|Q|^3$ triples and reduce $D_{\mathrm{cob},\phi}$ via Smith reduction (`Face XI`) to return splitting $u$ or $[\omega] \neq 0$.
2. **Solve Linear Programs Exactly Over $\mathbb{Q}$:** Run rational two-phase simplex to certify $(x^*, y^*)$ with $c^T x^* = b^T y^*$ or emit Farkas proof / unbounded ray.
3. **Isolate Real Polynomial Roots & Collisions:** Each successive gcd $P_{j+1}=\gcd(P_j,P_j')$ removes exactly one from every root multiplicity. If $n_j$ is the distinct-root count in the actual interval for $P_j$, then $n_{j-1}-n_j$ counts roots of multiplicity exactly $j$. Endpoint counts follow the same rule, and summing the odd entries counts the actual interior sign reversals. [Increasing elapsed time with instantaneous zero rate](https://github.com/TheCosmicPattern/dossiers/blob/7c05d8d2fcce8ea95199954b0be40f4d0db25f4d/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-rates-belong-to-the-interval) uses precisely this distinction. The resultant still detects whether any root (real or nonreal) is repeated; it cannot supply these multiplicities.
4. **Strip Chart Artifacts & Synthesize Minimal Next Coordinates:** Deduplicate equivalences, prune $G_{\mathrm{deriv}}$ descendants, and construct $q_{\mathrm{next}}$ from any surviving alias fiber over $(W, S, t)$.
5. **Find indispensable observations.** For an injective binary packet map $T$ with $\ker K=\operatorname{im} T$, a zero column of the check matrix $K$ allows the corresponding packet bit to change alone. Deleting that output row of $T$ lowers its rank by one. The column is a loop of the checks and the row is a coloop of the observations.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V1, V5)` — 4 Triangles, 8 Links)

Face XII lives at the seam where local observations either glue into a global structure or expose an exact algebraic obstruction ($H^2$ class, Farkas certificate, repeated root, or blind fiber) that names the missing coordinate:

- **$\to$ Core & Discovery Synthesis:** Extension $H^2(Q, A_\phi)$ extends `Face I` and `Face VI` carries to non-abelian extensions; toric transposition proves quadratic reciprocity directly off `Face VII`'s torus; artifact-stripping synthesis unifies `Face I` fibers, `Face V` coloop audits, `Face VIII` evidence pairing, `Face IX` basepoint invariance, and `Face XI` integral reduction.
- **$\to$ Causal, Functorial & Anti-Topography Routing ([Face XIV](information_and_causal_intervention.md), [Face XV](typed_categories_and_functoriality.md)):** Causal-intervention separation routes to [Face XIV](information_and_causal_intervention.md), while small categories, diagonalization obstructions, and functorial anti-topography route to [Face XV](typed_categories_and_functoriality.md) (paired with [Residual Transport](../relations/residual_transport_and_compactification_walls.md) and [Logic, Categories & Games](../relations/logic_categories_games_and_optimization.md)).
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V1, V5)` of $K_6$, Face XII closes four opposite triangles:
  - **`V0` triangle:** [Face I](relational_whole.md) `(V0, V1)` $\leftrightarrow$ [Face XI](refinement_holonomy_and_torsion.md) `(V0, V5)` — blind-fiber synthesis and unimodular reduction turn unresolved alias ties into explicit next-coordinate readers;
  - **`V2` triangle:** [Face V](source_substantiation.md) `(V1, V2)` $\leftrightarrow$ [Face XIII](certified_archimedean_completion.md) `(V2, V5)` — indispensable packet coloops and Sturm root isolation separate exact algebraic multiplicity from floating-point drift;
  - **`V3` triangle:** [Face VI](sectioned_quotient_folds.md) `(V1, V3)` $\leftrightarrow$ [Face XIV](information_and_causal_intervention.md) `(V3, V5)` — arithmetic 2-cocycles and causal intervention distinguish chart shifts from structural dependence;
  - **`V4` triangle:** [Face VIII](paired_evidence_and_exclusion.md) `(V1, V4)` $\leftrightarrow$ [Face XV](typed_categories_and_functoriality.md) `(V4, V5)` — paired refutation warrants and relabeling invariance keep genuine algebraic obstructions separate from chart artifacts.
