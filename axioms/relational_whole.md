# Face I — Multi-Epimorphic Relational Whole

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V0, V1)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Can two records agree on everything we kept and still demand different answers? [Try four labels](#which-label-comes-back). Even when every pair occurs exactly once, the frequencies alone can lose the answer. The [program](../pure_relations/kernel.py) also keeps the actual rows.
>
> **Misunderstanding Addressed**: The three pairs of columns of the binary XOR table admit four extra triples when rejoined. Changing the grouping of nine observations can reverse the majority of groups while the overall share stays $4/9$. Compare [M01, M02, M07 and M08](../atlas/MISUNDERSTANDINGS.md) for the effects of changing a representation, dropping a carry, treating a blank as zero or reusing the answer as evidence.

---

## 1. Primitive Axioms & Exact Vocabulary

| Symbol | Shared Term | Exact Definition |
|---|---|---|
| $K$ | **Situated Occurrences (implicit local domain)** | Situated occurrences retaining exact count and identity (`occurrence != displayed value`) — matching `relational-distinction`'s implicit locality lens ($P_s + Q_s = I$), never an imposed external container box or coordinate carrier (`collatz/CARRIER_BIAS.md`). |
| $\Omega=(q_j)_{j\in J}$ | **Observations** | A finite family on $K$. On a complete table take $I_j=q_j(K)$ unless an ambient carrier is specified. The program also permits incomplete rows. |
| `VOID` ($\_\_\_\_$) | **Out-of-Scope Absence** | Typed structural absence; unequal to `0`, `False`, `()`, or `None`, and kept outside every equating tie class (blocks of $E(S)$ where exact readings agree). |
| `AtLeast(b)`, `AtMost(b)` | **One-Sided Precision Bound** | Exact $\mathbb{Z}/\mathbb{Q}$ inequality reading; never merges with exact scalars or other bounds inside an equating tie class, while still participating in spread and ordering. |
| $G_{\mathrm{deriv}}$ | **Derivation Graph (derivation / mechanism)** | Directed dependency graph recording which views were computed from others. |
| $E(S)$ | **Kernel equivalence** | On the rows where all roles in $S$ admit exact comparison, two rows are equivalent when they agree on every such role. |
| $\mathrm{Alias}(S)$ | **Interior Alias Fiber** | Off-diagonal kernel $E(S) \setminus \Delta_K$; value-scoped $\mathrm{Alias}_S(v) = (q_S^{-1}(v)^2) \setminus \Delta_K$. |
| $D(S; g)$ | **Distinction Defect** | $(E(S) \setminus E(g)) \cap (\mathrm{dom}\, S \cap \mathrm{dom}\, g)^2$: common-domain pairs left tied by $S$ that $g$ separates. |
| $\mathrm{Comp}_S(v)$ | **Exterior complement** | On the exact domain, the rows outside $q_S^{-1}(v)$. See [incomplete rows](#which-absence-can-we-infer) for partial evidence. |
| $N(\Omega)$ | **Anti-incidence** | The complement of the recorded joint support $A_W$ inside the specified product $U=\prod I_j$. |
| $\sigma_W$ | **Signed presence** | $\mathbf1_{A_W}-\mathbf1_{N(\Omega)}$ on $U$. |
| $(q,s,r)$ | **Section and residual** | A section selects $s(y)$ with $q(s(y))=y$. A residual $r$ must distinguish the members of each fiber for reconstruction. For an additive quotient one choice is $x-s(q(x))$. |
| $\mu_f(T),\phi_i$ | **Interactions and equal shares** | $\mu_f(T)=\sum_{U\subseteq T}(-1)^{\lvert T\setminus U\rvert}f(U)$ and $\phi_i=\sum_{T\ni i}\mu_f(T)/\lvert T\rvert$ for a rational value on every selection. |

- **Axiom I.1 (Relations and their presentations).** A finite table indexes occurrences by $K$ and observations by $\Omega$. Where a composite expression is given, `Tree_A(Sigma)` keeps its ordered children, operation labels and intermediate evaluations. A different grouping may give a different answer. No tree or evaluation order follows from a relation alone.
- **Axiom I.2 (Types).** Numeric values compare as exact integers and rationals. The implementation distinguishes `False` from 0, `True` from 1 and `()` from `(0,)`. Neither `VOID` nor a one-sided bound joins an exact tie. See [Face VIII](paired_evidence_and_exclusion.md).
- **Axiom I.3 (Basis-Local Scope, Contact Modulation & Expression vs. Attained Domain):** Inside a declared basis record $B$ (source relation, carrier, units/apparatus, admitted views, comparison direction), calculation dependency $R \le_B S$ is a basis-local preorder in $G_{\mathrm{deriv}}$; changing $B$ can change the preorder. Scope is active, not merely administrative: choosing a carrier, modulus, stride, or character dither calibrates which contact interactions come through into attained fibers versus cancelling into interior aliases or spilling into overflow across enlargements $K \hookrightarrow K'$. Whenever an algebraic expression has wider domain $X_{\mathrm{expr}}$ than source domain $X_B$, both $\mathrm{Ret}_{\mathrm{source}} = \mathrm{Ret}_{\mathrm{expr}} \cap X_B$ and $\mathrm{Overflow} = \mathrm{Ret}_{\mathrm{expr}} \setminus \mathrm{Ret}_{\mathrm{source}}$ stay strictly distinct.
- **Axiom I.4 (Label-free core).** On a complete table retain all row positions and the partition $E_j$ for each column. Their intersections recover tuple multiplicities and all dependencies $E(S)\subseteq E(T)$. Sharing a name between columns requires [additional information](#equality-across-places).
- **Axiom I.5 (Complements).** Flipping a register by `mask ^ c`, sending an integer to $-1-x$, excluding other rows, taking $N(\Omega)$ and filling the gaps of a floor staircase are different operations. In the vocabulary of Relational Distinction, containment, distinction and involution have different domains. Compare the window, period and whole complements in Dossiers. [The glossary](../terminology/GLOSSARY.md) separates exterior, alias, excluded possibilities, null, void, nor, nil and open continuation. A tuple containing zero, an empty tuple, undefined division and an unavailable reading cannot substitute for one another.
- **Axiom I.6 (What a description keeps).** Inspect the table, the typing and derivations, fiber membership and counts, separating observations, residuals and carries, and excluded combinations where these are given. Keep the observations that would decide whether a chosen description loses any necessary distinctions.
- **Axiom I.7 (Reciprocal-Bound Roles, Six Aperture Layers & 8-Operation Contract):**
  - Keep four reciprocal-bound roles distinct — **Boundless** (full witness set $W$), **Bounds** (reading family $\Pi = (\pi_a)_a$), **Bound** (attained image $\Pi(W)$), and **Bind** (kernel pair $W \times_{\Pi(W)} W$) — across six unequal aperture layers (`Occurrence`, `Aperture`, `Address`, `Code`, `Phase` $P = (R, T, q)$, `Carrier Transport` $(\tau_{ij}, \mathrm{Pre}_{ij}, \mathrm{Res}_{ij})$).
  - For a complete set of possible repairs $L_F(x)$, a singleton determines the repair. An empty set means conflict. More than one possible repair can still give a unique target value. Incomplete evidence can leave the result open. Never fill a missing value by zero.
  - A target can be constant on a fiber without any specified symmetry of the states. Distinguish a zero value, an absent record, an undefined operation, an empty fiber, unresolved alternatives, invariance and an out-of-domain candidate.
  - The transport questions (split, change reference, compose, join, reflect, refine, eliminate, certify) ask for the participants, map, retained information, fibers, law, lift, limits and consequence. One particular cost follows for finite tables. Suppose the sender knows the record and the recipient knows $f(x)$. A fixed-width binary message determining $g(x)$ needs exactly $\lceil\log_2\max_y |g(f^{-1}(y))|\rceil$ bits. Count the answers within a largest nonempty fiber for necessity and number them separately in each fiber for sufficiency. Given the AND and XOR of two words, every differing bit leaves two orientations. Recovering the ordered pair therefore costs one bit per difference.

### Which absence can we infer?

On an incomplete table use `comparison_rows`. Any exact disagreement excludes the row. Without one, the row is open if some requested place has no exact comparison. Otherwise it is a hit. `scoped_not` returns just the excluded occurrences. An unavailable value and a known zero do different work.

`anti_incidence` asks which tuples are absent from the recorded support. It keeps non-`VOID` labels, including declarations of bounds as labels. An absent tuple can still be possible in a completion. For example, declare the values `False` and 0, and record `False` twice. Its sign is positive and the sign of 0 is negative. Materializing the signs in an ordinary Python dictionary would merge the keys. The returned sets and mapping use the same typed equality as the rows. Converting them back to ordinary containers may erase a distinction.

Keep the same carriers through both complements. `not_whole().not_whole()` recovers the one occupied value, without the repetition or row labels. Even with no columns, the product has one tuple, `()`. That tuple is occupied precisely when a row exists. [Probe P6](../verification/probes.py) includes both cases and all subsets of eight labels.

---

### Equality across places

Supply the same sort name for columns that admit only a common renaming, for example `object_free_core(role_sorts={"left":"X","right":"X"})`. At fixed row and column positions, the first occurrence of each exact value assigns its code throughout that sort. The report also records which columns admit each used value, and the column memberships of every unused exact value. For exact carriers this characterizes renaming in both directions. Matching used codes identifies the corresponding values, and matching unused memberships permits a bijection on the rest. Any such renaming preserves all three records. The nominal view in `reveal_ten_dimensions` accepts the same sorts.

For example, rows `(0,0),(1,1)` and `(0,1),(1,0)` have identical partitions in each column. A common renaming preserves equality within a row, so it cannot take the first table to the second. Independent column renamings can. A declared carrier may also contain a bound at a place no row occupies. The report lists these declarations separately from unresolved occupied cells. An exact table can still have an incompletely specified carrier.

For the reverse lookup in `actor_outward`, an exact output of 3 and another output bounded below by 4 leave exactly one possible source for a permitted 3. At a lower bound of 3 the other row remains possible. Each candidate retains all reasons, source row indices and unresolved row indices. Repeating a source label creates separate rows. The row-by-row `scene_decisions` also retains overlapping exclusions and distinguishes the Boolean value `False` from the number 0.

## 2. Universal Laws (Derived With Reasons)

1. **Active Exclusion Return, Blocker Involution, Dual Wholes & Mutual-Complement Covers:**
   - *Forbidden-rest return:* Given $\mathcal{R} \subseteq A \times R$ with forbidden-rest profile $\mathrm{Forb}(a) = \{r \in R : (a, r) \notin \mathcal{R}\}$, $A(r) = \{a \in A : r \notin \mathrm{Forb}(a)\}$ recovers every fiber identically ($a \sim a' \iff \mathrm{Forb}(a) = \mathrm{Forb}(a')$).
   - *Minimal releases.* For a finite set of constraints $C$, let $\mathcal M$ consist of the inclusion-minimal incompatible subsets. Let $b$ take all inclusion-minimal hitting sets. A removal suffices precisely when it hits every conflict. Moreover $b(b(\mathcal M))=\mathcal M$. A set containing no conflict has a complement hitting every conflict, hence misses a minimal release. A set containing a conflict meets every release.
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
   - Restrict to the common exact domain. Within an $S$-block $B$, the ordered pairs with different target values number $|B|^2-\sum_v|B\cap F_v|^2$. Add over the blocks for $|D(S;g)|$. On a complete table $|N(\Omega)|=\prod_j|I_j|-|A_W|$. A coordinate is necessary for the full tuple when dropping it strictly enlarges the equivalence. If one coordinate determines a second, agreement on the first forces agreement on the second. When several inputs jointly produce a result, this applies to the input tuple.
   - For a rational observable on a finite nonempty common domain give each row positive mass and normalize to a probability. [Conditional expectation](../relations/measure_probability_and_martingales.md) splits the variance,
     $$\mathrm{Var}(X) = \mathrm{Var}\bigl(\mathbb{E}[X \mid S]\bigr) + \mathbb{E}\bigl[\mathrm{Var}(X \mid S)\bigr], \qquad \mathbb{E}\bigl[\mathrm{Var}(X \mid S)\bigr] = 0 \iff D(S; X) = \varnothing.$$
     *(Reason: splitting $X - \bar{X} = (\mathbb{E}[X \mid S] - \bar{X}) + (X - \mathbb{E}[X \mid S])$ makes the inner product vanish on every $E(S)$-block.)*

4. **Factorization, Exclusion-Driven Certainty, Minimal Resolving Sets & Four Regimes:**
   - On the common exact domain $q_B$ factors through $q_A$ exactly when $D(A;B)$ is empty. Define the factor on each attained $q_A$ value by its common $q_B$ value. Uniqueness holds on this image. A finite image on an infinite domain can still require a proof about every member of an infinite fiber. A specific answer requires a nonempty fiber with exactly one possible target. To acquire more evidence, exclude descendants of the target and hit the set of available distinguishing roles for each remaining disagreement. Comparing the two kernel inclusions gives `MUTUAL_EQUIVALENCE`, `STRICT_REFINEMENT`, `STRICT_COARSENING` or `TRANSVERSE_COMPLEMENTARITY`.

5. **Open $m$-Way Interference-Striping Overlay:**
   - Adding another recorded bit on the same complete rows can only split ties. For relative bits $R_{jk}=B_j\oplus B_k$ on a nonempty list, choosing $B_0$ recovers the full signature by $B_k=B_0\oplus R_{0k}$. The two choices give complementary signatures. Thus relative readings determine a target exactly when **both identical and complementary** signatures agree on the target. If $d$ counts ordered disagreements on identical signatures and $p$ counts unordered complementary pairs with different targets, then `relative_defect` is $d+2p$. Try rows with signatures 00 and 11 and a common target, then two rows with signature 00 and different targets. Only the second example fails. Check the status of missing bits before applying this argument.

6. **Dispersed Relative Effect Conservation & Formal Planar-Tree Reversion:**
   - *Read from either end.* Keep the same roles $P$. Put $G(S)=f(S)-f(\varnothing)$ and $L(S)=f(P)-f(P\setminus S)$. Then $L(P)-L(P\setminus S)=G(S)$. The excess over separate effects is $G(P)-\sum_iG(\{i\})=\sum_{|T|\ge2}\mu_G(T)$. It can vanish by cancellation. A term on $U$ contributes to $L(S)$ when $U$ meets $S$. Expanding this condition by inclusion–exclusion gives $\mu_L(T)=(-1)^{|T|+1}\sum_{U\supseteq T}\mu_G(U)$ for nonempty $T$. The equal shares $\phi_i$ average the increments across all role orders. Each member of $U$ is equally often last. Reversing the orders matches increments in the two descriptions, so the shares agree and sum to $G(P)$.
   - *Recover the disagreements.* For each ordered pair of different exact targets, let $W$ be the set of roles that separate the pair by exact values. Selecting $S$ separates it when $W$ meets $S$. Withdrawing $S$ loses it when $\varnothing\ne W\subseteq S$. Thus the withdrawal coefficients recover the multiplicity of each nonempty $W$. Keep the unseparated count too. For the eight binary triples with parity as target, 32 ordered disagreements split equally between three singleton supports and the full triple. One bit separates 16 by itself and costs eight on withdrawal. To determine parity everywhere takes all three. Compare [withdrawal for linear prediction](../shipping_pack/F1_16_LIES.md#what-do-b-and-c-miss-together).
   - Every formal power series $F_{\mathrm{ser}}(x) = x + \sum_{k \ge 2} c_k x^k$ admits exact rational inverse $G_{\mathrm{ser}}(F_{\mathrm{ser}}(x)) = x$ with $[x^n] G_{\mathrm{ser}}(x) = \frac{1}{n}[t^{n-1}](t / F_{\mathrm{ser}}(t))^n$; for $F_{\mathrm{ser}}(x) = x - x^2$, $[x^n]G_{\mathrm{ser}}(x) = \frac{1}{n}\binom{2n-2}{n-1}$ enumerates Axiom I.1's binary planar trees cleanly. *(Reason: Möbius inclusion–exclusion cancels interior subset sums to $\phi_i$, while Lagrange inversion solves $G_{\mathrm{ser}}(x) = x + G_{\mathrm{ser}}(x)^2$.)*

7. **Sectioned Quotient Views, Lift-Shift Cocycle, Four-Face Morphism Split & Transported Incidence:**
   - *Sectioned quotients and lift shifts:* A sectioned short exact view $(q, s, r)$ satisfies $\mathrm{recompose}(\hat{x}, u) = x$ (split-exact strictly when $s$ is a homomorphism) and composes as $(q_2 \circ q_1, s_1 \circ s_2)$. Shifting the section $s \mapsto s + h$ shifts the residual $u$ by $-h(q(x))$ and shifts the additive 2-cocycle $\kappa_s$ by the coboundary $\delta h$, while a transition $T : K \to K'$ incurs exact transport carry $\kappa_T(x) = T S(Ox) - S'(O'Tx) = N' - T N$.
   - For a linear map $D:X\to Y$, quotienting by the kernel gives the coimage, canonically isomorphic to the image via $[x]\mapsto Dx$. The two short exact sequences are $0\to\ker D\to X\to X/\ker D\to0$ and $0\to\mathrm{im}\, D\to Y\to\mathrm{coker}\,D\to0$. For $A:Y\to X$, the defects $AD-I_X$ and $DA-I_Y$ live on different spaces. A general category need not even supply subtraction.
   - *Transported incidence and symmetric relative offsets:* Under native continuation $T_{st} : X_s \to X_t$, incidence pulls back as $E_{s;t,j} = (T_{st} \times T_{st})^{-1}\mathrm{Eq}(q_{t,j}) = \mathrm{Eq}(q_{t,j} \circ T_{st})$. Changing both reading and occurrence obeys the symmetric expansion $A_1 x_1 - A_0 x_0 = A_0 \Delta x + \Delta A\,x_0 + \Delta A\,\Delta x = \bar{A}\Delta x + (\Delta A)\bar{x}$, and reading $A$ determines target $B$ across permitted comparisons $L \subset \mathbb{Z}^{(X)}$ **if and only if** $L \cap \ker A \subseteq \ker B$ ([Universal Transition Connections](../relations/universal_transition_connections_and_relative_offsets.md) §1). *(Reason: pulling back equality along a transition is kernel equality of the composite reading, and linear comparison pushes kernel inclusion through pushforward.)*

8. **Mutual Blocking Conservation, Signed Slice Join & Composed Boundary Birth:**
   - With shared fiber $H_\Omega(x) = [x]_{E(\Omega)}$, span $M = |K \setminus H_\Omega(x)|$, excluded count $E_{\mathrm{ex}}(x; S) = |K \setminus F_S(x)|$, remaining alias count $U(x; S) = |F_S(x) \setminus H_\Omega(x)|$, and contrast $D_{\mathrm{ctr}}(S) = 2|F_S(x)| - |K|$, conservation obeys $U + E_{\mathrm{ex}} = M$ and $(D_{\mathrm{ctr}}(\varnothing) - D_{\mathrm{ctr}}(\Omega)) U = (D_{\mathrm{ctr}}(S) - D_{\mathrm{ctr}}(\Omega)) M$; signed slice indicators join via $\chi_{H_0 \cap H_1} = (\chi_0\chi_1 + \chi_0 + \chi_1 - 1)/2$. Across stages $K \xrightarrow{p} I_1 \xrightarrow{R} I_2$:
     $$B_{R \circ p}(E) = \exists_R\bigl(B_p(E)\bigr) \;\cup\; \Bigl(\exists_R\bigl(\forall_p(E)\bigr) \cap \exists_R\bigl(\forall_p(K \setminus E)\bigr)\Bigr).$$
     *(Reason: $H_\Omega(x) \subseteq F_S(x) \subseteq K$ splits $K \setminus H_\Omega(x)$ disjointly, and $I_2$-fibers straddle $E$ iff they contain mixed or opposite-pure $I_1$-fibers.)*

9. **Involution Parity, Behavioral Equilibrium, Multiplicative Filtration, Spread & Order Regimes:**
   - Each orbit of a finite involution has size one or two. The number of fixed points therefore has the parity of the size of the set. An order reversal of a finite chain has at most one fixed point. An identity map need not. On a finite deterministic system successive observation partitions refine to stable classes under every supplied action. Monomials through degree $k$ measure interaction order relative to the chosen features. Invertible linear changes preserve their span. A spread or a classification as constant, increasing, decreasing, alternating, mixed or unresolved needs the corresponding numerical or order information.

10. **Interval Certificates, Linear Determination Duality, Rational Zero-Sum Saddles & Lattice Kernels:**
    - *Two-bound intervals:* Finite integer intervals $[a_i, b_i] \subset \mathbb{Z}$ intersect iff every pair meets, with joint span $[\max_i a_i, \min_i b_i]$ certified by two indices.
    - Given a **solvable** rational system $Ax=y$, $t^Tx$ is determined exactly when $t^T$ annihilates $\ker A$, equivalently $t^T=\lambda^TA$ for some $\lambda$. Then the answer is $\lambda^Ty$. For an integer problem test feasibility again. For instance $4\sum y_i=5$ has rational but no integral solutions. Prime valuations turn monomial equations on positive rationals with integer exponents into integer systems. See [Logic & Games](../relations/logic_categories_games_and_optimization.md) for the two inequalities certifying a rational saddle.

11. **Complementary Widths, Divisor-Poset Inversion, Top-Prime Peeling & Sharp $t$-Blind Integer Trades:**
    - For $b>m\ge1$ use all $0\le x<m$ and $1\le k\le b-m$. The digits $\lfloor bx/m\rfloor$ and $\lfloor(bk-1)/(b-m)\rfloor$ partition $0,\ldots,b-1$. Below an integer $0\le j\le b$ the first list contributes $\lceil mj/b\rceil$ entries. The second contributes $\lfloor(b-m)j/b\rfloor$ since $bk\le(b-m)j$. Together they give $j$ entries at every cut, hence one copy of each digit. Reversing the second list gives $b-1-\lfloor bk/(b-m)\rfloor$ for $0\le k<b-m$. The step $\lfloor v/m\rfloor-\lfloor(v-1)/m\rfloor$ detects $m\mid v$, giving the divisor test for primality at $2\le m<v$. See the [divisor inverse and recovery of a prime set](../relations/grammar_scripts_and_operator_dissolution.md#floor-inverse).
    - A nonzero integer table with all $t$-coordinate marginals zero has total absolute mass at least $2^{t+1}$ for $0\le t<k$ on a finite product of $k$ alphabets. At $t=0$ it needs both signs. Otherwise choose a coordinate varying on its support. Each nonzero slice has all $(t-1)$-marginals zero and there are at least two such slices. Alternating signs on a binary $(t+1)$-subcube attain the bound wherever that subcube exists. A [binary linear shear](../relations/universal_transition_connections_and_relative_offsets.md) can make parity visible in a single coordinate when those changes are allowed.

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
   - Test zero exclusions, full Cartesian support, uniform positive aliasing, mixed fibers and a surviving joint ambiguity separately. They can coexist. For example, repeat the only tuple twice. The support fills the product of its attained columns and both occurrences still occupy one joint fiber. Reverse lookup requires a unique possible source at the requested value.

---

## 4. Ten Coupled Dimensions, Movable Human Questions & Canonical Witnesses

The ten names below describe views of a Whole $W=(K,\Omega)$. Questions of agent, content, epoch, position, derivation, mechanism, selection, orientation, exterior exclusion and interior ambiguity can enter any view. What do the actual views let us recover?

### Which label comes back?

Write one output in each cell of a four-by-four table. Each of the labels 0, 1, 2, 3 occurs once in each row and column. Keep the labels as strings so the program has no numerical order to use. The [default ten reports](../pure_relations/kernel.py) agree at **every** anchor for addition modulo four and bitwise XOR. Every pair of columns of the resulting sixteen records (left, right, output) also gives every possible pair once.

Keep the output at $(a,j)$ and switch the left label to $b$. Which right label $k$ gives that output at $(b,k)$? Write $k=p_{ab}(j)$. For addition $k=j+a-b$ modulo four. For XOR $k=j\oplus a\oplus b$. Take $0\to1$ and start the next trial at row 0 with the right label just returned. Addition gives $0,3,2,1,0$. XOR gives $0,1,0$. Each trial keeps its own output.

**The existing columns suffice.** In `object_free_core()` take the block of `role_partitions["out"]` containing $(a,j)$ and find its unique cell in row $b$. The same distinction is accessible in `reveal_ten_dimensions`. With `role_sorts=None` the nominal report omits joint incidence. Supply a sort for every role, even three separate sorts, and the encoded rows distinguish the two tables. Allowing different names for the same output across trials would destroy this comparison.

**What survives losing the names?** Reversing a row change inverts its permutation. Renaming the right labels conjugates it. Across the six unordered pairs of rows, addition gives four cycles of length four and four of length two. XOR gives twelve of length two. The difference survives arbitrary independent renaming in the three roles.

For the change $0\to1$ both operations alternate between the classes $\{0,2\}$ and $\{1,3\}$. When the first class returns, addition swaps its members and XOR fixes them. In general, a permutation preserving the ties of a finite reading induces a permutation of its classes. If a class first returns after $m$ steps, the return acts inside it. A member on a cycle of length $d$ under *that action* first returns after $md$ steps. Every return must close the class cycle first. Of all nonconstant, noninjective partitions only the displayed one respects every row change for addition. For XOR all three partitions into pairs do. Indeed the classes of a translation-invariant partition are cosets of the subgroup containing zero.

Put weights $+1,-1$ on 0 and 2. Every class total stays zero. After two steps the weight at 0 is $-1$ for addition and $+1$ for XOR. Moving the weights and then testing for label 0 gives the same result as testing for its preimage on the original weights. In characteristic two the sign disappears while the permutation remains. Over the rationals, functions constant on each class are precisely those pairing to zero with every assignment of zero class totals. Differences of unit masses within a class force constancy and span those assignments. Conversely the class indicators test the totals.

### Can the direction of a question save a visit?

Assume the table is hidden. One visit asks for $p_{ab}(j)$ at a specified $j$ and distinct rows $a,b$. Recover all these maps with as few visits as possible. They fix the table up to renaming the outputs. Name the outputs in row 0 by their column labels. Then the output at $(a,j)$ is $p_{a0}(j)$, with $p_{00}$ the identity. No such visit recovers the original output names.

**Three fixed visits suffice, but only in a particular arrangement.** Read around any directed triangle of rows, starting each question at the **same** column. Carrying an answer into the next visit instead would go around the triangle at constant output and always return to the start.

Here is the finite proof, reproduced in [P9](../verification/probes.py). Fix row 0 as above. Extend a partial table by each permutation avoiding the entries already in its columns. This gives 24 tables, hence 576 with names restored. The six tables with only two-cycles have identical cycle lengths, as do the other eighteen when the row pairs are unlabeled. Compare the actual destinations.

* Each question gives at most three answers since the destination cannot equal the starting column. Even two adaptive questions leave a tie.
* Of the $12\cdot4$ possible questions choose any three without repetition. For each triple, evaluate its three destinations on the 24 tables. Exactly 32 triples give 24 different answers. They are exactly the four choices of omitted row, two orientations and four common starts of a directed triangle.
* Require changes to go from lower to higher row. Then no directed triangle is available. Four fixed visits suffice, for example $p_{01}(0),p_{02}(1),p_{02}(2),p_{12}(0)$. With feedback three suffice again. Ask for $x=p_{01}(0)$ and $y=p_{12}(0)$. If equal, ask for $p_{02}(0)$. Otherwise ask for $p_{02}$ at the only column outside $\{0,x,y\}$. These triples also distinguish all 24 tables.

The restriction on direction is an extra condition of the experiment. Rearranging the printed rows does not supply it.

### What do the ten views examine?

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

1. **Determine exact dependency.** Ask which rows could be compared before interpreting a zero defect. For $(x,t)=(0,1),(0,\mathrm{VOID})$ there is no exact disagreement and the second target is still unknown. On the exact domain, find minimal sets hitting the actual disagreements. Keep any comparison lost by a new restriction visible.
2. **Audit Phantom Combinations & Coarse Reversal (`Input`: joint table $K$, marginals $I_j$, groupings $Z_1, Z_2$):** Check $|N(\Omega)| = \prod |I_j| - |q_\Omega(K)|$ before joining marginals; whenever $(Z_1, Z_2)$ falls under `TRANSVERSE_COMPLEMENTARITY`, report global $K$-share beside subgroup majorities.
3. **Reconstruct Roles & Minimal Constraint Releases From Exclusions (`Input`: $\mathcal{R} \subseteq A \times R$ or constraints $C$):** Read $A(r) = \{a : r \notin \mathrm{Forb}(a)\}$ directly; compute blockers $b(\mathcal{M})$ on minimal conflict subsets $\mathcal{M}$ for minimal constraint releases.
4. **Verify Operation Compression (`Input`: raw operation $\star$, compression map $q$):** Test delayed-observation congruence; if violated, evaluate planar expression trees before applying $q$ and retain $R_q(T)$.
5. **Certify Interval/Linear Determination & Peel Prime Sets:** Emit $(\arg\max a_i, \arg\min b_i)$ for integer intervals; emit $\lambda^T A = t^T$ (with integral congruence check) or $w \in \ker A, t^T w \neq 0$ for linear maps; peel $p_{\max} = \max\mathrm{prime}(N)$ iteratively on $M_{\mathrm{rec}}(S)$.
6. **Decompose Fiber Variance & Certify Rational Saddles:** Split $\mathrm{Var}(X) = \mathrm{Var}(\mathbb{E}[X \mid S]) + \mathbb{E}[\mathrm{Var}(X \mid S)]$; verify $\max_i (A q_{\mathrm{col}}^*)_i = v^* = \min_j (p_{\mathrm{row}}^{*T} A)_j$ over $\mathbb{Q}$.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V0, V1)` — 4 Triangles, 8 Links)

No face stands alone: the space between Face I and each neighboring face is where raw equivalence partitions acquire algebraic, geometric, or closure structure — and where dropping the transition law produces systematic error:

- **[Face II](discrete_incidence.md).** For a linear check $H$ on $\mathbb F_q^n$, each attained fiber is a coset of $\ker H$. The nonzero syndromes are outside the zero fiber. They are not absent from the image of a surjective check. For a perfect single-error-correcting code of redundancy $r$, counting disjoint radius-one balls gives $q^r=1+(q-1)n$. See [the 28 failures of bitwise intersection](../shipping_pack/F1_16_LIES.md).
- **$\to$ Continuous Geometry & Cascades ([Face III](partial_offset_continuum.md)):** Specializing $K = \mathbb{Z}$ or $\mathbb{Q}^n$ with shifted thresholds $\Phi_m(u)(h)$ and finite increments shows what happens when discrete fibers enter moving coordinates: omitted variables do not disappear, but resurface as curvature $K[v, v]$, moving-frame weight drift $\sum \dot{w}_i(x_i - b)$, and retarded Schur memory kernels.
- **$\to$ Residual Closure & Obstructions ([Face IV](residual_closure.md)):** Pairing sectioned short exact views and downstream blindness ($\mathrm{Eq}(q) \subseteq \mathrm{Eq}(f \circ q)$) with partial inverse defects $E_j = I - L Q_j$ turns failed checks into the exact coordinates of sequential closure $I - L Q^{[k]} = E_k \cdots E_1$, separating repairable coboundaries from displaceable $H^2$ classes and incompatible negative inertia.
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V0, V1)` of $K_6$, Face I closes four opposite triangles (paired with `NominalAppositionAndResidualWordEngine`), each naming the bridge across its seam:
  - **`V2` triangle:** [Face II](discrete_incidence.md) `(V0, V2)` $\leftrightarrow$ [Face V](source_substantiation.md) `(V1, V2)` — source-emitted binary addressing and self-returning decks prevent label drift from masquerading as structural identity;
  - **`V3` triangle:** [Face III](partial_offset_continuum.md) `(V0, V3)` $\leftrightarrow$ [Face VI](sectioned_quotient_folds.md) `(V1, V3)` — quotient–section–carry triples `(value, winding, carry)` keep discrete divisions invertible across continuum increments;
  - **`V4` triangle:** [Face IV](residual_closure.md) `(V0, V4)` $\leftrightarrow$ [Face VIII](paired_evidence_and_exclusion.md) `(V1, V4)` — separating support from refutation and `VOID` from `0` stops exclusion pressure from collapsing into scalar negation;
  - **`V5` triangle:** [Face XI](refinement_holonomy_and_torsion.md) `(V0, V5)` $\leftrightarrow$ [Face XII](cohomology_and_fiber_separation.md) `(V1, V5)` — integral torsion and $H^2$ extension classes measure exactly what survives when local views refuse to lift globally.
