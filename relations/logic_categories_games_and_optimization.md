# Propositional Resolution, Typed $\lambda$-Confluence, Categories, Games & KKT Duality

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Relational Whole`](../axioms/relational_whole.md) · [`Source Substantiation`](../axioms/source_substantiation.md) · [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) · [`Information & Causation`](../axioms/information_and_causal_intervention.md) · [`Typed Categories & Functoriality`](../axioms/typed_categories_and_functoriality.md) · Terminology: [Sections, Pullbacks & Strategy Equilibria](../terminology/GLOSSARY.md) (`TR20`, `TR30`, `TR39`, `TR145`) · Companion Engine: `LogicCategoryAndMechanismEngine` (`--audit-logic-and-mechanisms`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Logic, type systems, finite categories, strategic games, and convex optimization share one common hazard: treating syntactic expressiveness or pure-strategy payoffs as complete without checking closure, typing, or dual constraints. This compendium unifies constructive unsatisfiability proofs, typed normalization vs. untyped non-termination, categorical/automata/group-completion obstructions, exact rational minimax/Nash/VCG/KKT certificates, and Arrow's exhaustive impossibility check over finite carriers.

## 1. Propositional Resolution, Typed $\lambda$-Confluence & Minimal Right-Congruence Automata

**Generating Core Faces**: [`Information & Causation`](../axioms/information_and_causal_intervention.md) (`Face XIV`), [`Typed Categories & Functoriality`](../axioms/typed_categories_and_functoriality.md) (`Face XV`), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).

1. **Ground Propositional Resolution:** Given a finite conjunctive-normal-form clause set $\mathcal{C}$, resolving complementary literals $(A \vee p)$ and $(B \vee \neg p)$ yields resolvent $(A \vee B)$. A clause set is unsatisfiable **if and only if** repeated resolution derives the empty clause $\square$ finitely (for example, resolving $(p \vee q) \wedge (\neg p \vee q) \wedge (p \vee \neg q) \wedge (\neg p \vee \neg q)$ produces $q$ and $\neg q$, then $\square$), whereas satisfiable sets halt saturated without producing $\square$.
2. **Simply-Typed $\lambda^\to$ Confluence & Strong Normalization:** When every variable and abstraction carries a finite simple type $\tau_1 \to \tau_2$, $\beta$-reduction $(\lambda x : A.\, M)\,N \to M[x := N]$ obeys both Church–Rosser confluence (all full $\beta$-normal forms agree up to bound-variable renaming) and strong normalization (every reduction path terminates). Removing types admits self-application $\Omega = (\lambda x.\, x x)(\lambda x.\, x x)$, which reduces to itself forever with zero normal form.
3. **Minimal Right-Congruence Automaton Quotient vs. Non-Regular Languages:** Partition-refinement on deterministic transition signatures $\bigl(s \in F,\; [\delta(s, a)]_{a \in \Sigma}\bigr)$ collapses redundant finite acceptors onto their unique minimal right-congruence quotient (collapsing a 5-state even-parity automaton to `2` Myhill–Nerode classes), whereas non-regular languages such as $\{0^n 1^n : n \ge 0\}$ separate every pair of distinct prefixes $(0^i, 0^j)$ ($i \neq j$) via suffix $1^i$ and never close into finitely many equivalence classes ([`Face XII`](../axioms/cohomology_and_fiber_separation.md)).

- **Reason:** Strong normalization of simply typed terms uses reducibility by type and its substitution lemma. Type height alone need not decrease at each reduction, and substitution can duplicate a reducible argument. Confluence of full $\beta$-reduction follows by parallel reduction and holds even in the untyped calculus. Together these facts give a unique normal form for a well-typed term. A weak call-by-value evaluator can stop at an abstraction with unreduced body. The [five-state rewriting counterexample](../axioms/residual_closure.md#when-the-conditions-participate-in-the-return) shows why local joinability alone cannot replace these arguments; Myhill–Nerode equivalence equates states iff identical suffix languages accept from both.
- The normalization argument is developed in [Cornell CS 6110, Strong Normalization](https://www.cs.cornell.edu/courses/cs6110/2022sp/lectures/lec24.pdf). For the terminating local-to-global argument see [Saarland semantics notes, Newman’s lemma](https://www.ps.uni-saarland.de/courses/sem-ws11/script/0.pdf).
- **Space Bridged:** Bridges syntactic reduction and semantic closure across ground resolution, simply-typed $\lambda^\to$ termination vs. untyped $\Omega$ divergence, and finite Myhill–Nerode quotients vs. non-regular separation.
- **Failing Twin:** Admitting self-application $\Omega$ into $\lambda^\to$ breaks strong normalization immediately (non-terminating self-loop), and halting resolution on a satisfiable formula without deriving $\square$ cannot claim unsatisfiability.

---

## 2. Finite Categorical Pullbacks, Yoneda Bijections, Kleisli Monads & $K_0$ Collapse

**Generating Core Faces**: [`Typed Categories & Functoriality`](../axioms/typed_categories_and_functoriality.md) (`Face XV`, Axioms XV.1–XV.2), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).

1. **Finite Pullbacks & Universal Mediation:** Modeling a small category $\mathcal{C}$ by explicit composition tables over finite object/morphism tuples (`FiniteCategory`), the pullback of cospan $A \xrightarrow{f} C \xleftarrow{g} B$ is the fiber product $A \times_C B = \{(a, b) : f(a) = g(b)\}$ equipped with projections preserving unique mediating arrows from every competing cone over $A \to C \leftarrow B$.
2. **Yoneda Bijection & Kleisli Monad Coherence:** For any object $A \in \mathrm{Ob}(\mathcal{C})$ and set-valued functor $F : \mathcal{C} \to \mathbf{Set}$, evaluating natural transformations at $\mathrm{id}_A$ builds an exact bijection $\mathrm{Nat}(\mathrm{Hom}_{\mathcal{C}}(A, -), F) \cong F(A)$ verifiable entry-by-entry across finite morphism tables. Similarly, Kleisli composition $f \mathbin{>=>} g := \mu \circ T(g) \circ f$ for a finite monad $(T, \eta, \mu)$ verifies left/right unit laws ($\eta \mathbin{>=>} f = f = f \mathbin{>=>} \eta$) and exact associativity $(f \mathbin{>=>} g) \mathbin{>=>} h = f \mathbin{>=>} (g \mathbin{>=>} h)$ exhaustively.
3. **Grothendieck Group Completion $K_0(M)$ vs. Absorbing-Element Collapse:** On any commutative monoid $(M, +, 0)$, forming formal difference classes $(a, b) \sim (a', b') \iff \exists c \in M : a + b' + c = a' + b + c$ embeds every cancellative monoid injectively into the abelian group $K_0(M)$. Conversely, the presence of a single absorbing element $z \in M$ ($z + x = z$ for all $x$) forces $a + b' + z = z = a' + b + z$ for every pair, collapsing $K_0(M)$ to the zero group `{0}` ([`Face XII`](../axioms/cohomology_and_fiber_separation.md)).

- **Reason:** Universal properties over finite categories reduce existence and uniqueness to exhaustive finite-table checks without heuristic axiom assumptions; monoid cancellation removes the existential witness $c$ whereas absorption forces $c = z$ to merge all pairs.
- **Space Bridged:** Bridges finite categorical pullbacks, Yoneda representability, and Kleisli monad laws with Grothendieck $K_0$ group completion, separating cancellative embeddings from absorbing-element collapse onto `{0}`.
- **Failing Twin:** Applying Grothendieck $K_0$ to a bounded max-absorbing or zero-absorbing monoid (`(Z_{>=0}, max)` or Boolean OR `{0, 1}`) and assuming $M \hookrightarrow K_0(M)$ is injective collapses onto `{0}` identically because `0 + 1 + 1 = 1 = 1 + 0 + 1`.

---

## 3. Rational Minimax Saddles, Mixed Nash Equilibria & Impartial Multi-Heap Games

**Generating Core Faces**: [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Source Substantiation`](../axioms/source_substantiation.md) (`Face V`).

