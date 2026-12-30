# Propositional Resolution, Typed $\lambda$-Confluence, Categories, Games & KKT Duality

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Relational Whole`](../axioms/relational_whole.md) · [`Source Substantiation`](../axioms/source_substantiation.md) · [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) · [`Information & Causation`](../axioms/information_and_causal_intervention.md) · [`Typed Categories & Functoriality`](../axioms/typed_categories_and_functoriality.md) · Terminology: [Sections, Pullbacks & Strategy Equilibria](../terminology/GLOSSARY.md) (`TR20`, `TR30`, `TR39`, `TR145`) · Companion Engine: `LogicCategoryAndMechanismEngine` (`--audit-logic-and-mechanisms`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

When do two ways of evaluating an expression give the same result? Confluence compares the results still reachable from the two branches. Termination asks whether a branch can run forever. Try a self-application first, then a finite state diagram in which every immediate fork joins.

## 1. Propositional Resolution, Typed $\lambda$-Confluence & Minimal Right-Congruence Automata

**Generating Core Faces**: [`Information & Causation`](../axioms/information_and_causal_intervention.md) (`Face XIV`), [`Typed Categories & Functoriality`](../axioms/typed_categories_and_functoriality.md) (`Face XV`), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).

1. **Ground resolution.** From $A\vee p$ and $B\vee\neg p$ infer $A\vee B$. With all four choices of signs in $p\vee q$, resolve on $p$ to get $q$ and $\neg q$, then the empty clause. For a finite propositional clause set, resolving until no new clause appears terminates because there are only finitely many clauses as literal sets. The empty clause appears precisely for unsatisfiable input. Indeed eliminate a variable by retaining all its resolvents and all clauses omitting it. A satisfying assignment of the rest extends: requirements for opposite values of that variable would falsify their resolvent.
2. **Simply typed terms.** With types built from base types and arrows, every sequence of full $\beta$-reductions from a typable term terminates. Confluence means that any two descendants have a common descendant. It gives uniqueness of normal forms up to renaming bound variables. In the untyped calculus, $\Omega=(\lambda x.\,xx)(\lambda x.\,xx)$ reduces to itself. It has no normal form, although untyped $\beta$-reduction is confluent.
3. **Right congruence.** On the reachable states of a finite deterministic automaton, refine by the signatures $(s\in F,([\delta(s,a)])_{a\in\Sigma})$ until stable. States in one class agree on acceptance for every suffix by induction on length. Each split has a distinguishing suffix by the reverse argument. The five-state parity example reduces to two classes. For $\{0^n1^n:n\ge0\}$, the suffix $1^i$ instead distinguishes any prefix $0^i$ from $0^j$ with $j\ne i$. See [Face XII](../axioms/cohomology_and_fiber_separation.md).

- **Reason:** [Reducibility by type](https://www.cs.cornell.edu/courses/cs6110/2022sp/lectures/lec24.pdf) and its substitution argument give strong normalization. Substitution can copy a reducible argument without lowering its type. Parallel reduction gives confluence of full $\beta$-reduction. A weak call-by-value evaluator can stop at an abstraction with unreduced body. For general rewriting, [Newman’s lemma](https://homepage.divms.uiowa.edu/~tinelli/classes/295/Spring05/notes/rewriting1.pdf#page=10) uses termination to infer confluence from local joins. [Five states](../axioms/residual_closure.md#when-the-conditions-participate-in-the-return) show why dropping that hypothesis can fail.
- **Space Bridged:** Bridges syntactic reduction and semantic closure across ground resolution, simply-typed $\lambda^\to$ termination vs. untyped $\Omega$ divergence, and finite Myhill–Nerode quotients vs. non-regular separation.
- **Failing Twin:** Admitting self-application $\Omega$ into $\lambda^\to$ breaks strong normalization immediately (non-terminating self-loop), and halting resolution on a satisfiable formula without deriving $\square$ cannot claim unsatisfiability.

---

## 2. Finite Categorical Pullbacks, Yoneda Bijections, Kleisli Monads & $K_0$ Collapse

**Generating Core Faces**: [`Typed Categories & Functoriality`](../axioms/typed_categories_and_functoriality.md) (`Face XV`, Axioms XV.1–XV.2), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`).

