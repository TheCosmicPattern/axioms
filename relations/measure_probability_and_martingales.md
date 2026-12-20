# Real Measure, Jordan–Hahn Carriers, Concentration & Martingale Stopping

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Relational Whole`](../axioms/relational_whole.md) · [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) · [`Terminal Return`](../axioms/terminal_return_and_continuation.md) · [`Certified Completion`](../axioms/certified_archimedean_completion.md) · Terminology: [Support, Balance & Certified Intervals](../terminology/GLOSSARY.md) (`TR01`, `TR160–TR161`) · Companion Engine: `RealMeasureAndConcentrationEngine` (`--audit-analysis-and-pde`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Signed measures, finite expectations, stopping times, and definite integrals routinely invite four confusions: treating net signed mass as total variation, ignoring within-fiber variance when pooling data, mistaking an anticipative peeking rule for a valid stopping time, and trusting floating-point midpoint approximations of bounded sums. The sections below isolate exact signed carriers, orthogonal variance splits, adapted martingale conservation, and certified monotone brackets strictly over finite sets and rational arithmetic.

## 1. Signed Jordan–Hahn Carriers & Level-Set Lebesgue Agreement

**Generating Core Faces**: [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`, Axiom III.5), [`Certified Completion`](../axioms/certified_archimedean_completion.md) (`Face XIII`).

Let $\Omega$ be a finite carrier equipped with the full subset algebra $\mathcal{B} = 2^\Omega$ and an additive signed measure $\mu : \mathcal{B} \to \mathbb{Q}$ satisfying $\mu(A \sqcup B) = \mu(A) + \mu(B)$.

1. **Unique Disjoint Positive and Negative Carriers:** Define the positive carrier $P = \{\omega \in \Omega : \mu(\{\omega\}) > 0\}$, the nonpositive carrier $N = \Omega \setminus P$, positive variation $\mu^+(A) = \mu(A \cap P)$, and negative variation $\mu^-(A) = -\mu(A \cap N)$. Then $\Omega = P \sqcup N$ decomposes $\mu$ uniquely into non-negative finite measures obeying $\mu = \mu^+ - \mu^-$ and total variation
   $$|\mu|(\Omega) = \mu^+(\Omega) + \mu^-(\Omega) \ge \lvert \mu(\Omega) \rvert = \lvert \mu^+(\Omega) - \mu^-(\Omega) \rvert.$$
   In particular, total net mass $\mu(\Omega) = 0$ never implies $|\mu|(\Omega) = 0$: positive and negative regions balance in net signed weight without annihilating their separate variation.
2. **Partition-Invariant Simple Lebesgue Summation:** For any rational simple function $f = \sum_{i=1}^k c_i \mathbf{1}_{E_i}$ on disjoint cells $E_i$, regrouping cells by attained output levels $y \in f(\Omega)$ leaves the exact rational integral invariant:
   $$\sum_{i=1}^k c_i\,\mu(E_i) = \sum_{y \in f(\Omega)} y\,\mu\bigl(\{\omega \in \Omega : f(\omega) = y\}\bigr).$$
   Evaluating on a finer subpartition alters individual cell terms while conserving the level-set weighted sum identically.

- **Reason:** Disjointness $P \sqcup N = \Omega$ ensures every nonzero singleton contributes magnitude $+\lvert\mu(\{\omega\})\rvert$ to $|\mu|(\Omega)$ rather than cancelling across signs, while additivity of $\mu$ across disjoint preimage blocks equates any cell partition refinement to the level-set quotient $f(\Omega)$.
- **Space Bridged:** Bridges net signed mass $\mu(\Omega)$ and total variation $|\mu|(\Omega) = \mu^+(\Omega) + \mu^-(\Omega)$ alongside cell refinements vs. level-set Lebesgue quotients over exact $\mathbb{Q}$.
- **Failing Twin:** Reporting net mass $\lvert \mu(\Omega) \rvert = 0$ on a balanced dipolar charge ($\mu^+(\Omega) = 7$, $\mu^-(\Omega) = 7$) in place of $|\mu|(\Omega) = 14$ erases all active measure variation.

