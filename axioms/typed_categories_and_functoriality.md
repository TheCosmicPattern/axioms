# Face XV — Typed Finite Categories, Diagonalization Obstructions & Chart-Invariant Functoriality

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V4, V5)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Occupying edge `(V4, V5)` of the symmetric $K_6$ 15-face axiom geometry, this face formalizes **small finite categories and exact natural transformations (`FiniteCategory`, `FunctorialityAndComputabilityEngine`)**, constructs explicit **Cantor diagonal / halting anti-diagonal separation witnesses**, and enforces the **Anti-Topography Theorem (`check_topography`)** proving that intrinsic relational invariants remain invariant under bijective value relabeling while raw numeric spans move purely as chart artifacts.
>
> **Misunderstanding Addressed**: Bridging residual duality (`V4`) to completion (`V5`), this edge refutes chart-artifact and fixed-enumeration illusions (`M01`, `M04`, `M06`): that bijective label relabeling (shifting raw coordinate span from `1` to `50`) changes relational defects, and that finite table projections escape Cantor anti-diagonal separation without bound-free proofs.

---

## 1. Primitive Axioms

- **Axiom XV.1 (Explicitly Typed Small Category):** Finite category $\mathcal{C} = (\mathrm{Ob}, \mathrm{Mor}, \circ, \mathrm{id})$ specifies objects, typed morphism endpoints $(a, b)$, left and right identities ($\mathrm{id}_b \circ f = f = f \circ \mathrm{id}_a$), closed binary composition across composable pairs, and exhaustive associativity $h \circ (g \circ f) = (h \circ g) \circ f$.
- **Axiom XV.2 (Structure-Preserving Functors & Naturality Squares):** Pair $(F_{\mathrm{Ob}}, F_{\mathrm{Mor}}) : \mathcal{C} \to \mathcal{D}$ forms a functor iff it preserves endpoints, sends $\mathrm{id}_a \mapsto \mathrm{id}_{F(a)}$, and obeys $F(g \circ f) = F(g) \circ F(f)$ everywhere; family $\{\eta_a : F(a) \to G(a)\}$ is natural iff $\eta_b \circ F(f) = G(f) \circ \eta_a$ across every morphism $f : a \to b$.
- **Axiom XV.3 (Chart-Relabeling Invariance vs. Coordinate-Metric Artifacts):** Under any bijective coordinate relabeling $\sigma$ on non-sentinel view values in subset $S$ of `Whole` $W$, every structural invariant of $(W, S, t)$ — `defect_size`, `epimorphic_regime`, `minimal_acquisition`, `kernel_partition` — stays identical (`invariant == True`), whereas numeric spans shift purely as chart artifacts (`coordinate_chart_artifact_exposed == True`).

---

## 2. Universal Laws (Derived With Reasons)

1. **Finite Diagonalization & Halting-Separation Law:**
   - On any $n \times n$ binary enumeration matrix $T \in \{0, 1\}^{n \times n}$ listing candidate total maps $f_0, \dots, f_{n-1}$, flipped anti-diagonal
     $$\bar{d}_i := 1 \oplus T_{i, i} \pmod 2 \qquad (0 \le i < n)$$
     differs strictly from every row (`bar_d != T[i]`), proving no finite table captures all total maps $\{0, \dots, n-1\} \to \{0, 1\}$, whereas naive diagonal copying ($d_i = T_{i, i}$) can collide inside the enumeration. Exact diagonalization certifies universal self-membership and halting undecidability on total enumerations without asserting bounded-resource separations ($\mathrm{P}$ vs. $\mathrm{NP}$). *(Reason: assuming $\bar{d} = T_r$ forces contradiction $\bar{d}_r = T_{r, r} = 1 \oplus T_{r, r}$ at coordinate $r$.)*
2. **Chart-Invariant Relational Equivalence & Five-Kind Anti-Topography Necessity Gate:**
   - Substituting arbitrary injective weights or spacings $\sigma : I_j \to \mathbb{Q}$ preserves fiber equality $q_j(\sigma(x)) = q_j(\sigma(y)) \iff q_j(x) = q_j(y)$ and non-equating sentinels (`VOID`, `AtLeast`, `AtMost`), keeping relational defects invariant while distorting coordinate spans. Across five distinct imposed topographies — (1) *metric distance*, (2) *smoothing kernel*, (3) *radix/coordinate scaling*, (4) *cluster/threshold binning*, and (5) *continuous interpolation* — `check_topography_necessity` separates gratuitous coordinate artifacts from cases where genuine metric or order structure breaks an irreducible alias fiber. *(Reason: relational equivalence classes depend strictly on block preimages $q_j^{-1}(v)$, never numeric labels attached to blocks.)*
