# Face XIV — Prefix Code Budgets, Exact Information Coupling & Causal Intervention Separation

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V3, V5)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Occupying edge `(V3, V5)` of the symmetric $K_6$ 15-face axiom geometry, this face unifies **finite prefix-free coding budgets (Kraft–McMillan conservation)**, **exact rational $\chi^2$ coupling and interval-certified Shannon mutual information**, **Markov Data Processing monotonicity ($I(X; Z) \le I(X; Y)$)**, and **discrete structural `do`-intervention calculus separating genuine causal dependence from observational confounding**.
>
> **Misunderstanding Addressed**: Linking continuum transport (`V3`) to global completion (`V5`), this edge refutes correlation-equals-causation, over-allocated prefix, and non-Markov illusions (`M07`, `M08`, `M16`): that passive conditioning $P(Y \mid X) = 7/20$ equals structural intervention $P(Y \mid \mathrm{do}(X)) = 1/2$, that code lengths violating $\sum D^{-\ell_j} \le 1$ (`(1, 1, 2)` at $D = 2$) can remain uniquely decodable, and that downstream increase $I_{\chi^2}(X; Z) > I_{\chi^2}(X; Y)$ can arise from a pure Markov channel without a side-channel bypass.

---

## 1. Primitive Axioms

- **Axiom XIV.1 (Exact Alphabet Code-Length Budget):** Over alphabet radix $D \ge 2$, any prefix-free code length multiset $\{\ell_1, \dots, \ell_k\} \subset \mathbb{Z}_{\ge 0}$ allocates rational unit-tree mass $K_D(\ell) = \sum_{j=1}^k D^{-\ell_j} \in \mathbb{Q}_{\ge 0}$, leaving non-negative slack $1 - K_D(\ell) \ge 0$ iff unique prefix realization holds.
- **Axiom XIV.2 (Dual Rational & Certified Information Measures):** Across any finite joint table $P(X, Y) \in \mathbb{Q}_{\ge 0}^{|X| \times |Y|}$ with positive total mass and marginals $P_X(x), P_Y(y)$:
  - Exact rational $\chi^2$-information: $I_{\chi^2}(X; Y) = \sum_{P_X(x), P_Y(y) > 0} \frac{(P(x, y) - P_X(x) P_Y(y))^2}{P_X(x) P_Y(y)} \in \mathbb{Q}_{\ge 0}$;
  - Certified bit-rate mutual information: $I(X; Y) = \sum_{P(x, y) > 0} P(x, y) \log_2\!\bigl(P(x, y) / (P_X(x) P_Y(y))\bigr)$ computed via `CertifiedCompletionEngine.log2_bracket` over rational intervals ([Face XIII](certified_archimedean_completion.md)).
- **Axiom XIV.3 (Observational vs. Interventional Conditioning):** Across stratified joint distributions $(Z, X, Y)$ obeying backdoor positivity ($P(z, x) > 0$), passive conditional distribution $P(Y = y \mid X = x)$ and atomic surgical intervention distribution
  $$P\bigl(Y = y \mid \mathrm{do}(X = x)\bigr) = \sum_z P(Z = z)\, P(Y = y \mid Z = z, X = x) \in \mathbb{Q}$$
  remain distinct relational operators whose confounding gap $\Delta_{\mathrm{conf}} = P(Y = y \mid \mathrm{do}(X = x)) - P(Y = y \mid X = x)$ vanishes iff confounder $Z$ decouples $X$ and $Y$.

---

## 2. Universal Laws (Derived With Reasons)

1. **Prefix-Budget Conservation (`Kraft–McMillan`):**
   - A uniquely decodable (or instantaneous prefix) code of word lengths $\ell_1, \dots, \ell_k$ over a $D$-symbol tree exists **if and only if** $\sum_{j=1}^k D^{-\ell_j} \le 1$, with strict equality marking a completely saturated frontier (`slack == 0`). *(Reason: each length-$\ell_j$ codeword claims disjoint subtree leaf share $D^{-\ell_j}$ at depth $\max \ell$, whose disjoint sum cannot exceed `1`.)*
2. **Exact Non-Negativity & Data Processing Monotonicity (`DPI`):**
   - Along every Markov chain $X \to Y \to Z$ specified by row-stochastic transition matrix $K_{j, k} = P(Z = k \mid Y = j)$ ($\sum_k K_{j k} = 1$):
     $$0 \le I_{\chi^2}(X; Z) \le I_{\chi^2}(X; Y), \qquad I_{\mathrm{lo}}(X; Z) \le I_{\mathrm{hi}}(X; Y),$$
     with $I_{\chi^2}(X; Y) = 0$ identically **if and only if** $P(x, y) = P_X(x) P_Y(y)$ everywhere. *(Reason: convex $f$-divergences including Pearson $\chi^2$ and Kullback–Leibler divergence contract monotonically under every row-stochastic Markov kernel.)*
3. **Exact Backdoor Structural `do`-Intervention Separation:**
   - Across any exact stratified distribution $P(Z, X, Y)$ with nonzero strata $P(Z = z, X = x) > 0$, marginalizing conditional responses $P(Y \mid Z, X)$ against unconditional confounder weights $P(Z)$ recovers causal distribution $P(Y \mid \mathrm{do}(X = x))$ and separates direct causal dependence from observational confounding even when coarse grouping reverses passive conditionals. *(Reason: graph surgery deletes incoming causal arrows into $X$, retaining $P(Z)$ and mechanism $P(Y \mid Z, X)$ while setting $X = x$ with certainty.)*

