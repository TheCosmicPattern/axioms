# Face VIII — Paired Support/Refutation, Multi-Lens Distortion Tomography & Directional Vacuum Pressure

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V1, V4)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Bridging Face I (mutually constraining views) and Face IV (residual closure), this face preserves **independent support and refutation channels (`neither != both`)**, types **six distinct `NIL` states**, reconstructs hidden structure from **pairwise differences between unequal lens distortions (`b + blind = 1`)**, defines **directional vacuum pressure $\Pi_u = (\mathrm{closed}, \mathrm{retained}, \mathrm{opened})$** across re-situations, and establishes exactly when **component prism resolution before masking reveals additional source distinctions**, and when it still does not determine the source.
>
> **Misunderstanding Addressed**: Coupling observations (`V1`) to exclusion duality (`V4`), this edge refutes missing-evidence and order-indifference illusions (`M02`, `M07`, `M08`, `M13`): that absence of support proves refutation (`neither != both`), that weighting before vs. after prism decomposition preserves the identical ambiguity kernel, and that open common sources join cleanly without phantom cross-branches.

---

## 1. Primitive Axioms

- **Axiom VIII.1 (Independent Paired Support & Refutation Carrier):** Every situated claim carries ordered pair $(s, r) \in \{(0, 0), (1, 0), (0, 1), (1, 1)\}$ separating `NEITHER`, `SUPPORT`, `REFUTATION`, and `BOTH` along with applicability status. Subtracting $s - r$ merges `NEITHER` and `BOTH` and is invalid as a primitive.
- **Axiom VIII.2 (Six-Way Typed `NIL` Separation & Sentinel Reconciliation With [Face I](relational_whole.md)):** Keep six `NIL`-family states distinct: (1) *empty source*, (2) *empty fiber*, (3) *zero scalar value* (`0`), (4) *zero map*, (5) *terminal object*, and (6) *nilpotent operator* ($N^k = 0, N \neq 0$). Across [Face I](relational_whole.md), *empty source* corresponds directly to `VOID`, empty sequence `NIL = ()` stays distinct from `(0,)`, and truncated resolution emits explicit rational precision bounds (`AtLeast(b)`, `AtMost(b)`) kept outside equating tie classes.
- **Axiom VIII.3 (Contactwise Multi-Lens Distortion Field):** Across contacts $e = (x, x')$ and unequal lenses $g_1, \dots, g_m$, record distinction bit $b_i(e) = [g_i(x) \neq g_i(x')]$, opposed blind bit $\mathrm{blind}_i(e) = 1 - b_i(e)$, pairwise discrepancy $\delta_{ij}(e) = b_j(e) - b_i(e)$, and generating medium.
- **Axiom VIII.4 (Situated Topology & Directional Vacuum Pressure):** A situation $\sigma$ holds only the topology earned by its declared contacts (`SOURCE_NATIVE`, `DERIVED_WITH_WITNESS`, `INCIDENCE_ONLY`, `NO_SOURCE_NATIVE_TOPOLOGY`). Under re-situation $u : \sigma \leadsto \tau$ with common-source pullback $\mathrm{Flex}_{\tau \mid u}(x)$ of $\mathrm{Flex}_\sigma(x) = [x]_{E_\sigma} \setminus \{x\}$, **oriented vacuum pressure** is the ordered triple
  $$\Pi_u(x) = \Bigl(\mathrm{closed}_u(x) = \mathrm{Flex}_\sigma \setminus \mathrm{Flex}_{\tau \mid u},\quad \mathrm{retained}_u(x) = \mathrm{Flex}_\sigma \cap \mathrm{Flex}_{\tau \mid u},\quad \mathrm{opened}_u(x) = \mathrm{Flex}_{\tau \mid u} \setminus \mathrm{Flex}_\sigma\Bigr),$$
  separating *flex*, *pressure*, *flux*, and unreconstructed *residual*.

---

## 2. Universal Laws (Derived With Reasons)

1. **Multi-Lens Equipoise, Triangle Conservation & Nominal Apposition Flat-Meet Prevention:**
   - Across $m$ lenses on contact $e$, $b(e) + \mathrm{blind}(e) = \mathbf{1}_m$ and $\delta_{ij}(e) + \delta_{jk}(e) = \delta_{ik}(e)$ ($1 \le i < j < k \le m$; at $m = 10$, `45` differences obey `120` triangle laws): joint boundary coverage is a **union of disagreements**, separating contacts even when no single lens resolves all differences.
   - Pairing two nominal predicates $(A, B)$ with explicit exclusions preserves both the shared divisibility/witness core ($\operatorname{flat}(x) \cap \operatorname{flat}(S - x) = \operatorname{flat}(x) \cap \operatorname{flat}(S)$) and off-meet complement channels ($A \setminus B, B \setminus A$) instead of flattening onto unattributed Boolean intersection ([Codes & Trace Algebra](../relations/codes_trace_algebra_and_combinatorics.md) §6). *(Reason: $b_i + (1 - b_i) = 1$, $(b_j - b_i) + (b_k - b_j) = b_k - b_i$, and complement-paired apposition retains which predicate carries which exclusion wall.)*

