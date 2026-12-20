# Time, Timing, Rhythm, Epochs & Coupled Choreography

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Relational Whole`](../axioms/relational_whole.md) · [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) · [`Sectioned Folds`](../axioms/sectioned_quotient_folds.md) · [`Toric Interworking`](../axioms/toric_phase_interworking.md) · [`Information & Causation`](../axioms/information_and_causal_intervention.md) · Terminology: [Temporal & Registration Grammar](../terminology/GLOSSARY.md) (`TR57`–`TR98`, `TR140`–`TR180`) · Cross-Links: [Finite Geometry](finite_geometry_and_cyclic_transfers.md) · [Codes & Trace Algebra](codes_trace_algebra_and_combinatorics.md) · [Continuum Transfer](continuum_transfer_and_operational_routing.md) · [Spectral Boundary](spectral_boundary_and_physical_responses.md) · [Residual Transport](residual_transport_and_compactification_walls.md) · Companion Engine: `TemporalRhythmAndChoreographyEngine`, `HFieldAndTransportEngine` (`--audit-timing-rhythm`, `--audit-hfield-transport`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Time in relational mathematics is derived downstream rather than assumed as an absolute root coordinate: situated occurrences yield normalization-free contacts, paired differential operators, timing registrations, and finally coordinate time charts (`SITUATED_OCCURRENCE` -> `NORMALIZATION_FREE_CONTACT` -> `PAIRED_DIFFERENTIAL_OPERATOR` -> `TIMING_REGISTRATION` -> `COORDINATE_TIME_CHART`; [`Object Types`](../terminology/OBJECT_TYPES.tsv)). Static identities hold in the **rest register**, whereas buffer advances, steps, carries, and frame transitions move in the **motion register**.

## 1. Non-Newtonian Contact Origin & Splitting Time and Duration Roles

Before imposing a clock coordinate or ruler metric, oriented pairwise contacts $\rho_e = (y_v, y_w; v, w)$ order occurrences directly. Once coordinates and norms are attached, four disjoint notions of time parameter and two disjoint notions of duration separate sharply:

1. **Four Disjoint Time Roles:**
   - **Coordinate Time Chart ($t$):** An arbitrary foliation gauge parameter whose global translation $t \mapsto t + t_0$ shifts numerical timestamps without physical change.
   - **Proper Path Arc-Length ($\tau_{\mathrm{prop}}$):** A trajectory functional $\int_\gamma \sqrt{g}$; under Lorentzian squared interval $\Delta s^2 = \Delta t^2 - \Delta x^2$ along $(t, x)$, straight inertial path $(0,0) \to (5,0)$ carries squared interval $\Delta s^2 = 25$, strictly exceeding broken path $(0,0) \to (3,2) \to (5,4)$ ($\Delta s^2 = 5 + 0$), and $(0,0) \to (5,4) \to (10,0)$ yields proper legs $3 + 3 = 6 < 10$.
   - **Irreversible Flow Parameter ($\tau_{\mathrm{th}}$):** A monotone Lyapunov descent ($4 \to 1 \to 0$) breaking inversion $t \mapsto -t$.
   - **Autonomous Semigroup Parameter ($s \ge 0$):** A forward evolution parameter satisfying $S(a + b) = S(a) S(b)$ for non-negative shifts with no required negative-shift inverse $a < 0$.
2. **Two Disjoint Duration Roles:**
   - **Coordinate Interval Difference ($\Delta t = t_2 - t_1$):** An exact coboundary vanishing identically around every closed loop ($0 \to 3 \to -1 \to 0$ sums to zero).
   - **Path-Integrated Extent ($\int_\gamma ds$):** A non-negative step accumulation strictly positive along non-trivial loops ($|3| + |-4| + |1| = 8$).
3. **Timing Registration, Cut-Ruler Rhythms, Meter & Phase Winding:**
   - Global translations preserve paired registration differences $r_k = a_k - e_k$ between actual instant $a_k$ and expected reference $e_k$. For coprime step ratio $b / m$ (default $5/8$), Sturmian beat cuts $q_h = \lfloor b h / m \rfloor$ fire $b$ active beats across inter-onset gaps drawn strictly from $\{\lfloor m/b \rfloor, \lceil m/b \rceil\}$, conserving $b + (m - b) = m$. Projective duration ratios $[\Delta_j]$ stay invariant under tempo doubling $\rho \mapsto 2\rho$ (while physical seconds halve) and remain decoupled from meter stride $M$, phase wrap period $P$, and output-word divisors of period $L$.

- **Reason:** Because a chart coordinate is a gauge choice, proper arc-length integrates path geometry, Lyapunov flow is one-way, and closed coboundaries cancel, merging these into one scalar time parameter confuses zero net coordinate change with positive path extent ([`Relational Whole`](../axioms/relational_whole.md), [`Discrete Incidence`](../axioms/discrete_incidence.md), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md)).
- **Space Bridged:** Bridges normalization-free occurrence contacts, four distinct time parameter roles, and coordinate coboundary differences vs. path-integrated duration alongside Sturmian cut-ruler rhythms.
- **Failing Twin:** Measuring duration strictly by endpoint coordinates $t_2 - t_1$ assigns `0` extent to the oscillating loop $(0 \to 3 \to -1 \to 0)$ (`0 != 8`), equates bent twin worldlines with inertial chords (`6 != 10`), and merges $b = 5$ cut-ruler beats with $M = 4$ metric bars.

---

## 2. Continuation Flex, Asymmetric Pressure & Open-Source Pullback Failures

When coupled observation layers drop branch multiplicity or directional flow balance, downstream natural joins fabricate impossible combinations:

1. **Static Continuation Flex $\mathsf{H}(R)$ & Directional Pressure $\Pi_u$:**
   - For incidence relation $R \subseteq A \times B$, target fiber $\mathsf{H}_R(a) = \{b \in B : (a, b) \in R\}$ carries branch freedom $|\mathsf{H}_R(a)| - 1$. Two anchors can carry identical flex ($|\mathsf{H}_R(a_1)| = |\mathsf{H}_R(a_3)| = 2$, flex `1`) over disjoint image fibers ($\{b_0, b_1\} \cap \{b_3, b_4\} = \varnothing$) while a third overlaps on $\{b_1\}$. Letting $D_{\mathrm{out}}$ and $D_{\mathrm{in}}$ denote diagonal row- and column-sum matrices of weighted contact adjacency $W$, outgoing transition flow $\Pi_u = D_{\mathrm{out}}^{-1} W$ separates strictly from reversed flow $\Pi_u^{\mathrm{rev}} = D_{\mathrm{in}}^{-1} W^T$ ($\|\Pi_u - \Pi_u^{\mathrm{rev}}\|_F^2 = 125/72 > 0$ on an asymmetric 3-node network vs. `0` on a balanced regular graph).
2. **Open-Source Pullback vs. Closed Common Source:**
   - The three recorded sources 0, 1 and 2 each occur with their own left and right branch. Joining on the full source recovers exactly those three triples. Joining on its parity also combines the left branch of 0 with the right branch of 2 and vice versa. An unavailable shared source has a different consequence. Its branches remain in the record, but the join cannot match them. Compare the distinct recorded and recovered triples in both directions. `phantom_count` counts additions and `missing_count` counts losses. Equal totals can conceal both.
3. **Six-Layer Aperture Separation & Eight-Field Transport Contract:**
   - Realizations can match on clock chart (`layer_5`: $t = 1$) and parity syndrome (`layer_2`: $\mathrm{syn} = 0$) while diverging simultaneously in unnormalized order (`layer_0`), pairwise difference sign (`layer_1`), continuation flex (`layer_3`: $0 < 2$), and directional flow asymmetry (`layer_4`: $0 < 125/72$). Cross-domain bridges specify eight explicit components: **source and target**, **map**, **retained information**, **kernel/fiber**, **law**, **lift**, **boundary**, and **consequence** (verified on centered mod-7 transport across $|x| \le 10$ covering `21` valid interior states and `8` out-of-scope states).

- **Reason:** Coarsening an intermediate source key and flattening asymmetric adjacency onto degree-matched counts erases relational ties and orientation preserved inside the kernel fiber ([`Relational Whole`](../axioms/relational_whole.md), [`Residual Closure`](../axioms/residual_closure.md)).
- **Space Bridged:** Bridges static continuation flex $\mathsf{H}(R)$, directional transition pressure $\Pi_u$, and closed common-source joins across all six aperture layers and the eight-field transport contract.
- **Failing Twin:** Omitting `lift` or `boundary`, taking $|x - 7q|$ instead of signed $x - 7q$, assuming $|r| \le 2$ instead of $|r| \le 3$, or joining over $s_{\mathrm{open}}$ manufactures phantom combinations and reconstruction drift.

---

## 3. Four Epoch Classes & Exhaustive Nine-Prefix Syndrome Pigeonhole

Timing boundaries partition into four distinct mechanisms, enforcing explicit one-sided precision bounds whenever an observation truncates before return:

1. **Observation-Return Epoch (`OBSERVATION_RETURN_EPOCH`):** Bounded-horizon observation returns typed lower bound $\mathrm{AtLeast}(20)$ prior to closure (never conflated with exact `0` or completed `20`).
2. **Nullspace-Fold Epoch (`NULLSPACE_FOLD_EPOCH`):** Variable-length folding returns upon zero syndrome inside `[7, 4, 3]_2`. Prefix set $\{0, e_0, \dots, e_6\} \subset \mathbb{F}_2^7$ fills all `8` 3-bit syndromes bijectively (`8/8`); appending *any* 7-bit word as a ninth prefix collides across all `128 / 128` extensions by pigeonhole, while retaining full 7-bit prefix words preserves lossless injectivity.
3. **Capture-Snapshot Epoch (`CAPTURE_SNAPSHOT_EPOCH`):** Two-part exact rational date split $(\mathrm{jd}_1, \delta)$ preserves sub-nanosecond intervals ($\frac{1}{2 \cdot 86400 \cdot 10^9}$ days) lying far below the $2^{-31}$-day ULP floor of 53-bit IEEE significands at Julian magnitudes $\sim 2.46 \times 10^6$ days.
4. **Moving-Frame Epoch (`MOVING_FRAME_EPOCH`):** Mass shift $(1,0,0,0) \mapsto (0, 1/2, 1/2, 0)$ over stationary coordinates $(0, 1, 2, 3)$ yields zero coordinate displacement ($\Delta x = 0$) yet displaces barycenter by exact weight derivative $\Delta \bar{x} = \sum x_i \Delta w_i = 3/2$.

- **Reason:** Three syndrome bits partition $\mathbb{F}_2^7$ into eight cosets completely, forbidding a disjoint ninth syndrome class, while barycenter transport under stationary anchors moves purely via weight transfers $\Delta w_i$ ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md)).
- **Space Bridged:** Bridges the four disjoint epoch classes (observation-return lower bounds, `[7, 4, 3]_2` nullspace folds, two-part rational capture snapshots, and weight-transfer moving frames) so truncated horizons never alias completed returns.
- **Failing Twin:** Substituting `0` for an incomplete return horizon, appending a 9th coset prefix onto `{0, e_0..e_6}`, or measuring moving-frame velocity via $\sum w_i \Delta x_i$ misses nonzero transport $\Delta \bar{x} = 3/2$.

---

## 4. Centered Pin Conservation, Moving-Base Cocycles & Graded Dilations

1. **Centered Modulo-7 Pin Conservation & Coprime Voice Cycles:**
   - Splitting displacement $n - h$ into centered mod-7 residue $x_h = ((n - h + 3) \bmod 7) - 3 \in \{-3, \dots, 3\}$ and integer wrap $W_h = (n - h - x_h)/7$ obeys exact conservation $s + \Delta x_h + 7\,\Delta W_h = 0$ under arbitrary step advance $s$ across all `11,025` triples $(n, h, s) \in [-10, 10]^2 \times [-12, 12]$. Voice conjugation obeys $\overline{z_1} \cdot \overline{z_2} = \overline{z_1 z_2}$ with orientation bit $\sigma \in \{0, 1\}$, and coprime periodicity separates bijective $C_5 \times C_6$ (`30` states) from collapsed $C_4 \times C_6$ (`12` states).
2. **Multi-Step Moving-Base Fredholm Cancellations:**
   - Composing frame updates $L_1 = \bigl(\begin{smallmatrix} 1 & 0 \\ 1 & 1 \end{smallmatrix}\bigr)$ and $L_2 = \bigl(\begin{smallmatrix} 1 & 0 \\ -1/2 & 1/2 \end{smallmatrix}\bigr)$ gives return $M_b = L_2 L_1 = \mathrm{diag}(1, 1/2)$ and singular operator $A_b = I - M_b = \mathrm{diag}(0, 1/2)$ ($\ker A_b = \operatorname{span}(h)$, $h = (1, 0)^T$). Individually nonzero step errors $\varepsilon_1 = (1, 0)^T$ and $\varepsilon_2 = (-1, 1/2)^T$ cancel identically at period completion ($J_b = L_2 \varepsilon_1 + \varepsilon_2 = 0$), spawning a 1D family $k_1 + t h$ ($t \in \mathbb{Q}$) while blocking incompatible target $(1, 0)^T \notin \operatorname{im}(A_b)$ and counting pigeonholes $|B| > |K|$ between codomain $B$ and source $K$.
3. **Graded Polynomial Dilation Obstruction & Scale-Clock Cocycle Lift:**
   - Affine clock reparameterization $x \mapsto a_1(a_0 x + b_0) + b_1$ shifts intercept non-additively ($a_1 b_0 + b_1 \neq b_0 + b_1$). On $\mathbb{Q}[x]_{\le 5}$ under dilation $D(\lambda) = \mathrm{diag}(1, \lambda, \dots, \lambda^5)$, $H = \partial_x$ obeys $H D(\lambda) = \lambda D(\lambda) H$ whereas $A = \partial_x^2$ obeys $A D(\lambda) = \lambda^2 D(\lambda) A$; requiring $A J = J H$ alongside $J D(\lambda) = D(\lambda) J$ ($\lambda \in \{2, 3\}$) forces $J = 0$. Replacing $A$ by scale-clock Euler lift $A_{\mathrm{coc}} = \partial_x (x \partial_x)$ (`(A_coc)_{k-1,k} = k^2`) restores matching dilation weight and yields a unique 1D intertwiner family (`cocycle_lift_nullspace_dim == 1`) with invertible basis $J = \mathrm{diag}(1, 1, 1/2, 1/6, 1/24, 1/120)$ ($\det J = 1/34{,}560$).

- **Reason:** Weight mismatch between $\partial_x$ and $\partial_x^2$ under scale conjugation annihilates every dilation-equivariant intertwiner until Euler factor $x \partial_x$ restores degree homogeneity ([`Relational Whole`](../axioms/relational_whole.md), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md); see [`Spectral Boundary`](spectral_boundary_and_physical_responses.md)).
- **Space Bridged:** Bridges centered mod-7 wrap conservation, multi-step Fredholm period cancellations, and graded polynomial dilations where the Euler scale-clock lift $x \partial_x$ restores an invertible 1D intertwiner.
- **Failing Twin:** Dropping $7\,\Delta W_h$ breaks integer step invariance, adding drifts $b_0 + b_1$ without multiplying by $a_1$ breaks clock composition, and omitting $x \partial_x$ forces $J = 0$.

---

## 5. Dispersive Splits, Schur Memory & Lyapunov Skew Circulation

1. **Exact Dispersive Jet & Dual-Band Plasma Degeneracy:**
   - Given dispersion relation $\phi(\omega) = T_0 \omega + k / \omega$ ($\omega$ angular frequency, $k$ dispersive constant), `RationalJet` algebraic jet arithmetic at $\omega_0 = 2$ extracts phase delay $\tau_p = \phi/\omega = T_0 + k/\omega^2$ and group delay $\tau_g = d\phi/d\omega = T_0 - k/\omega^2$ directly ($\frac{1}{2}(\tau_p - \tau_g) = k / \omega^2$ vanishes iff $k = 0$). Two-band column counts $(N_1, N_2) \in \{(5, 7), (8, 4)\}$ match single-pass sums ($N_1 + N_2 = 12$) until a second frequency pass ($2 N_1 + N_2 \in \{17, 20\}$) breaks degeneracy.
2. **Schur Elimination Memory & Forward Lyapunov Circulation:**
   - Static Schur reduction aliases distinct stiffness blocks $K = \bigl(\begin{smallmatrix} a & C_{\mathrm{cpl}} \\ C_{\mathrm{cpl}}^T & E_{\mathrm{int}} \end{smallmatrix}\bigr)$:
     $$K_2 = \begin{pmatrix}3 & -1\\ -1 & 2\end{pmatrix}, \qquad K_8 = \begin{pmatrix}9/2 & -4\\ -4 & 8\end{pmatrix}$$
     share identical effective stiffness $S = a - C_{\mathrm{cpl}} E_{\mathrm{int}}^{-1} C_{\mathrm{cpl}}^T = 5/2$ yet hold unequal interior modes (`2` vs. `8`) and unequal zero-lag memory $M(0) = C_{\mathrm{cpl}} E_{\mathrm{int}}^{-1} C_{\mathrm{cpl}}^T \in \{1/2, 2\}$. In driven linear system $A = \bigl(\begin{smallmatrix} -2 & 1 \\ -3 & -2 \end{smallmatrix}\bigr)$ with isotropic noise $Q = 4 I$, solving Lyapunov balance $A C_{\mathrm{cov}} + C_{\mathrm{cov}} A^T = -Q$ gives stationary covariance $C_{\mathrm{cov}} = \frac{1}{7}\bigl(\begin{smallmatrix} 6 & -2 \\ -2 & 10 \end{smallmatrix}\bigr)$ ($\det C_{\mathrm{cov}} = 8/7 > 0$) and extracts nonzero probability circulation $J = \frac{1}{2}(A C_{\mathrm{cov}} - (A C_{\mathrm{cov}})^T) = \bigl(\begin{smallmatrix} 0 & 2 \\ -2 & 0 \end{smallmatrix}\bigr)$, whereas detailed-balance $A_{\mathrm{eq}} = -2 I$ drives $J_{\mathrm{eq}} = 0$.

- **Reason:** Eliminating interior modes replaces instantaneous dimension with retarded memory kernel $M(t)$, and separating symmetric dissipation $-Q/2$ from antisymmetric $A C_{\mathrm{cov}}$ exposes circulating currents ([`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md); see [`Continuum Transfer`](continuum_transfer_and_operational_routing.md) §2).
- **Space Bridged:** Bridges phase vs. group dispersive jets, static Schur stiffness aliasing ($K_2$ vs. $K_8$), and non-equilibrium Lyapunov probability circulation $J$ erased by equilibrium dissipation balance.
- **Failing Twin:** Equating dynamics from shared static Schur complement $S = 5/2$ conflates $K_2$ with $K_8$, and dropping skew $J$ collapses driven non-equilibrium steady states onto equilibrium.