3. **Exact Category & Naturality Audit Completeness:**
   - Exhaustive verification over finite presentations $(\mathrm{Ob}, \mathrm{Mor}, \circ, \mathrm{id})$ certifies composition closure, identity laws, triple associativity, functorial preservation, and naturality squares with zero heuristic omissions, isolating swapped compositions (`g o f` vs. `f o g`) or failing morphisms directly. *(Reason: finiteness renders universal categorical equations decidable by exhaustive tuple checks.)*

---

## 3. Structural Obstructions & Impossibility Laws

1. **Self-Application Completeness Impossibility:** Any total evaluator embedded inside a table is refuted at coordinate $r$ by $\bar{d}_r = 1 \oplus T_{r, r}$, while unflipped diagonal copies fail to escape.
2. **Topographical Metric Illusion:** Extracting distances, spreads, or bins from arbitrarily scaled discrete identifiers fabricates chart artifacts (`raw_coordinate_span_orig != raw_coordinate_span_relabeled`) that disappear under bijective relabeling.
3. **Non-Natural Component Mismatch:** Functors $F, G : \mathcal{C} \to \mathcal{D}$ sharing valid pointwise maps $\eta_a : F(a) \to G(a)$ can still violate $\eta_b \circ F(f) = G(f) \circ \eta_a$ across morphism $f$.

---

## 4. Canonical Minimal Realizations & Exact Witnesses

- **Anti-Diagonal Separation Witness (`python3 -B -m pure_relations --audit-category-topo`):** On $3 \times 3$ table `[[1, 0, 1], [0, 1, 0], [1, 1, 0]]`, `cantor_diagonal_and_halting_obstruction` produces `anti_diagonal = (0, 0, 1)` (`absent_from_all_rows = True`) vs. colliding naive diagonal `(1, 1, 0)`.
- **Anti-Topography Witness (`check_topography`):** On XOR rows `[(0,1,0), (1,1,1), (0,2,1), (1,2,0)]`, nonlinear quadratic relabeling leaves `defect_size == 0` and all relational invariants fixed (`all_relational_invariants_preserved = True`) while raw numeric spans shift (`coordinate_chart_artifact_exposed = True`).
- **Finite Category & Broken Naturality Twin:** On 2-object arrow category `A -> B`, valid functors $F, G$ pass `audit_axioms()["valid"] == True` and `check_functor`; perturbing one component violates $\eta_b \circ F(f) = G(f) \circ \eta_a$ at named witness morphism `f`.

---

## 5. Applied Operational Procedures (How to Use Face XV)

1. **Validate Finite Categories, Functors & Natural Transformations:** Build `FiniteCategory`, audit `.audit_axioms()`, and check functors/naturality squares exhaustively.
2. **Audit Heuristic Coordinate Embeddings:** Execute `check_topography` across role subsets and reject any downstream rule exploiting raw relabeled spans (`coordinate_chart_artifact_exposed == True`).
3. **Construct Explicit Diagonal Refutations:** Call `cantor_diagonal_and_halting_obstruction(table_bits)` to surface escaping anti-diagonals beside colliding naive diagonals.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V4, V5)` — 4 Triangles, 8 Links)

Face XV guards the seam between intrinsic structure and chosen representation: if relabeling labels changes a metric or span while leaving every equivalence partition untouched, the apparent structure belonged to the chart rather than the object:

- **$\to$ Kernel Invariance, Closure & Cohomology Bridges ([Face I](relational_whole.md), [Face IV](residual_closure.md), [Face XII](cohomology_and_fiber_separation.md)):** Anti-topography grounds [Face I](relational_whole.md)'s pure relational partitions and [Face IV](residual_closure.md)'s anti-topography safeguard (`Safeguard 18`) in relabeling invariance, while natural transformations extend [Face XII](cohomology_and_fiber_separation.md)'s artifact stripping to small-category transport.
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V4, V5)` of $K_6$, Face XV closes four opposite triangles:
  - **`V0` triangle:** [Face IV](residual_closure.md) `(V0, V4)` $\leftrightarrow$ [Face XI](refinement_holonomy_and_torsion.md) `(V0, V5)` — path independence and inverse-limit stability separate functorial closure from level-wise coincidence;
  - **`V1` triangle:** [Face VIII](paired_evidence_and_exclusion.md) `(V1, V4)` $\leftrightarrow$ [Face XII](cohomology_and_fiber_separation.md) `(V1, V5)` — chart-invariant clarity audits and typed sentinels stop cosmetic redisplays from inflating evidence;
  - **`V2` triangle:** [Face IX](chiral_orientation_and_horizon.md) `(V2, V4)` $\leftrightarrow$ [Face XIII](certified_archimedean_completion.md) `(V2, V5)` — non-commutative composition and Cantor anti-diagonals separate computable tables from universal completion;
  - **`V3` triangle:** [Face X](terminal_return_and_continuation.md) `(V3, V4)` $\leftrightarrow$ [Face XIV](information_and_causal_intervention.md) `(V3, V5)` — polynomial degree escape and backdoor invariance preserve causal separation under arbitrary coordinate relabeling.