1. **Exact Rational Zero-Sum Minimax Saddle Certificate:** For any finite rational two-player payoff matrix $A \in \mathbb{Q}^{m \times n}$, a mixed strategy pair $(p_{\mathrm{row}}^*, q_{\mathrm{col}}^*)$ ($p_{\mathrm{row}}^* \ge 0, q_{\mathrm{col}}^* \ge 0$, $\sum p_i^* = \sum q_j^* = 1$) certifies the exact equilibrium value $v^* \in \mathbb{Q}$ **if and only if**
   $$\max_i (A q_{\mathrm{col}}^*)_i = v^* = \min_j (p_{\mathrm{row}}^{*T} A)_j,$$
   closing every strict pure-strategy minimax gap $\max_i \min_j A_{ij} < \min_j \max_i A_{ij}$ identically over $\mathbb{Q}$ with zero floating-point solver tolerances.
2. **Exact Rational Mixed Nash Equilibria (Battle of the Sexes):** On non-zero-sum two-player coordination payoffs $(3, 2)$ and $(2, 3)$ on diagonal choices and $(0, 0)$ off-diagonal, rational indifference across player best-response equations isolates three exact equilibria: two pure coordination points plus the unique interior mixed Nash equilibrium
   $$(p^*, q^*) = \bigl((3/5,\; 2/5),\; (2/5,\; 3/5)\bigr),$$
   yielding exact equal expected rational payoff `6/5` to both players.
