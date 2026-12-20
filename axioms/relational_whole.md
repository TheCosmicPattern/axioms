# Face I — Multi-Epimorphic Relational Whole

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V0, V1)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Given any collection of records, sensors, or tables read through multiple mutually constraining views, this face determines **whether one set of views fixes another** without fitting a model or choosing a metric, finds the **exact minimal non-circular views** required to resolve remaining ties, separates **true joint constraints from phantom marginals**, and reconstructs hidden roles directly from what the rest excludes.
>
> **Misunderstanding Addressed**: Joining relational structure (`V0`) to shared observations (`V1`), this edge refutes four foundational illusions (`M01`, `M02`, `M07`, `M08`): that one privileged base must sit at the root, that remainders and exclusions are noise to discard, that `0`, `False`, `()`, `VOID`, and `AtLeast` collapse into one zero, and that marginal agreement or derived columns provide independent global evidence (`2`-way marginals fabricate `4` phantom XOR tuples, and coarse subgroupings reverse a `4/9` majority).

---

## 1. Primitive Axioms & Exact Vocabulary

| Symbol | Shared Term | Exact Definition |
|---|---|---|
| $K$ | **Situated Occurrences (implicit local domain)** | Situated occurrences retaining exact count and identity (`occurrence != displayed value`) — matching `relational-distinction`'s implicit locality lens ($P_s + Q_s = I$), never an imposed external container box or coordinate carrier (`collatz/CARRIER_BIAS.md`). |
| $\Omega = \{q_j : K \twoheadrightarrow I_j\}_{j \in J}$ | **Mutually Constraining Views (selection / content)** | Arbitrary finite family ($|J| \ge 0$) of typed surjective observations onto attained images $I_j = q_j(K)$. |
| `VOID` ($\_\_\_\_$) | **Out-of-Scope Absence** | Typed structural absence; unequal to `0`, `False`, `()`, or `None`, and kept outside every equating tie class (blocks of $E(S)$ where exact readings agree). |
| `AtLeast(b)`, `AtMost(b)` | **One-Sided Precision Bound** | Exact $\mathbb{Z}/\mathbb{Q}$ inequality reading; never merges with exact scalars or other bounds inside an equating tie class, while still participating in spread and ordering. |
| $G_{\mathrm{deriv}}$ | **Derivation Graph (derivation / mechanism)** | Directed dependency graph recording which views were computed from others. |
| $E(S)$ | **Kernel Equivalence (Equating partition)** | $\{(x, y) \in K^2 : \forall j \in S,\; q_j(x), q_j(y)\text{ exact equating},\; q_j(x) = q_j(y)\}$. |
| $\mathrm{Alias}(S)$ | **Interior Alias Fiber** | Off-diagonal kernel $E(S) \setminus \Delta_K$; value-scoped $\mathrm{Alias}_S(v) = (q_S^{-1}(v)^2) \setminus \Delta_K$. |
| $D(S; g)$ | **Distinction Defect** | $(E(S) \setminus E(g)) \cap (\operatorname{dom} S \cap \operatorname{dom} g)^2$: common-domain pairs left tied by $S$ that $g$ separates. |
| $\mathrm{Comp}_S(v)$ | **Exterior Complement** | Carrier-relative exclusion $K \setminus q_S^{-1}(v)$; satisfies $K = q_S^{-1}(v) \sqcup \mathrm{Comp}_S(v)$. |
| $N(\Omega)$ | **Self-Generated Anti-Incidence** | $\bigl(\prod_{j \in J} I_j\bigr) \setminus q_\Omega(K)$: forbidden joint readings generated strictly from attained images $I_j$. |
| $\sigma_W$ | **Signed Presence Field** | $\mathbf{1}_{A_W} - \mathbf{1}_{N(\Omega)}$ on $U = \prod_{j \in J} I_j$ ($A_W = q_\Omega(K)$). |
| $(q, s, r)$ | **Sectioned Short Exact View** | $0 \to \ker(q; s) \to K \underset{s}{\overset{q}{\rightleftarrows}} I \to 0$ with image $y = q(x)$, set-theoretic section lift $\hat{x} = s(y)$, residual $u = r(x, \hat{x}) \in \ker(q; s)$, and reconstruction $\mathrm{recompose}(\hat{x}, u) = x$ (split-exact strictly when $s$ is a homomorphism). |
| $\mu_f(T),\; \phi_i$ | **Dispersed Relative Effect** | Alternating-subset interaction $\mu_f(T) = \sum_{U \subseteq T}(-1)^{|T \setminus U|} f(U)$ and equal-split share $\phi_i = \sum_{T \ni i} \mu_f(T)/|T|$. |