---

## 3. Structural Obstructions & Impossibility Laws

1. **Over-Allocated Prefix Budgets Cannot Disambiguate:** Length lists exceeding $\sum_j D^{-\ell_j} \le 1$ (e.g. `(1, 1, 2)` at $D = 2$, sum $5/4 > 1$) leave negative budget slack `-1/4` and admit zero unambiguous codes.
2. **Non-Markov Side-Channel Escalation Breaks Data Processing:** Whenever $Z$ receives a direct bypass channel from $X$ outside $Y$, $I_{\chi^2}(X; Z) > I_{\chi^2}(X; Y)$ (`non_markov_violates_dpi = True`), refuting pure Markov mediation $X \to Y \to Z$.
3. **Observational Conditioning Confounds Stratified Mechanisms & Requires Positivity:** Treating $P(Y \mid X)$ as causal intervention misleads systematically under latent $Z$ (`confounding_gap != 0`), while empty strata $P(Z = z, X = x) = 0$ block non-parametric backdoor identification (`ValueError`).

---

## 4. Canonical Minimal Realizations & Exact Witnesses

- **Prefix Budget Pass vs. Failing Twin (`python3 -B -m pure_relations --audit-info-causal`):**
  - *Saturated binary tree:* `(1, 2, 3, 3)` at $D = 2$ gives `kraft_sum = 1` (`satisfies_kraft = True`, `slack = 0`).
  - *Failing twin:* `(1, 1, 2)` yields `kraft_sum = 5/4` (`satisfies_kraft = False`, `slack = -1/4`).
- **Exact `DPI` & Symmetric Binary Channel Witness:**
  - Joint distribution `[[3/8, 1/8], [1/8, 3/8]]` gives `chi2_mi_xy = 1/4` and positive interval `shannon_mi_xy > 0`; passing $Y$ through Markov channel `[[3/4, 1/4], [1/4, 3/4]]` contracts coupling to `chi2_mi_xz = 1/16 <= 1/4` (`dpi_chi2_holds = True`).
  - *Failing twin (Side-Channel Bypass):* letting $Z$ observe $X$ directly above $I_{\chi^2}(X; Y)$ flags `non_markov_violates_dpi = True`.
- **Causal Simpson Intervention Witness (`do_simpson`):**
  - Stratified table `{(0,0,1):8, (0,0,0):8, (0,1,1):3, (0,1,0):1, (1,0,1):0, (1,0,0):4, (1,1,1):4, (1,1,0):12}` yields passive `obs_P_y_given_x = 7/20` vs. surgical `do_P_y_given_do_x = 1/2` (`confounding_gap = 3/20`, `confounded = True`).

---

## 5. Applied Operational Procedures (How to Use Face XIV)

1. **Validate Variable-Length Code Budgets Prior to Prefix Assignment:** Run `InformationAndCausationEngine.kraft_mcmillan_audit(lengths, D)` and enforce `satisfies_kraft == True`.
2. **Audit Information Loss Along Markov Chains:** Run `exact_mutual_info_and_dpi(joint_counts, markov_channel=K)` over $\mathbb{Q}$ and rational `log2_bracket` intervals.
3. **Separate Causal Mechanisms From Confounded Observations:** Run `structural_causal_do_intervention(joint_zxy, intervene_x, target_y)` to verify stratum positivity and inspect $(P(Y \mid X),\; P(Y \mid \mathrm{do}(X)),\; \Delta_{\mathrm{conf}})$.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V3, V5)` — 4 Triangles, 8 Links)

Face XIV guards the seam between passive observation and active intervention: a Markov channel can only contract mutual information (so downstream increase exposes a hidden bypass), and passive conditioning can reverse the true causal direction whenever a latent confounder couples input and outcome:

- **$\to$ Co-Present Kernel, Continuum & Interval Bridges ([Face I](relational_whole.md), [Face III](partial_offset_continuum.md), [Face XIII](certified_archimedean_completion.md)):** Structural `do`-intervention elevates [Face I](relational_whole.md)'s transverse subgroup reversal into backdoor causal adjustment, while `DPI` pairs [Face III](partial_offset_continuum.md)'s Markov contractions cleanly with [Face XIII](certified_archimedean_completion.md)'s certified $\log_2$ bounds.
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V3, V5)` of $K_6$, Face XIV closes four opposite triangles:
  - **`V0` triangle:** [Face III](partial_offset_continuum.md) `(V0, V3)` $\leftrightarrow$ [Face XI](refinement_holonomy_and_torsion.md) `(V0, V5)` — Markov contraction and pivot coercivity keep information loss separated from structural drift;
  - **`V1` triangle:** [Face VI](sectioned_quotient_folds.md) `(V1, V3)` $\leftrightarrow$ [Face XII](cohomology_and_fiber_separation.md) `(V1, V5)` — prefix-tree Kraft budgets and artifact-stripping discovery prevent redundant re-encodings from adding fake information;
  - **`V2` triangle:** [Face VII](toric_phase_interworking.md) `(V2, V3)` $\leftrightarrow$ [Face XIII](certified_archimedean_completion.md) `(V2, V5)` — exact rational probabilities and interval-certified $\log_2$ bounds keep Shannon information float-free;
  - **`V4` triangle:** [Face X](terminal_return_and_continuation.md) `(V3, V4)` $\leftrightarrow$ [Face XV](typed_categories_and_functoriality.md) `(V4, V5)` — irreversible probability currents and chart-relabeling invariance keep causal mechanisms separate from coordinate artifacts.