---

## 2. Exact Rational Moment, Concentration & Total-Variance Splits

**Generating Core Faces**: [`Relational Whole`](../axioms/relational_whole.md) (`Face I`), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Certified Completion`](../axioms/certified_archimedean_completion.md) (`Face XIII`).

Let $(K, w)$ be a finite weighted carrier with rational probabilities $w_\omega \in \mathbb{Q}_{>0}$ summing to $\sum_{\omega \in K} w_\omega = 1$, expectation operator $\mathbb{E}[X] = \sum_{\omega} w_\omega X(\omega) \in \mathbb{Q}$, and variance $\operatorname{Var}(X) = \mathbb{E}[(X - \mathbb{E}[X])^2]$.

1. **Zero-Root Rational Moment and Tail Inequalities:** Across all rational observables $X, U, V : K \to \mathbb{Q}$:
   - *Jensen convexity*: $\mathbb{E}[X^2] \ge \mathbb{E}[X]^2$ with equality iff $X$ is constant on $\operatorname{supp}(w)$;
   - *Discrete Cauchy–Schwarz / squared Hölder*: $\langle |U|, |V| \rangle_w^2 \le \mathbb{E}[U^2]\,\mathbb{E}[V^2]$ strictly over $\mathbb{Q}$ with zero square-root extraction;
   - *Markov tail bound*: for $X \ge 0$ and threshold $a \in \mathbb{Q}_{>0}$, $\mathbb{P}(X \ge a) \le \mathbb{E}[X] / a$;
   - *Chebyshev variance exclusion*: for deviation $t \in \mathbb{Q}_{>0}$, $\mathbb{P}(\lvert X - \mathbb{E}[X]\rvert \ge t) \le \operatorname{Var}(X) / t^2$;
   - *Fourth-moment kurtosis lower bound*: setting $Y = (X - \mathbb{E}[X])^2$ in Jensen's inequality gives $\mathbb{E}[(X - \mathbb{E}[X])^4] \ge \operatorname{Var}(X)^2$, with equality iff $(X - \mathbb{E}[X])^2$ is constant.
   When explicit square-root bounds are requested, square quantities over $\mathbb{Q}$ wrap into monotone rational interval brackets via [`CertifiedCompletionEngine`](../axioms/certified_archimedean_completion.md).
2. **Orthogonal-Sum Total-Variance Fiber Partition:** For any subset of mutually constraining views $S \subseteq \Omega$ partitioning carrier $K$ into equivalence blocks $E(S)$ ([`Face I`](../axioms/relational_whole.md)), every rational observable $X : K \to \mathbb{Q}$ splits identically over $\mathbb{Q}$ into explained between-fiber variance plus remaining within-fiber alias variance:
   $$\operatorname{Var}(X) = \operatorname{Var}\bigl(\mathbb{E}[X \mid S]\bigr) + \mathbb{E}\bigl[\operatorname{Var}(X \mid S)\bigr],$$
   where $\mathbb{E}[\operatorname{Var}(X \mid S)] = 0$ **if and only if** the distinction defect vanishes ($D(S; X) = \varnothing$, so $S$ determines $X$ functionally). Treating a pooled coarse expectation $\mathbb{E}[X \mid S]$ as zero-residual overlooks the entire interior variance term $\mathbb{E}[\operatorname{Var}(X \mid S)]$.

- **Reason:** Writing $X - \mathbb{E}[X] = (\mathbb{E}[X \mid S] - \mathbb{E}[X]) + (X - \mathbb{E}[X \mid S])$, the cross term sums to zero identically on every $E(S)$-block because $\mathbb{E}[X \mid S]$ is constant per block while $X - \mathbb{E}[X \mid S]$ has zero block conditional expectation; Jensen and Chebyshev follow from pointwise non-negativity weighted by $w_\omega > 0$.
- **Space Bridged:** Bridges pooled between-fiber expectations $\mathbb{E}[X \mid S]$ and interior alias variance $\mathbb{E}[\operatorname{Var}(X \mid S)]$ alongside zero-root rational moment inequalities.
- **Failing Twin:** Applying Jensen's inequality to a strictly concave function ($X \mapsto -X^2$) with reversed inequality sign fails whenever $\operatorname{Var}(X) > 0$, and omitting $\mathbb{E}[\operatorname{Var}(X \mid S)]$ equates two non-constant fibers sharing equal block means onto zero dispersion.

---

## 3. Finite Markov Chains, Doob–Meyer Stopping & Exact Fair-Walk Ruin

In `--audit-markov`, two transitions of probability $1/4$ from state 0 back to itself and a transition of probability $1/2$ to absorbing state 1 give a mean hitting time of two steps: $t_0=1+t_0/2$. Dense matrices, sparse triples and sparse JSON objects give the same result. Distinct state spellings such as `"0"` and `"00"` denote the same integer, so their contributions accumulate before the row sum is checked. To enter repeated contributions to exactly the same named edge, use sparse triples.

**Generating Core Faces**: [`Terminal Return`](../axioms/terminal_return_and_continuation.md) (`Face X`, Axiom X.3 & Law 3), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`).