- **Axiom I.1 (Nonsymmetric Ordered Substrate, Situated Carrier & Coupled Views):** Raw composite forms begin as nonsymmetric, non-associative, non-commutative, rank-free ordered planar trees (`Tree_A(Sigma)`) retaining every address, operation label, and intermediate state before any quotient is applied. A relational Whole $W = (K, \Omega)$ consists of a situated carrier $K$ and a finite family of mutually constraining surjective views $\Omega$.
- **Axiom I.2 (Strict Value Typing & Reconciled Sentinel Taxonomy):** Equality is strictly typed (`False != 0`, `True != 1`, `() != (0,)`; exact $\mathbb{Z}/\mathbb{Q}$ scalars only). Every absence or precision cap carries typed provenance reconciled with [Face VIII](paired_evidence_and_exclusion.md)'s six-way taxonomy (`VOID` = typed out-of-domain absence distinct from scalar `0`, `NIL = ()` = empty tuple distinct from `(0,)`, `AtLeast(b)` / `AtMost(b)` = one-sided rational precision bounds, plus modal/temporal exclusions): `VOID` and one-sided bounds never join an interior equating tie class.
- **Axiom I.3 (Basis-Local Scope, Contact Modulation & Expression vs. Attained Domain):** Inside a declared basis record $B$ (source relation, carrier, units/apparatus, admitted views, comparison direction), calculation dependency $R \le_B S$ is a basis-local preorder in $G_{\mathrm{deriv}}$; changing $B$ can change the preorder. Scope is active, not merely administrative: choosing a carrier, modulus, stride, or character dither calibrates which contact interactions come through into attained fibers versus cancelling into interior aliases or spilling into overflow across enlargements $K \hookrightarrow K'$. Whenever an algebraic expression has wider domain $X_{\mathrm{expr}}$ than source domain $X_B$, both $\mathrm{Ret}_{\mathrm{source}} = \mathrm{Ret}_{\mathrm{expr}} \cap X_B$ and $\mathrm{Overflow} = \mathrm{Ret}_{\mathrm{expr}} \setminus \mathrm{Ret}_{\mathrm{source}}$ stay strictly distinct.
- **Axiom I.4 (Label-Free Relational Core):** Stripping occurrence names and value labels leaves the label-free core $\mathfrak{R} = [K; (E_j)_{j \in J}]$, preserving exact tuple multiplicity, the partition lattice, and every functional dependency $E(S) \subseteq E(T)$.
- **Axiom I.5 (Separation of Five Complements, Eight Absences & Four Zeros):** Keep five complements distinct unless bridged explicitly: register bitwise flip (`mask ^ c`), width-wall negation ($x \mapsto -1 - x$), carrier exclusion ($K \setminus q_S^{-1}(v)$), self-generated anti-incidence ($N(\Omega)$), and floor/ceiling gap swap ($V \sqcup H = \{0, \dots, B-1\}$). Across sibling repositories, these five complements refine `relational-distinction`'s **three NOTs** (*containment-NOT* $K \setminus q_S^{-1}(v)$, *distinction-NOT* $\overline{E}_q$ / $N(\Omega)$, and *relation-NOT* involution $-1-x$ / `mask ^ c`) and `dossiers`'s **three complements** (*Window/9s*, *Period/All's*, *Whole's*). Keep eight absences (`Exterior-Complement`, `Alias-Fiber`, `Excluded-Possibilities`, `NULL`, `VOID`, `NOR`, `NIL`, `Open-Continuation`) and four zeros (`(0,)`, `()`, `a/0`, `VOID`) strictly separated.
- **Axiom I.6 (Six Quantified Subdefinitions & Anti-Topography Precedence):** Every declared perspective splits cleanly into six objects: (1) **Tableau** ($K$ and view values), (2) **Legend** (sentinel typing and $G_{\mathrm{deriv}}$), (3) **Allocation** (fibers $F_S(v)$ and counts), (4) **Separation Profile** (defects $D(S; g)$ and minimal hitting sets), (5) **Seam & Horizon Ledger** (sectioned residuals $u = r(x, \hat{x})$ and carries), and (6) **Implicative Complement** ($N(\Omega)$ and $\mathrm{Comp}_S(v)$). Always inspect the negative rendition and dispersed multi-way interactions $\mu_f(T)$ *before* imposing metrics, smoothing, or coordinate carriers.
- **Axiom I.7 (Reciprocal-Bound Roles, Six Aperture Layers & 8-Operation Contract):**
  - Keep four reciprocal-bound roles distinct — **Boundless** (full witness set $W$), **Bounds** (reading family $\Pi = (\pi_a)_a$), **Bound** (attained image $\Pi(W)$), and **Bind** (kernel pair $W \times_{\Pi(W)} W$) — across six unequal aperture layers (`Occurrence`, `Aperture`, `Address`, `Code`, `Phase` $P = (R, T, q)$, `Carrier Transport` $(\tau_{ij}, \mathrm{Pre}_{ij}, \mathrm{Res}_{ij})$).
  - Uninstantiated repair locus $L_F(x)$ auto-fills $v$ iff $L_F(x) = \{v\}$ on a complete source domain (empty = conflict, plural = ambiguity, unclosed = open continuation — zero default fill).
  - Target determination resolves into three mutually exclusive verdicts (unique state fixed; target fixed modulo genuine symmetry with $U = 0 < |F_\Omega|$; or unresolved ambiguity) paired with seven non-mergeable negative-space types (`zero value`, `absent record`, `undefined operation`, `empty fiber`, `nonempty unresolved fiber`, `genuine invariance`, `out-of-domain candidate`).
  - Cross-representation bridges declare the **8-Operation Interoperable Transport Contract** across `{Split, Re-reference, Compose, Join, Reflect, Refine, Eliminate, Certify}` (`Source/Target`, `Map`, `Retained information`, `Kernel/fiber`, `Law`, `Lift`, `Boundary`, `Consequence`), obeying the interface bound $\lceil \log_2 \max_y |g(f^{-1}(y))| \rceil$ bits (exact $\operatorname{wt}(a \oplus b)$ orientation bits given $(a \mathbin{\&} b, a \oplus b)$).