---

## 6. Denominator-Retaining Quotients & 42-Cell $(7, 10)$ Step Descent

1. **Denominator-Retaining Moment Hierarchy:** Across dyadic moment pairs $(T_{0,2m}, J_{0,2m}) = (1, 1/2^m)$ ($m = 1, \dots, 8$, terminal $J_{0,16} = 1/256$), normalized ratio $T_{0,2m}$ remains constant at `1` while exterior current halves per step, closing flux conservation $\Delta G_i + M_i = J$ (`G_i` gradient potential flux, `M_i` local memory increment, `J` conserved boundary current).
2. **Exact 42-Cell $(7, 10)$ Quotient-Transition Descent:**
   - Across all `42` ordered distinct mod-7 pairs $(u, v) \in \{0,\dots,6\}^2$ ($u \neq v$), write $10 u = 7 q_u + r_u$ and $10 v = 7 q_v + r_v$ ($0 \le r_u, r_v < 7$), with strictly local coordinate roles: height sum $T = q_u + q_v$, height difference $D = q_v - q_u$, remainder sum $S = r_u + r_v$, remainder difference $V = r_v - r_u$, and map $(u, v) \mapsto (r_u, r_v)$. Height sum $T$ (as well as $(T, S)$ or $(T, V)$) fails deterministic prediction at collisions $T \in \{5, 6, 7, 12\}$, whereas ordered $(T, D)$ recovers **`42/42`** deterministic transitions; on the 21-fiber symmetry $(T, |D|)$, amputating one half-fiber `(1, 2)` breaks closure while removing complete fiber `{(1, 2), (2, 1)}` preserves exact descent on the complement.

- **Reason:** Since $10 > 7$, $(q_u, q_v)$ plus $(r_u, r_v)$ determine $(u, v)$ bijectively, whereas symmetric $T = q_u + q_v$ drops the signed orientation difference $D = q_v - q_u$ needed to separate $(T, |D|)$ twin pairs ([`Relational Whole`](../axioms/relational_whole.md), [`Discrete Incidence`](../axioms/discrete_incidence.md); see [`Residual Transport`](residual_transport_and_compactification_walls.md)).
- **Space Bridged:** Bridges denominator-retaining flux hierarchies $(T_{0,2m}, J_{0,2m})$ and the 42-cell $(7, 10)$ quotient descent where signed height difference $D = q_v - q_u$ restores determinism lost under symmetric $T$.
- **Failing Twin:** Collapsing moments to $T_{0, 2m} = 1$ without $J_{0, 2m} = 1/2^m$, predicting steps from $T$ (or $(T, S), (T, V)$) at $T \in \{5, 6, 7, 12\}$, or dropping one member of fiber `{(1, 2), (2, 1)}` breaks deterministic quotient closure.