Let $(X_t)_{t=0}^T$ evolve over a finite filtration $(\mathcal{F}_t)_{t=0}^T$ generated by finite-state observations, or via a rational row-stochastic transition matrix $P \in \mathbb{Q}_{\ge 0}^{n \times n}$ satisfying $P \mathbf{1} = \mathbf{1}$.

1. **Markov Probability Conservation & Exact Stationary Nullspace:** Each row sum conservation equation $(P \mathbf{1})_i = 1$ forces $\mathbf{1} \in \ker_{\mathbb{Q}}(I - P)$, while left invariant probability distributions $\pi P = \pi$ solve the exact transposed rational nullspace $\pi^T \in \ker_{\mathbb{Q}}(I - P^T)$ with $\sum_i \pi_i = 1$ and $\pi_i \ge 0$ (distinct from reversible zero-current chains whenever cyclic current $J_{ij} = \pi_i P_{ij} - \pi_j P_{ji} \neq 0$, see [`Face X`](../axioms/terminal_return_and_continuation.md)).
2. **Discrete Doob–Meyer Compensation & Optional Stopping Contract:** Every finite-horizon rational process decomposes uniquely into an adapted martingale $M_t$ and a predictable compensator $A_t$ (meaning $A_{t}$ depends solely on $\mathcal{F}_{t-1}$):
   $$X_t - X_0 = M_t + A_t, \qquad A_t = \sum_{s=0}^{t-1} \bigl(\mathbb{E}[X_{s+1} \mid \mathcal{F}_s] - X_s\bigr), \qquad \mathbb{E}[M_{t+1} - M_t \mid \mathcal{F}_t] = 0.$$
   For any **valid stopping time** $\tau \le T$ — meaning the stop event $\{\tau = t\}$ belongs strictly to current history $\mathcal{F}_t$ without peeking into future increments — optional stopping preserves exact martingale expectation: $\mathbb{E}[M_\tau] = \mathbb{E}[M_0] = 0$.
3. **Exact Rational Fair-Walk Absorption & Expected Stopping Time:** On the finite state interval $\{0, 1, \dots, N\}$ with absorbing boundary walls $\{0, N\}$ and unbiased rational step probabilities $1/2$ at interior states $1 \le k \le N - 1$, inverting the transient matrix $(I - Q_{\mathrm{tr}})$ over $\mathbb{Q}$ determines both the exact probability of hitting boundary $N$ before $0$ and the exact expected step duration in closed form:
   $$p_k = \frac{k}{N}, \qquad t_k = k(N - k) \qquad (1 \le k \le N - 1),$$
   shifting strictly under any asymmetric drift bias $p_{\mathrm{right}} \neq 1/2$ ([`Face X`](../axioms/terminal_return_and_continuation.md)).