---

### Equality across places

Supply the same sort name for columns that admit only a common renaming, for example `object_free_core(role_sorts={"left":"X","right":"X"})`. At fixed row and column positions, the first occurrence of each exact value assigns its code throughout that sort. The report also records which columns admit each used value, and the column memberships of every unused exact value. For exact carriers this characterizes renaming in both directions. Matching used codes identifies the corresponding values, and matching unused memberships permits a bijection on the rest. Any such renaming preserves all three records. The nominal view in `reveal_ten_dimensions` accepts the same sorts.

For example, rows `(0,0),(1,1)` and `(0,1),(1,0)` have identical partitions in each column. A common renaming preserves equality within a row, so it cannot take the first table to the second. Independent column renamings can. A declared carrier may also contain a bound at a place no row occupies. The report lists these declarations separately from unresolved occupied cells. An exact table can still have an incompletely specified carrier.

For the reverse lookup in `actor_outward`, an exact output of 3 and another output bounded below by 4 leave exactly one possible source for a permitted 3. At a lower bound of 3 the other row remains possible. Each candidate retains all reasons, source row indices and unresolved row indices. Repeating a source label creates separate rows. The row-by-row `scene_decisions` also retains overlapping exclusions and distinguishes the Boolean value `False` from the number 0.

## 2. Universal Laws (Derived With Reasons)

1. **Active Exclusion Return, Blocker Involution, Dual Wholes & Mutual-Complement Covers:**
   - *Forbidden-rest return:* Given $\mathcal{R} \subseteq A \times R$ with forbidden-rest profile $\mathrm{Forb}(a) = \{r \in R : (a, r) \notin \mathcal{R}\}$, $A(r) = \{a \in A : r \notin \mathrm{Forb}(a)\}$ recovers every fiber identically ($a \sim a' \iff \mathrm{Forb}(a) = \mathrm{Forb}(a')$).
   - *Clutter blocker involution:* For downward-closed compatible family $\mathcal{F} \subseteq 2^C$ with minimal conflicts $\mathcal{M} = \min(2^C \setminus \mathcal{F})$ and minimal release sets $b(\mathcal{M})$, $b(b(\mathcal{M})) = \mathcal{M}$.
   - *Dual Wholes & mutual-complement covers:* Promoting $N(\Omega) = U \setminus A_W$ into $W^{\mathrm{Comp}}$ obeys $\mathrm{Comp}_U(\mathrm{Comp}_U(W)) = A_W$ and $\sigma_{W^{\mathrm{Comp}}} = -\sigma_W$; promoting $K^2 \setminus \Delta_K$ into $W^{\mathrm{Alias}}$ turns distinction defects $D(S; g)$ into fiber lookups. On $R \subseteq I \times J$ ($|I| = r, |J| = n$) with $B_k(j) = \sum_{m \equiv 0 \pmod k}\binom{j}{m}$, column-covered counts $W(r, n, k)$ satisfy:
     $$W(r, n, k) = \sum_{j=0}^n (-1)^{n-j}\binom{n}{j} B_k(j)^r, \qquad W(r+s, n, k) = \sum_{a=0}^n \sum_{b=n-a}^n \binom{n}{a}\binom{a}{n-b} W(r,a,k) W(s,b,k).$$
     *(Reason: $U \setminus (U \setminus A_W) = A_W$, $b(b(\mathcal{M})) = \mathcal{M}$ by minimal hitting duality, and subset inclusion–exclusion over column support gives $W(r, n, k)$.)*