1. **Pullbacks.** In finite sets the pullback of $A\xrightarrow f C\xleftarrow g B$ consists of $(a,b)$ with $f(a)=g(b)$. Every cone sends a point to exactly one such pair by its two maps. In a finite category given by composition tables, look for an object with commuting projections and exactly one mediating arrow for every cone. Such an object need not exist.
2. **Yoneda and Kleisli composition.** For a set-valued functor $F$, evaluation at $\mathrm{id}_A$ takes a natural transformation from $\mathrm{Hom}(A,-)$ to an element $x$ of $F(A)$. Its inverse sends each $f:A\to B$ to $F(f)(x)$. Naturality forces exactly this assignment. A finite morphism table alone puts no bound on $|F(A)|$. For a monad $(T,\eta,\mu)$, arrows $f:A\to TB$ and $g:B\to TC$ compose as $\mu_C\circ T(g)\circ f$. The monad laws give associativity and units $\eta$. A finite table of all such arrows allows direct checks.
3. **Grothendieck Group Completion $K_0(M)$ vs. Absorbing-Element Collapse:** On any commutative monoid $(M, +, 0)$, forming formal difference classes $(a, b) \sim (a', b') \iff \exists c \in M : a + b' + c = a' + b + c$ embeds every cancellative monoid injectively into the abelian group $K_0(M)$. Conversely, the presence of a single absorbing element $z \in M$ ($z + x = z$ for all $x$) forces $a + b' + z = z = a' + b + z$ for every pair, collapsing $K_0(M)$ to the zero group `{0}` ([`Face XII`](../axioms/cohomology_and_fiber_separation.md)).

- **Reason:** Universal properties over finite categories reduce existence and uniqueness to exhaustive finite-table checks without heuristic axiom assumptions; monoid cancellation removes the existential witness $c$ whereas absorption forces $c = z$ to merge all pairs.
- **Space Bridged:** Bridges finite categorical pullbacks, Yoneda representability, and Kleisli monad laws with Grothendieck $K_0$ group completion, separating cancellative embeddings from absorbing-element collapse onto `{0}`.
- **Failing Twin:** Consider nonnegative integers under maximum. There is no largest element, yet $a+a=a$ forces every image in a group to be zero by cancellation. In Boolean OR the element 1 is also absorbing. The two examples separate collapse from the existence of one universal absorber. For a categorical failure take a poset with incomparable $a,b$ below $c$ and no common lower bound. The cospan into $c$ has no pullback.

---

## 3. Rational Minimax Saddles, Mixed Nash Equilibria & Impartial Multi-Heap Games