3. **Impartial Multi-Heap Bitwise XOR Equilibrium & Zero-Float Golden Partition:** On any finite impartial multi-heap removal game allowing unrestricted heap size reductions, recursively computed minimum-excluded values reduce identically to coordinatewise bitwise XOR:
   $$\mathrm{mex}(h_1, \dots, h_k) = h_1 \oplus \dots \oplus h_k \qquad (\text{second player wins iff } h_1 \oplus \dots \oplus h_k = 0).$$
   Alongside two-heap invariant Wythoff games, the exact integer Beatty sequences $a_n = \bigl\lfloor (n + \lfloor\sqrt{5 n^2}\rfloor)/2 \bigr\rfloor$ and $b_n = a_n + n$ ($n \ge 1$) partition $\mathbb{Z}_{>0}$ disjointly with zero floating-point arithmetic (`sqrt(5 n^2)` evaluated strictly by integer floor).

- **Reason:** Any pure strategy satisfies $p^T A q_{\mathrm{col}}^* \le v^* \le p_{\mathrm{row}}^{*T} A q$, proving saddle optimality algebraically; XOR self-cancellation restores paired symmetric counter-moves across disjoint impartial heaps; irrational $\varphi^{-1} + \varphi^{-2} = 1$ prevents integer intersections between $a_n = \lfloor n \varphi \rfloor$ and $b_n = \lfloor n \varphi^2 \rfloor$.
- **Space Bridged:** Bridges pure-strategy payoff gaps and exact rational mixed saddle/Nash equilibria alongside impartial XOR heap games and zero-float integer Beatty partitions.
- **Failing Twin:** Selecting an off-equilibrium probability pair `((1/2, 1/2), (1/2, 1/2))` in Battle of the Sexes gives expected payoff `5/4`, leaving a profitable strict unilateral deviation to `3/2 > 5/4`; evaluating impartial bitwise XOR when move sets carry restricted bounded step sizes breaks Sprague–Grundy invariance immediately.

---

## 4. Arrow's `2/64` Dictatorship Exhaustion, VCG Truthfulness & Quadratic KKT Duality

**Generating Core Faces**: [`Information & Causation`](../axioms/information_and_causal_intervention.md) (`Face XIV`), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`, Law 3).

1. **Constructive Finite Exhaustion of Arrow's Impossibility Theorem (`2 / 64`):** Over two voters and three alternatives $\{A, B, C\}$, imposing unanimity and Independence of Irrelevant Alternatives (IIA) encodes every admissible pairwise aggregator across the three unordered pairs as a `6`-bit Boolean lookup (`2^6 = 64` possible rules). Exhausting all `64` rules against transitivity of the induced social preference (excluding Condorcet cycles) leaves **exactly `2 / 64`** surviving social welfare functions: the two dictatorships `[(0, 0, 0), (1, 1, 1)]`.
2. **VCG Clarke-Pivot Dominant-Strategy Truthfulness:** Under Vickrey–Clarke–Groves allocation $x^*(\hat{v}) \in \arg\max_x \sum_i \hat{v}_i(x)$ with Clarke-pivot payments $p_i(\hat{v}) = \max_x \sum_{j \neq i} \hat{v}_j(x) - \sum_{j \neq i} \hat{v}_j(x^*(\hat{v}))$, every agent's net utility $\text{utility}_i(b_i = v_i) \ge \text{utility}_i(b_i \neq v_i)$ holds uniformly over $\mathbb{Q}$ for all rival bids $\hat{v}_{-i}$.
3. **Exact Rational Schur / KKT Quadratic Optimization:** Minimizing strictly convex quadratic energy $\frac{1}{2} x^T Q x + c^T x$ ($Q \succ 0$ over $\mathbb{Q}$) subject to full-row-rank linear equality constraints $A x = b$ solves the coupled Karush–Kuhn–Tucker block linear system
   $$\begin{pmatrix} Q & A^T \\ A & 0 \end{pmatrix} \begin{pmatrix} x^* \\ \lambda^* \end{pmatrix} = \begin{pmatrix} -c \\ b \end{pmatrix}$$
   by exact rational Schur elimination $(A Q^{-1} A^T)\lambda^* = -(b + A Q^{-1} c)$, certifying zero primal-dual duality gap without iterative tolerance errors.

- **Reason:** Unanimity plus IIA leaves only binary pair-votes between voters `0` and `1`; forcing transitivity across `(0,1), (1,0), ...` on three alternatives creates Condorcet cycles on all `62` non-dictatorial preference aggregators; positive definiteness $Q \succ 0$ and full row rank of $A$ guarantee invertibility of the Schur matrix $A Q^{-1} A^T \succ 0$.
- **Space Bridged:** Bridges finite social-choice exhaustion (`2 / 64` dictatorships), dominant-strategy VCG mechanism payments, and exact rational KKT Schur-complement optimization with zero duality gap.
- **Failing Twin:** Applying first-price auction payments in place of Clarke-pivot VCG payments violates truthful dominant strategy whenever shading a winning bid strictly raises net buyer utility, while dropping strict convexity ($Q$ indefinite) can invert KKT stationarity into a saddle point or unbounded minimum.