2. **Nonsymmetric Root Telescoping, Reassociation Displacement & Delayed-Observation Congruence:**
   - For any map $h : X \to G$ into an abelian group (no homomorphism assumption) with local operation defect $\delta_{a,h}(x, y) = h(x \star_a y) - h(x) - h(y)$ and internal-node tree defect sum $R_h(T) = \sum_{\text{internal }v} \delta_{a_v,h}(\mathrm{eval}(T_{vL}), \mathrm{eval}(T_{vR}))$:
     - *Root telescoping:* $h(\mathrm{eval}(T)) = \sum_{\text{leaves }\ell} h(\iota(\ell)) + R_h(T)$, and dynamic feedback $x_{j+1} = x_j \star_j \phi_j(x_j)$ obeys $h(x_n) = h(x_0) + \sum_{j<n} h(\phi_j(x_j)) + \sum_{j<n} \delta_{\star_j, h}(x_j, \phi_j(x_j))$.
     - *Reassociation displacement:* Between equal-leaf trees $T, T'$, $R_h(T) - R_h(T') = h(\mathrm{eval}(T)) - h(\mathrm{eval}(T'))$.
     - *Delayed-observation congruence:* Projection $q : X \to Y$ induces $q(x \star y) = q(x) \bar{\star} q(y)$ iff $\mathrm{Eq}(q)$ is a congruence.
     *(Reason: non-root internal nodes cancel once positively as parent and once negatively as child; congruent kernels guarantee representative independence.)*

3. **Partition Cardinality, Anti-Incidence, Non-Redundancy & Orthogonal Total-Variance Split:**
   - Across any finite Whole $W = (K, \Omega)$, $|D(S; g)| = \sum_{B \in E(S)} (|B|^2 - \sum_v |B \cap F_v|^2)$ and $|N(\Omega)| = \prod_{j \in J} |I_j| - |q_\Omega(K)|$; coordinate $c \in \Omega$ is non-redundant iff $E(\Omega \setminus \{c\}) \supsetneq E(\Omega)$, while $q_t \to q_d$ in $G_{\mathrm{deriv}}$ forces $E(q_t) \subseteq E(q_d)$.
   - For any exact rational observable $X : K \to \mathbb{Q}$ and view subset $S$, exact variance decomposes orthogonally into between-fiber explained variance and within-fiber alias variance (cross-linked in [Measure & Probability](../relations/measure_probability_and_martingales.md) §1):
     $$\operatorname{Var}(X) = \operatorname{Var}\bigl(\mathbb{E}[X \mid S]\bigr) + \mathbb{E}\bigl[\operatorname{Var}(X \mid S)\bigr], \qquad \mathbb{E}\bigl[\operatorname{Var}(X \mid S)\bigr] = 0 \iff D(S; X) = \varnothing.$$
     *(Reason: splitting $X - \bar{X} = (\mathbb{E}[X \mid S] - \bar{X}) + (X - \mathbb{E}[X \mid S])$ makes the inner product vanish on every $E(S)$-block.)*

4. **Factorization, Exclusion-Driven Certainty, Minimal Resolving Sets & Four Regimes:**
   - Target $q_B$ factors uniquely through $q_A$ iff $D(A; B) = \varnothing$ (on infinite $K$, a finite-image view closes universal $g$ by finite exhaustion iff $D(q; g) = \varnothing$). On equating slice $F_S(v_S)$ with excluded equating count $E_t(v_S) = |I_{t,\mathrm{eq}}| - R_t(v_S)$, certainty ($q_S = v_S \implies q_t = w^*$) holds iff $R_t(v_S) = 1$, even when $|F_S(v_S)| > 1$. Minimal hitting sets across $D(S; g)$ (excluding $G_{\mathrm{deriv}}$ descendants) identify minimal resolving views, and $(A, B)$ partitions exhaustively into `MUTUAL_EQUIVALENCE`, `STRICT_REFINEMENT`, `STRICT_COARSENING`, or `TRANSVERSE_COMPLEMENTARITY`. *(Reason: $E(A) \subseteq E(B)$ makes $\bar{q}(q_A(x)) := q_B(x)$ well-defined; excluding all but one target value forces slice uniqueness.)*

5. **Open $m$-Way Interference-Striping Overlay:**
   - Overlaid absent/present stripings ($B_{ij} \in \{0, 1\}$) reduce defects monotonically ($d_1 \ge d_2 \ge \dots \ge d_m$). Comparing purely via relative bit-differences $R_{jk}(x) = B_j(x) \oplus B_k(x)$ fixes signature $\sigma(x)$ up to global polarity inversion $\sigma \leftrightarrow \mathbf{1} \oplus \sigma$, achieving `relative_defect == 0` iff no complement-symmetric pair occurs in the carrier. *(Reason: fixing $B_0(x)$ determines every $B_k(x) = B_0(x) \oplus R_{0k}(x)$ up to 1 bit.)*

6. **Dispersed Relative Effect Conservation & Formal Planar-Tree Reversion:**
   - Collapsing duplicate views and excluding $G_{\mathrm{deriv}}$ descendants gives $\Delta_{\mathrm{dispersed}}(f) = f(\Omega) - \sum_{i \in \Omega} f(\{i\}) = \sum_{|T| \ge 2} \mu_f(T)$ and $\sum_{i \in \Omega} \phi_i = f(\Omega) - f(\varnothing)$.
   - Every formal power series $F_{\mathrm{ser}}(x) = x + \sum_{k \ge 2} c_k x^k$ admits exact rational inverse $G_{\mathrm{ser}}(F_{\mathrm{ser}}(x)) = x$ with $[x^n] G_{\mathrm{ser}}(x) = \frac{1}{n}[t^{n-1}](t / F_{\mathrm{ser}}(t))^n$; for $F_{\mathrm{ser}}(x) = x - x^2$, $[x^n]G_{\mathrm{ser}}(x) = \frac{1}{n}\binom{2n-2}{n-1}$ enumerates Axiom I.1's binary planar trees cleanly. *(Reason: Möbius inclusion–exclusion cancels interior subset sums to $\phi_i$, while Lagrange inversion solves $G_{\mathrm{ser}}(x) = x + G_{\mathrm{ser}}(x)^2$.)*

7. **Sectioned Quotient Views, Lift-Shift Cocycle, Four-Face Morphism Split & Transported Incidence:**
   - *Sectioned quotients and lift shifts:* A sectioned short exact view $(q, s, r)$ satisfies $\mathrm{recompose}(\hat{x}, u) = x$ (split-exact strictly when $s$ is a homomorphism) and composes as $(q_2 \circ q_1, s_1 \circ s_2)$. Shifting the section $s \mapsto s + h$ shifts the residual $u$ by $-h(q(x))$ and shifts the additive 2-cocycle $\kappa_s$ by the coboundary $\delta h$, while a transition $T : K \to K'$ incurs exact transport carry $\kappa_T(x) = T S(Ox) - S'(O'Tx) = N' - T N$.
   - *Four-face morphism split:* Every morphism $D : X \to Y$ splits cleanly into two short exact sequences — $0 \to \mathrm{NULL}(D) \to X \to \mathrm{ABILITY}(D) \to 0$ (kernel and coimage) and $0 \to \mathrm{FUNCTION}(D) \to Y \to \mathrm{VOID}(D) \to 0$ (image and cokernel) — with canonical isomorphism $\mathrm{ABILITY}(D) \cong \mathrm{FUNCTION}(D)$ and opposed remainders $\mathrm{Res}_X = AF - I_X$, $\mathrm{Res}_Y = FA - I_Y$.
   - *Transported incidence and symmetric relative offsets:* Under native continuation $T_{st} : X_s \to X_t$, incidence pulls back as $E_{s;t,j} = (T_{st} \times T_{st})^{-1}\operatorname{Eq}(q_{t,j}) = \operatorname{Eq}(q_{t,j} \circ T_{st})$. Changing both reading and occurrence obeys the symmetric expansion $A_1 x_1 - A_0 x_0 = A_0 \Delta x + \Delta A\,x_0 + \Delta A\,\Delta x = \bar{A}\Delta x + (\Delta A)\bar{x}$, and reading $A$ determines target $B$ across permitted comparisons $L \subset \mathbb{Z}^{(X)}$ **if and only if** $L \cap \ker A \subseteq \ker B$ ([Universal Transition Connections](../relations/universal_transition_connections_and_relative_offsets.md) §1). *(Reason: pulling back equality along a transition is kernel equality of the composite reading, and linear comparison pushes kernel inclusion through pushforward.)*

8. **Mutual Blocking Conservation, Signed Slice Join & Composed Boundary Birth:**
   - With shared fiber $H_\Omega(x) = [x]_{E(\Omega)}$, span $M = |K \setminus H_\Omega(x)|$, excluded count $E_{\mathrm{ex}}(x; S) = |K \setminus F_S(x)|$, remaining alias count $U(x; S) = |F_S(x) \setminus H_\Omega(x)|$, and contrast $D_{\mathrm{ctr}}(S) = 2|F_S(x)| - |K|$, conservation obeys $U + E_{\mathrm{ex}} = M$ and $(D_{\mathrm{ctr}}(\varnothing) - D_{\mathrm{ctr}}(\Omega)) U = (D_{\mathrm{ctr}}(S) - D_{\mathrm{ctr}}(\Omega)) M$; signed slice indicators join via $\chi_{H_0 \cap H_1} = (\chi_0\chi_1 + \chi_0 + \chi_1 - 1)/2$. Across stages $K \xrightarrow{p} I_1 \xrightarrow{R} I_2$:
     $$B_{R \circ p}(E) = \exists_R\bigl(B_p(E)\bigr) \;\cup\; \Bigl(\exists_R\bigl(\forall_p(E)\bigr) \cap \exists_R\bigl(\forall_p(K \setminus E)\bigr)\Bigr).$$
     *(Reason: $H_\Omega(x) \subseteq F_S(x) \subseteq K$ splits $K \setminus H_\Omega(x)$ disjointly, and $I_2$-fibers straddle $E$ iff they contain mixed or opposite-pure $I_1$-fibers.)*

9. **Involution Parity, Behavioral Equilibrium, Multiplicative Filtration, Spread & Order Regimes:**
   - Involution ($s^2 = \mathrm{id}$) separates `EVEN_PAIRED` from `ODD_CENTER` without numerals; action-word refinement of $E(\mathrm{obs})$ converges to bisimulation equilibrium; monomial spans $A_{\le k}(\Phi)$ measure minimal interaction order $k^*$; per-slice spread ($\max - \min$ or one-sided bound) measures quantitative looseness without a metric; order regimes classify sorted paths into `CONSTANT`, `MONOTONE`, `ANTITONE`, `ALTERNATING`, `MIXED`, or `UNCERTAIN_BOUND`. *(Reason: involution orbits have size `1` or `2`; polynomial filtration dimensions are coordinate-invariant under linear relabeling.)*

10. **Interval Certificates, Linear Determination Duality, Rational Zero-Sum Saddles & Lattice Kernels:**
    - *Two-bound intervals:* Finite integer intervals $[a_i, b_i] \subset \mathbb{Z}$ intersect iff every pair meets, with joint span $[\max_i a_i, \min_i b_i]$ certified by two indices.
    - *Linear & rational saddle duality:* For $A x = y$, functional $t^T x$ is rationally determined iff $\exists \lambda,\; \lambda^T A = t^T$ (even then integer congruences like $4\sum y_i = 5$ can fail integrality). For payoff $A$, mixed strategies $(p_{\mathrm{row}}^*, q_{\mathrm{col}}^*)$ certify rational minimax saddle value $v^* \in \mathbb{Q}$ iff $\max_i (A q_{\mathrm{col}}^*)_i = v^* = \min_j (p_{\mathrm{row}}^{*T} A)_j$ ([Logic & Games](../relations/logic_categories_games_and_optimization.md) §3). On $\mathbb{Q}_{>0}^n$, logarithmic exponents convert monomial laws $\prod_j q_j^{A_{ij}} = C_i$ into integer kernels before touching real prefactors. *(Reason: $\ker A \subseteq \ker t^T \iff t^T \in \operatorname{row}(A)$ over $\mathbb{Q}$, while saddle inequality chains force global optimality.)*

11. **Complementary Widths, Divisor-Poset Inversion, Top-Prime Peeling & Sharp $t$-Blind Integer Trades:**
    - *Complementary widths & divisor inversion:* For $b > m \ge 1$, $\{0, \dots, b - 1\} = \{\Phi_m(bx)(0)\} \sqcup \{b - 1 - \Phi_{b-m}(bk)(0)\}$. Divisor matrices $\zeta_{\mathrm{div}}(d, n) = [d \mid n]$ and $\mu_{\mathrm{div}}(n/d)[d \mid n]$ obey $\zeta_{\mathrm{div}} \mu_{\mathrm{div}} = I$, while $v \ge 2$ is prime iff $\gamma_m(v, 1) = \lfloor v/m \rfloor - \lfloor (v-1)/m \rfloor = 0$ for all $2 \le m < v$. For finite prime set $S$, $M_{\mathrm{rec}}(S) = \prod_{p \in S}\frac{p}{p-1} = N/D$ reconstructs $S$ cleanly by recursively peeling $p_{\max} = \max \operatorname{prime}(N)$.
    - *Sharp $t$-blind integer trades:* Any nonzero integer offset $\delta$ on $X_1 \times \dots \times X_k$ annihilated by all $t$-coordinate marginals ($1 \le t \le k - 1$) satisfies $\|\delta\|_1 \ge 2^{t+1}$ ($\sum \delta^+ = \sum \delta^- \ge 2^t$), attained on $(t + 1)$-subcubes and concentrated onto a single marginal via $\mathrm{GL}_k(\mathbb{F}_2)$ shear ([Universal Transition Connections](../relations/universal_transition_connections_and_relative_offsets.md) §1). *(Reason: no denominator factor $p - 1$ divides $p_{\max} > p - 1$, while slicing a $t$-blind trade across coordinate $t + 1$ yields two $(t - 1)$-blind slices.)*

---

## 3. Structural Obstructions & Impossibility Laws

1. **Singleton Attribution Failure:** Whenever $\Delta_{\mathrm{dispersed}}(f) \neq 0$, additive singleton attribution cannot reproduce $f(\Omega)$; interaction tensors $\{\mu_f(T)\}$ hold the coupled weight.
2. **Transverse Coarse Grouping Reversal:** Two transverse coarse groupings $q_{Z_1}, q_{Z_2}$ of one carrier $K$ can yield opposite group majorities while global share on $K$ stays constant.
3. **Composed Ambiguity Birth From Clean Stages:** Even when $B_p(E) = \varnothing$, stage 2 creates boundary ambiguity whenever $R$ merges opposite stage-1 certainties.
4. **Four-Cell Disagreement Closing Gap:** Leaving one off-core cell empty in $(F_\varnothing, F_{\{1\}}, F_{\{0\}}, F_{\{0,1\}})$ forces closing gap `xor_gap = 1`, because `3` never divides $4 = |\mathbb{F}_2^2|$.
5. **Complement-Symmetric Polarity Obstruction:** Under purely relative stripings ($B_j \oplus B_k$), complement pairs $(x, y)$ with $\sigma(y) = \mathbf{1} \oplus \sigma(x)$ form a 1-bit polarity kernel.
6. **Joint-Witness Quantifier Obstruction, Three Losses & Five Null-Place Archetypes:**
   - $\exists z \bigwedge_\alpha F_\alpha(x, z) \not\equiv \bigwedge_\alpha \exists z\, F_\alpha(x, z)$ and $\pi(\bigcap A_i) \subseteq \bigcap \pi(A_i)$ ($x=y, y=z, x\neq z$ over $\{0,1\}$ is pairwise consistent yet globally empty).
   - **Unexcited native atoms**, **omitted channels**, and **diagnostic kernels** remain strictly distinct even at equal cardinality.
   - Anchors classify into `I_NULL_EXCLUSION` ($E_{\mathrm{ex},\max} = 0$), `II_FREE_CARTESIAN_PRODUCT` ($|N(\Omega)| = 0$), `III_UNIFORM_POSITIVE_ALIAS_BUNDLE` ($\min U > 0$), `IV_MIXED_REGULAR_SINGULAR_STRATUM`, and `V_INTRINSIC_GAUGE_NULLSPACE` ($|H_\Omega| > 1$); inward scene narrowing leaves outward recovery injective strictly on singleton fibers.

---

## 4. Ten Coupled Dimensions, Movable Human Questions & Canonical Witnesses

Every Whole $W = (K, \Omega)$ projects across ten coupled dimensions while ten coequal movable interrogatives (`agent`, `content`, `epoch`, `position`, `derivation`, `mechanism`, `selection`, and `orientation`, paired everywhere with `exterior exclusions` and `interior alias fibers` and open past `10` whenever residuals demand) cut across all dimensions:

1. **Nominal** — Carrier typing, label-free core, scoped complements, basis exchange.
2. **Ordinal** — Non-commuting evaluation (`FIRST -> NEXT`), sum/difference balance, commutators, associators, support partitions.
3. **Temporal (interval)** — Contextual equilibrium, threshold interval bases, nested scales, lag stabilization, periodic wrapping.
4. **Spatial** — Fiber topology, involution symmetry, overlapping local placements, discrete packing, cycle-space fault isolation.
5. **Causal** — Kernel-inclusion factoring, sectioned short exact $(q, s, r)$, operator intertwining, transport carries, loop turns.
6. **Cardinal / Proportional** — Rational proportionality, four-point cross-ratios, order-free dyadic contraction, multi-modulus reciprocity.
7. **Differential** — Distinction defects, dispersed multi-way effect, nonlinear depth, local metric pullback, finite-increment cascades.
8. **Conditional** — Eight typed absences, five null-place archetypes, three-branch linear pencils, four-state attainability.
9. **Conjunctival** — Anti-incidence $N(\Omega)$, natural join vs. phantom marginals, mutual blocking, minimal witness sets, $m$-way stripings.
10. **Horizonal** — Complement/alias dual Wholes, additive carries, boundary flux, structured incompatibility, root-count exactification.

**Canonical Separating Witnesses:**
- *Transverse reversal:* `9` occurrences (`4` positive, `5` negative; global share `4/9`) flip `2-1` vs. `1-2` across two transverse 3-group partitions.
- *Open $m$-way overlay:* `12` occurrences under `4` stripings collapse defects `60 -> 24 -> 8 -> 0`, leaving `4` complement pairs `((0,11),(2,9),(3,8),(5,6))` resolved cleanly by a 5th mirror-even striping.

---

## 5. Applied Operational Procedures (How to Use Face I)

1. **Determine Exact Dependency & Minimal Missing Sensors (`Input`: table $K$, views $S$, target $g$, $G_{\mathrm{deriv}}$):** Partition $K$ into equating blocks $E(S)$ (keeping `VOID` and one-sided bounds outside); evaluate $|D(S; g)|$ directly (`0` certifies $q_g = \bar{g} \circ q_S$); otherwise strip $G_{\mathrm{deriv}}$ descendants and return minimal conflict hitting sets alongside slice spreads.
2. **Audit Phantom Combinations & Coarse Reversal (`Input`: joint table $K$, marginals $I_j$, groupings $Z_1, Z_2$):** Check $|N(\Omega)| = \prod |I_j| - |q_\Omega(K)|$ before joining marginals; whenever $(Z_1, Z_2)$ falls under `TRANSVERSE_COMPLEMENTARITY`, report global $K$-share beside subgroup majorities.
3. **Reconstruct Roles & Minimal Constraint Releases From Exclusions (`Input`: $\mathcal{R} \subseteq A \times R$ or constraints $C$):** Read $A(r) = \{a : r \notin \mathrm{Forb}(a)\}$ directly; compute blockers $b(\mathcal{M})$ on minimal conflict subsets $\mathcal{M}$ for minimal constraint releases.
4. **Verify Operation Compression (`Input`: raw operation $\star$, compression map $q$):** Test delayed-observation congruence; if violated, evaluate planar expression trees before applying $q$ and retain $R_q(T)$.
5. **Certify Interval/Linear Determination & Peel Prime Sets:** Emit $(\arg\max a_i, \arg\min b_i)$ for integer intervals; emit $\lambda^T A = t^T$ (with integral congruence check) or $w \in \ker A, t^T w \neq 0$ for linear maps; peel $p_{\max} = \max\operatorname{prime}(N)$ iteratively on $M_{\mathrm{rec}}(S)$.
6. **Decompose Fiber Variance & Certify Rational Saddles:** Split $\operatorname{Var}(X) = \operatorname{Var}(\mathbb{E}[X \mid S]) + \mathbb{E}[\operatorname{Var}(X \mid S)]$; verify $\max_i (A q_{\mathrm{col}}^*)_i = v^* = \min_j (p_{\mathrm{row}}^{*T} A)_j$ over $\mathbb{Q}$.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V0, V1)` — 4 Triangles, 8 Links)

No face stands alone: the space between Face I and each neighboring face is where raw equivalence partitions acquire algebraic, geometric, or closure structure — and where dropping the transition law produces systematic error:

- **$\to$ Discrete Packing ([Face II](discrete_incidence.md)):** Restricting $K = \mathbb{F}_q^n$ and $\Omega$ to linear checks annihilating $\mathbf{1}$ turns Face I's alias fibers into the code kernel $\ker H$ and its excluded space $N(\Omega)$ into nonzero syndrome cosets. Tight radius-1 packing then forces $q^r = (q-1)n + 1$, exposing why raw bitwise AND fabricates non-codewords (`28` on `[7,4,3]`) and why a single zero-syndrome pin can still hide parity `p = 1`.
- **$\to$ Continuous Geometry & Cascades ([Face III](partial_offset_continuum.md)):** Specializing $K = \mathbb{Z}$ or $\mathbb{Q}^n$ with shifted thresholds $\Phi_m(u)(h)$ and finite increments shows what happens when discrete fibers enter moving coordinates: omitted variables do not disappear, but resurface as curvature $K[v, v]$, moving-frame weight drift $\sum \dot{w}_i(x_i - b)$, and retarded Schur memory kernels.
- **$\to$ Residual Closure & Obstructions ([Face IV](residual_closure.md)):** Pairing sectioned short exact views and downstream blindness ($\mathrm{Eq}(q) \subseteq \mathrm{Eq}(f \circ q)$) with partial inverse defects $E_j = I - L Q_j$ turns failed checks into the exact coordinates of sequential closure $I - L Q^{[k]} = E_k \cdots E_1$, separating repairable coboundaries from displaceable $H^2$ classes and incompatible negative inertia.
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V0, V1)` of $K_6$, Face I closes four opposite triangles (paired with `NominalAppositionAndResidualWordEngine`), each naming the bridge across its seam:
  - **`V2` triangle:** [Face II](discrete_incidence.md) `(V0, V2)` $\leftrightarrow$ [Face V](source_substantiation.md) `(V1, V2)` — source-emitted binary addressing and self-returning decks prevent label drift from masquerading as structural identity;
  - **`V3` triangle:** [Face III](partial_offset_continuum.md) `(V0, V3)` $\leftrightarrow$ [Face VI](sectioned_quotient_folds.md) `(V1, V3)` — quotient–section–carry triples `(value, winding, carry)` keep discrete divisions invertible across continuum increments;
  - **`V4` triangle:** [Face IV](residual_closure.md) `(V0, V4)` $\leftrightarrow$ [Face VIII](paired_evidence_and_exclusion.md) `(V1, V4)` — separating support from refutation and `VOID` from `0` stops exclusion pressure from collapsing into scalar negation;
  - **`V5` triangle:** [Face XI](refinement_holonomy_and_torsion.md) `(V0, V5)` $\leftrightarrow$ [Face XII](cohomology_and_fiber_separation.md) `(V1, V5)` — integral torsion and $H^2$ extension classes measure exactly what survives when local views refuse to lift globally.