**Generating Core Faces**: [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Source Substantiation`](../axioms/source_substantiation.md) (`Face V`).

1. **Exact Rational Zero-Sum Minimax Saddle Certificate:** For any finite rational two-player payoff matrix $A \in \mathbb{Q}^{m \times n}$, a mixed strategy pair $(p_{\mathrm{row}}^*, q_{\mathrm{col}}^*)$ ($p_{\mathrm{row}}^* \ge 0, q_{\mathrm{col}}^* \ge 0$, $\sum p_i^* = \sum q_j^* = 1$) certifies the exact equilibrium value $v^* \in \mathbb{Q}$ **if and only if**
   $$\max_i (A q_{\mathrm{col}}^*)_i = v^* = \min_j (p_{\mathrm{row}}^{*T} A)_j,$$
   closing every strict pure-strategy minimax gap $\max_i \min_j A_{ij} < \min_j \max_i A_{ij}$ identically over $\mathbb{Q}$ with zero floating-point solver tolerances.
2. **Exact Rational Mixed Nash Equilibria (Battle of the Sexes):** On non-zero-sum two-player coordination payoffs $(3, 2)$ and $(2, 3)$ on diagonal choices and $(0, 0)$ off-diagonal, rational indifference across player best-response equations isolates three exact equilibria: two pure coordination points plus the unique interior mixed Nash equilibrium
   $$(p^*, q^*) = \bigl((3/5,\; 2/5),\; (2/5,\; 3/5)\bigr),$$
   yielding exact equal expected rational payoff `6/5` to both players.
3. **Normal-play Nim.** One move reduces one heap by a positive amount. The player with no move loses. Taking the least excluded value among the options gives the Grundy number
   $$g(h_1,\dots,h_k)=h_1\oplus\dots\oplus h_k\qquad(\text{second player wins exactly when }g=0).$$
   Alongside two-heap invariant Wythoff games, the exact integer Beatty sequences $a_n = \bigl\lfloor (n + \lfloor\sqrt{5 n^2}\rfloor)/2 \bigr\rfloor$ and $b_n = a_n + n$ ($n \ge 1$) partition $\mathbb{Z}_{>0}$ disjointly with zero floating-point arithmetic (`sqrt(5 n^2)` evaluated strictly by integer floor).

- **Reason:** The largest row payoff against $q$ and smallest column payoff against $p$ bound the expected payoff from either side. Equality certifies the saddle. In Nim every move changes the XOR $s$. To reach $t<s$ choose a heap with the highest differing bit set and XOR that heap with $s\oplus t$. Its size decreases. Thus every smaller value occurs. For Wythoff’s sequences the two counts up to $m$ are $\lfloor(m+1)/\varphi\rfloor$ and $\lfloor(m+1)/\varphi^2\rfloor$. They sum to $m$ by irrationality and $1/\varphi+1/\varphi^2=1$. Exactly one new term appears at each positive integer.
- **Space Bridged:** The same payoff can require mixing in a zero-sum game and coexist with higher-payoff pure coordination in a different game. The heap calculation uses its own permitted moves.
- **Failing Twin:** Equal mixing in the coordination game gives $5/4$ but switching unilaterally can give $3/2$. In a single heap of size two, restricting moves to removing one gives Grundy value zero. The unrestricted XOR formula fails. The least-excluded-value rule still works.

---

## 4. Arrow's `2/64` Dictatorship Exhaustion, VCG Truthfulness & Quadratic KKT Duality

**Generating Core Faces**: [`Information & Causation`](../axioms/information_and_causal_intervention.md) (`Face XIV`), [`Cohomology & Discovery`](../axioms/cohomology_and_fiber_separation.md) (`Face XII`, Law 3).

1. **Arrow’s finite comparison.** Take two voters and three alternatives. Require strict total orders as inputs and output, with every input profile allowed. For each of the three unordered pairs, unanimity fixes both agreements. Independence of irrelevant alternatives leaves a binary answer for each of the two disagreements. Of $2^6$ possible tables just two are transitive on every profile, one following each voter. [Check the two orders for each disagreement](../pure_relations/completion_info_and_logic.py).
2. **Clarke pivot.** For a finite choice set and quasilinear utility, choose an outcome maximizing the sum of reported valuations. Charge agent $i$ the best total attainable by the others without $i$ minus their reported total at the chosen outcome. For fixed rival reports the first quantity is constant. The agent’s utility therefore equals its true value plus the other reports at the chosen outcome less that constant. Truthful reporting maximizes this expression, even in a tie.
3. **Exact Rational Schur / KKT Quadratic Optimization:** Minimizing strictly convex quadratic energy $\frac{1}{2} x^T Q x + c^T x$ ($Q \succ 0$ over $\mathbb{Q}$) subject to full-row-rank linear equality constraints $A x = b$ solves the coupled Karush–Kuhn–Tucker block linear system
   $$\begin{pmatrix} Q & A^T \\ A & 0 \end{pmatrix} \begin{pmatrix} x^* \\ \lambda^* \end{pmatrix} = \begin{pmatrix} -c \\ b \end{pmatrix}$$
   by exact rational Schur elimination $(A Q^{-1} A^T)\lambda^* = -(b + A Q^{-1} c)$, certifying zero primal-dual duality gap without iterative tolerance errors.

- **Reason:** Unanimity plus IIA leaves only binary pair-votes between voters `0` and `1`; forcing transitivity across `(0,1), (1,0), ...` on three alternatives creates Condorcet cycles on all `62` non-dictatorial preference aggregators; positive definiteness $Q \succ 0$ and full row rank of $A$ guarantee invertibility of the Schur matrix $A Q^{-1} A^T \succ 0$.
- **Space Bridged:** Bridges finite social-choice exhaustion (`2 / 64` dictatorships), dominant-strategy VCG mechanism payments, and exact rational KKT Schur-complement optimization with zero duality gap.
- **Failing Twin:** In a first-price auction a winning bid may be lowered while retaining the item, strictly improving the buyer’s payoff. In optimization an indefinite quadratic form can give a stationary point with no minimum. For $x^2-y^2$ the origin is stationary and the objective is unbounded below.