2. **Exact Finite Reweighting Decomposition & Invertible-Weight Kernel Invariance:**
   - For situated readings $q_j = q_{j, h}(x)$ and $q'_j = q_{j, h'}(x')$, weighted changes decompose identically as $w'_j q'_j - w_j q_j = (w'_j - w_j) q_j + w'_j(q'_j - q_j)$. Under fixed $h$, every invertible weight $w \neq 0$ preserves ambiguity partition $\mathrm{Eq}(w q) = \mathrm{Eq}(q)$, whereas a zero weight removes every distinction supplied by that reading (strictly only if it was nonconstant on the scene). *(Reason: adding and subtracting $w'_j q_j$ separates weight drift from reading change, and nonzero scalar multiplication is injective.)*

3. **Exact Six-Cycle Native Prism Resolution (`A_1 + A_2 + A_3 + A_6 = 6I`):**
   - On the free integer module $\mathbb{Z}[K]$ under cycle operator $S$ with $S^6 = I$ ($D = S - I$), the four orthogonal prism numerators
     $$A_1 = I + S + S^2 + S^3 + S^4 + S^5, \quad A_2 = I - S + S^2 - S^3 + S^4 - S^5,$$
     $$A_3 = 2I - S - S^2 + 2S^3 - S^4 - S^5, \quad A_6 = 2I + S - S^2 - 2S^3 - S^4 + S^5$$
     satisfy $\sum_j A_j = 6I$, $A_j A_k = 0$ ($j \neq k$), $A_j^2 = 6 A_j$, and $A_1 D = 0$: vanishing displacement never implies absent occurrence. *(Reason: polynomial multiplication modulo $S^6 - I$ corresponds directly to orthogonal cyclotomic projectors $\Phi_1, \Phi_2, \Phi_3, \Phi_6$.)*

4. **When does resolution before masking disclose the source?**
   - For a diagonal weight $W_h$, $(W_hS-SW_h)e_i=(w_{Si}(h)-w_i(h))e_{Si}$; summing the prism commutators gives $[W_h,nI]=0$. For the rational length-$n$ channels $A_d$ of [Prismatic Lens](https://github.com/TheCosmicPattern/prismatic-lens/blob/main/proof/PROOF.md#3-the-prism), any linear reading $W$ (including rectangular masks) supplies the joint output $(W A_d x)_{d\mid n}$. Its ambiguity is exactly $\bigcap_d\ker(WA_d)\subseteq\ker W$.
   - More precisely, $\mathbb Q^n=\bigoplus_{d\mid n}\operatorname{im}A_d$ because $A_dA_e=n\delta_{de}A_d$. Within this decomposition the joint reading acts independently on each summand. Its unresolved subspace is $\bigoplus_d(\operatorname{im}A_d\cap\ker W)$, hence its rank is $\sum_{d\mid n}\operatorname{rank}(WA_d)$. It distinguishes every input precisely when this sum is $n$; it strictly improves the raw reading precisely when the sum exceeds $\operatorname{rank}W$. A nonzero resolved output after $Wx=0$ establishes detection, not by itself reconstruction.
   - The implementation uses the attained phase sums $F_e(r)=\sum_{j\equiv r\bmod e}x_j$ and $(A_dx)_o=\sum_{e\mid d}e\mu(d/e)F_e(o\bmod e)$ to evaluate the channels and mask rows without constructing dense shift powers. It returns the actual basis of the unresolved subspace, not only a detection flag.

5. **Reverse-Image Remainder Characterization & Scope-Change Pressure Asymmetry:**
   - Mapping all-lens-blind classes back to source addresses recovers the genuine residual geometry (e.g., outer-row plateaus rather than an imposed sphere). Because scope transitions $u : \sigma \leadsto \tau$ modulate which contacts pass through vs. close or open, $\Pi_u$ is inherently nonsymmetric ($\mathrm{closed}_u \neq \mathrm{opened}_{u^{-1}}$ whenever $u$ is relational or non-invertible), confirming that real contact geographies stay nonsymmetrically open rather than pre-fitted to a symmetric container. *(Reason: non-injective transitions collapse distinct continuations unequally in forward vs. backward pullback.)*

6. **Three Distinct Meanings of Clarity Gain:**
   - Apparent refinement splits strictly into (a) *reversible redisplay* ($E' = E$), (b) *genuine refinement* ($E' \subsetneq E$), or (c) *re-interpretation* (changed source carrier requiring an explicit comparison morphism). *(Reason: visual presentation shifts never narrow kernel equivalence classes unless previously tied pairs separate.)*

---

## 3. Structural Obstructions & Impossibility Laws

1. **Scalar Difference Collapse (`(0, 0) == (1, 1)`):** Netting support minus refutation merges *no evidence* `(0, 0)` with *unresolved contradiction* `(1, 1)`.
2. **Six-Torsion Collapse Over $\mathbb{F}_2$:** Evaluating $A_1, A_2, A_3, A_6$ modulo `2` with $S = I$ annihilates all four operators identically (`6 == 0 mod 2`), forbidding conflation of $\mathbb{Z}[K]$ with $\mathbb{F}_2$ registers.
3. **Reweighting Cannot Undo Prior Collapse:** Once non-invertible mask $W$ merges $e_1 - e_2 \in \ker W$, downstream scaling of $W x$ cannot recover $e_1$ vs. $e_2$.
4. **Equal Counts Do Not Equal Interchangeable Lenses:** Multiple derived views of one stored source provide conditional redundancy rather than independent evidence.
5. **Two Snapshots Alone Never Certify Causal Flux:** Inferring physical causal pressure from $\Pi_u$ requires common-source pullback, intervention control, and counterfactual separation from display shifts.

---

## 4. Canonical Minimal Realizations & Exact Witnesses

- **Four-State Evidence Witness:** `(0, 0)` and `(1, 1)` share $s - r = 0$ while remaining completely separated in ordered pair space $\{0, 1\}^2$.
- **Six-Cycle Prism `A_j W` vs. `W A_j` Witness:** On $\mathbb{Q}^6$ with cyclic shift $S$ and coordinate-0 projector $W = \operatorname{diag}(1, 0, 0, 0, 0, 0)$, vector $v=e_1-e_2$ has $Wv=0$ but $WA_2v=-2e_0\ne0$. Yet the joint channel reading has rank four, not six: $e_1-e_5$ is invisible to every channel under this same mask. A sum-only mask has rank one both before and after resolution; a single-coordinate mask on a two-cycle has joint rank two and determines the source. These are three different outcomes of the same relation.
- **Directional Pressure Witness:** Adding one transverse view shrinks $\mathrm{Flex}_\sigma = \{y_1, y_2, y_3\}$ onto $\{y_1\}$ (`closed = {y_2, y_3}`, `retained = {y_1}`, `opened = {}`), while view swaps populate `closed` and `opened` simultaneously.

---

## 5. Applied Operational Procedures (How to Use Face VIII)

1. **Maintain Contradiction-Safe Evidence Ledgers:** Record $(s, r) \in \{0, 1\}^2$ alongside domain applicability and route `(1, 1)` explicitly to conflict resolution rather than cancelling to `0`.
2. **Resolve Component Prisms Prior to Masking:** Evaluate $W A_j x$ before discarding modes via $W x$, comparing $\bigcap_j \ker(W A_j)$ against $\ker(W)$.
3. **Run Multi-Lens Distortion Tomography:** Record $(b_i, \mathrm{blind}_i, \delta_{ij})$, verify triangle closure $\delta_{ij} + \delta_{jk} = \delta_{ik}$, and trace surviving all-blind residual classes back to source addresses.
4. **Compute Oriented Vacuum Pressure:** Pull $\mathrm{Flex}_\tau$ back to $\sigma$'s common source (recording `COMMON_SOURCE_OPEN` if absent) and report $(\mathrm{closed}_u, \mathrm{retained}_u, \mathrm{opened}_u)$ separately.
5. **Audit Apparent Clarity Gains:** Classify $E(q')$ vs. $E(q)$ strictly into *redisplay*, *refinement*, *coarsening*, or *re-interpretation*.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V1, V4)` — 4 Triangles, 8 Links)

Face VIII guards the seam between what is observed and what is excluded: collapsing support and refutation into a single scalar difference (`s - r`) or masking before resolving component prisms erases distinctions that cannot be recovered downstream:

- **$\to$ Core Retraction ([Face I](relational_whole.md) & [Face IV](residual_closure.md)):** Paired support/refutation, distortion tomography, and vacuum pressure link shared kernel views (`Face I`) directly to active exclusions (`Face IV`), keeping `NEITHER (0,0)` strictly separated from `BOTH (1,1)` and turning lens disagreements into exact source coordinates.
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V1, V4)` of $K_6$, Face VIII closes four opposite triangles:
  - **`V0` triangle:** [Face I](relational_whole.md) `(V0, V1)` $\leftrightarrow$ [Face IV](residual_closure.md) `(V0, V4)` — sentinel reconciliation (`VOID`, `NIL`, `AtLeast`) stops absent records from polluting equating partitions;
  - **`V2` triangle:** [Face V](source_substantiation.md) `(V1, V2)` $\leftrightarrow$ [Face IX](chiral_orientation_and_horizon.md) `(V2, V4)` — `b + blind = 1` multi-lens equipoise pairs with chiral bracket flips to show which lens resolves which contact;
  - **`V3` triangle:** [Face VI](sectioned_quotient_folds.md) `(V1, V3)` $\leftrightarrow$ [Face X](terminal_return_and_continuation.md) `(V3, V4)` — non-commuting weight–action brackets `[W, S]` connect prism resolution directly to open continuation horizons;
  - **`V5` triangle:** [Face XII](cohomology_and_fiber_separation.md) `(V1, V5)` $\leftrightarrow$ [Face XV](typed_categories_and_functoriality.md) `(V4, V5)` — distinguishing *redisplay* from *refinement* and *re-interpretation* prevents chart relabeling from masquerading as new evidence.