- **Reason:** Adaptedness $\{\tau \le t\} \in \mathcal{F}_t$ makes each stopped indicator $\mathbf{1}[\tau > s]$ orthogonal to zero-mean increment $M_{s+1} - M_s$, forcing $\mathbb{E}[M_\tau] = \sum_{s=0}^{T-1} \mathbb{E}[\mathbf{1}[\tau > s]\,(M_{s+1} - M_s)] = 0$; $p_k$ and $t_k$ solve discrete harmonic balance $2 p_k = p_{k-1} + p_{k+1}$ and Poisson recurrence $t_k = 1 + \frac{1}{2}(t_{k-1} + t_{k+1})$ with zero boundary values.
- **Space Bridged:** Bridges adapted finite-horizon filtrations and anticipative peeking rules through the Doob–Meyer split $X_t - X_0 = M_t + A_t$ and exact rational fair-walk boundary absorption.
- **Failing Twin:** Stopping with an **anticipative rule** $\sigma$ that inspects future outcome $X_{s+1}$ before deciding to stop at time $s$ violates adaptedness and skews expectation systematically away from zero ($\mathbb{E}[M_\sigma] = +1/2 \neq 0$ on a binary fair walk), just as replacing unbiased $1/2$ steps with $p_{\mathrm{right}} = 2/3$ breaks $p_k = k/N$.

---

## 4. Certified Darboux Monotone Refinement Brackets

**Generating Core Faces**: [`Certified Completion`](../axioms/certified_archimedean_completion.md) (`Face XIII`), [`Refinement Holonomy`](../axioms/refinement_holonomy_and_torsion.md) (`Face XI`).

Approximating monotone or piecewise-bounded integrals with single Riemann midpoint floats conceals remainder uncertainty whenever an inequality decision threshold sits inside a single bin width.

1. **Exact Rational Upper and Lower Darboux Brackets:** For any bounded rational function $f : [a, b] \to \mathbb{Q}$ on partition $\Pi = (a = x_0 < x_1 < \dots < x_m = b)$ with cell infimum $m_j \le f|_{[x_{j-1}, x_j]} \le M_j$ over $\mathbb{Q}$, define the lower and upper Darboux sums
   $$L(f, \Pi) = \sum_{j=1}^m m_j(x_j - x_{j-1}) \in \mathbb{Q}, \qquad U(f, \Pi) = \sum_{j=1}^m M_j(x_j - x_{j-1}) \in \mathbb{Q},$$
   packaging the true integral strictly inside the validated interval $\bigl[L(f, \Pi),\; U(f, \Pi)\bigr]$ (`CertifiedInterval`) with exact rational width $U(f, \Pi) - L(f, \Pi)$.
2. **Monotone Nested Inclusion Under Refinement:** Adding partition points $\Pi \subseteq \Pi'$ shrinks uncertainty monotonically without sign inversion:
   $$L(f, \Pi) \le L(f, \Pi') \le U(f, \Pi') \le U(f, \Pi).$$
   For monotone $f$ on $[a, b]$ with uniform dyadic refinement into $2^k$ cells, bracket width equals exact closed form $|f(b) - f(a)|(b - a)/2^k$. Decision predicates comparing against threshold $\theta \in \mathbb{Q}$ classify strictly as `AMBIGUOUS` whenever $\theta \in [L(f, \Pi), U(f, \Pi)]$ rather than emitting uncertified float point inequalities.

- **Reason:** Subdividing interval $[x_{j-1}, x_j]$ cannot decrease local infima $m_j$ or increase local suprema $M_j$, preserving nested rational inclusion unconditionally at zero hardware rounding cost; telescoping adjacent endpoint jumps yields width $|f(b) - f(a)|(b - a)/2^k$ on monotone functions.
- **Space Bridged:** Bridges single-point Riemann/midpoint approximations and certified nested Darboux brackets $[L(f, \Pi), U(f, \Pi)]$ so unresolved threshold crossings report `AMBIGUOUS` instead of uncertified float decisions.
- **Failing Twin:** Reporting a single trapezoid or midpoint sample above threshold $\theta$ when $\theta$ lies inside $[L(f, \Pi), U(f, \Pi)]$ flips truth upon partition refinement whenever high variation hides inside one coarse subinterval.
