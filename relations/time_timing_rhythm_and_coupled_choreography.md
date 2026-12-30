# Time, Timing, Rhythm, Epochs & Coupled Choreography

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Relational Whole`](../axioms/relational_whole.md) · [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) · [`Sectioned Folds`](../axioms/sectioned_quotient_folds.md) · [`Toric Interworking`](../axioms/toric_phase_interworking.md) · [`Information & Causation`](../axioms/information_and_causal_intervention.md) · Terminology: [Temporal & Registration Grammar](../terminology/GLOSSARY.md) (`TR57`–`TR98`, `TR140`–`TR180`) · Cross-Links: [Finite Geometry](finite_geometry_and_cyclic_transfers.md) · [Codes & Trace Algebra](codes_trace_algebra_and_combinatorics.md) · [Continuum Transfer](continuum_transfer_and_operational_routing.md) · [Spectral Boundary](spectral_boundary_and_physical_responses.md) · [Residual Transport](residual_transport_and_compactification_walls.md) · Companion Engine: `TemporalRhythmAndChoreographyEngine`, `HFieldAndTransportEngine` (`--audit-timing-rhythm`, `--audit-hfield-transport`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

A point visits $0,3,-1,0$ at clock readings $10,17,25,31$. It travels eight units, ends where it started and takes 21 clock units to do so. Remove the clock readings. The displacements still determine the distance traveled. What would supply the time?

## 1. Non-Newtonian Contact Origin & Splitting Time and Duration Roles

An oriented contact specifies which way to compare its ends. Several contacts can form a cycle. To put them on a common time axis needs additional information. The [terminology table](../terminology/OBJECT_TYPES.tsv) distinguishes a situated occurrence, a contact, a paired difference, a timing registration and a coordinate chart. The same event can participate in several roles.

* **Coordinate and path.** With light speed one, a straight future-directed causal segment has proper time $\sqrt{\Delta t^2-\Delta x^2}$. From $(0,0)$ to $(5,4)$ the straight path gives 3. Passing through $(3,2)$ gives $\sqrt5+0$. Compare at the same endpoints and add proper times, not squared intervals. From $(0,0)$ through $(5,4)$ to $(10,0)$ the two times sum to 6 against 10 on the direct path.
* **Change and direction.** A Lyapunov value falling from 4 to 1 to 0 distinguishes the given direction. It need not identify the state. A semigroup with $S(a+b)=S(a)S(b)$ for $a,b\ge0$ specifies forward composition and need not supply a reverse. A translation group restricted to positive times still has an inverse on the larger domain.
* **Registration.** For actual times $a_k$ and reference times $e_k$, put $r_k=a_k-e_k$. Shifting both by the same constant preserves $r_k$. Moving the pin from $i$ to $j$ adds $r_i-r_j$ to every pinned reading. The comparison between the two pins is $(a_j-a_i)-(e_j-e_i)$. The same coordinate difference can therefore represent different registration changes.
* **Rhythm.** For integers $1\le b<m$, mark each increase in $\lfloor bh/m\rfloor$ from $h=1$ through $m$. Mark $j$ occurs at $\lceil jm/b\rceil$. Successive gaps starting at zero have lengths $\lfloor m/b\rfloor$ and possibly one more. Exactly $m\bmod b$ gaps have the greater length. Coprimality is unnecessary. For five marks in eight ticks the gaps are $2,2,1,2,1$. Doubling the tempo halves the seconds and preserves every gap ratio.

- **Reason:** Coordinate increments telescope, while adding absolute increments retains reversals. On a periodic scale even the total displacement can disappear. Positions 2 and $2+2m$ agree modulo $m$. On a six-step cycle a parity observation returns every two steps.
- **Space Bridged:** [Axioms on intervals](../axioms/partial_offset_continuum.md) and [the clock comparison](https://github.com/TheCosmicPattern/exact-residuals/blob/main/docs/PROOFS_AND_PLAYBOOKS.md) keep the reference distinct from the differences.
- **Failing Twin:** At $b=1$ a single gap has no ratio with another gap. At $m=8,b=4$ a meter stride of four gives two marks per bar. Equal numerals for stride and beat count leave their uses different. Both are valid inputs to `--audit-timing-rhythm`.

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

These examples compare a return that has yet to occur, an observation repeated at another place, a date and a moving reference. Only the first comes with a waiting time.

1. **Observation-Return Epoch (`OBSERVATION_RETURN_EPOCH`):** Bounded-horizon observation returns typed lower bound $\mathrm{AtLeast}(20)$ prior to closure (never conflated with exact `0` or completed `20`).
2. **Nullspace fold (`NULLSPACE_FOLD_EPOCH`).** Zero and the seven single-bit words have all eight syndromes. Every ninth word therefore repeats a syndrome. Appending 7 gives a new word with the syndrome of zero. Of 128 choices, 120 can be distinguished by the full word. The other eight repeat a word already present. In those cases even all the bits leave the occurrence unidentified.
3. **Snapshot (`CAPTURE_SNAPSHOT_EPOCH`).** At day 2,460,000 the next larger binary64 number is $2^{-31}$ days away. The integer day is represented exactly. Both one microsecond and half a nanosecond are below half this spacing. Store the day and an independent rational fraction to retain either change. The epoch test checks the former and the clock comparison the latter.
4. **Moving-Frame Epoch (`MOVING_FRAME_EPOCH`):** Mass shift $(1,0,0,0) \mapsto (0, 1/2, 1/2, 0)$ over stationary coordinates $(0, 1, 2, 3)$ yields zero coordinate displacement ($\Delta x = 0$) yet displaces barycenter by exact weight derivative $\Delta \bar{x} = \sum x_i \Delta w_i = 3/2$.

- **Reason:** Three syndrome bits partition $\mathbb{F}_2^7$ into eight cosets completely, forbidding a disjoint ninth syndrome class, while barycenter transport under stationary anchors moves purely via weight transfers $\Delta w_i$ ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md)).
- **Space Bridged:** A reported lower bound, a repeated syndrome, a date and a change of weights refer to different observations even when reported at the same contact.
- **Failing Twin:** Substituting zero for the pending return asserts an event. Computing only $\sum_i w_i\Delta x_i$ for fixed positions misses the displacement $3/2$ from the changing weights.

---

## 4. Centered Pin Conservation, Moving-Base Cocycles & Graded Dilations

1. **Centered Modulo-7 Pin Conservation & Coprime Voice Cycles:**
   - Write $n-h=x_h+7W_h$ with $-3\le x_h\le3$. Advancing the pin $h$ by $s$ (equivalently replacing $n$ by $n-s$) gives $s+\Delta x_h+7\Delta W_h=0$. The program tests $21^2\cdot25=11025$ triples in $[-10,10]^2\times[-12,12]$. Conjugation preserves complex multiplication and reverses oriented area. Simultaneously advancing two phases by one step visits all 30 pairs in $C_5\times C_6$. In $C_4\times C_6$ it visits only 12 of 24, since the parity difference never changes.
2. **Multi-Step Moving-Base Fredholm Cancellations:**
   - Composing frame updates $L_1 = \bigl(\begin{smallmatrix} 1 & 0 \\ 1 & 1 \end{smallmatrix}\bigr)$ and $L_2 = \bigl(\begin{smallmatrix} 1 & 0 \\ -1/2 & 1/2 \end{smallmatrix}\bigr)$ gives return $M_b = L_2 L_1 = \mathrm{diag}(1, 1/2)$ and singular operator $A_b = I - M_b = \mathrm{diag}(0, 1/2)$ ($\ker A_b = \mathrm{span}(h)$, $h = (1, 0)^T$). Individually nonzero step errors $\varepsilon_1 = (1, 0)^T$ and $\varepsilon_2 = (-1, 1/2)^T$ cancel identically at period completion ($J_b = L_2 \varepsilon_1 + \varepsilon_2 = 0$), spawning a 1D family $k_1 + t h$ ($t \in \mathbb{Q}$) while blocking incompatible target $(1, 0)^T \notin \mathrm{im}(A_b)$ and counting pigeonholes $|B| > |K|$ between codomain $B$ and source $K$.
3. **Graded Polynomial Dilation Obstruction & Scale-Clock Cocycle Lift:**
   - Composing $x\mapsto a_0x+b_0$ with $y\mapsto a_1y+b_1$ gives intercept $a_1 b_0+b_1$. Simple addition works exactly when $(a_1-1)b_0=0$. On $\mathbb Q[x]_{\le5}$, dilation by 2 has six distinct eigenvalues, so a commuting $J$ must be diagonal in the monomial basis. Requiring $\partial_x^2J=J\partial_x$ then forces $J=0$ by comparing degrees. For $A=\partial_x(x\partial_x)$ the equation $AJ=J\partial_x$ becomes $k^2J_{kk}=kJ_{k-1,k-1}$ at $k=1,\ldots,5$. Take $J_{00}=1$ and obtain $J_{kk}=1/k!$, determinant $1/34560$. These solutions commute with every dilation.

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
   - Each has one interior coordinate with rate $d$ (2 or 8). Both have $S=a-c^2/d=5/2$ and $-c/d=1/2$, writing $c$ for the off-diagonal entry. For a centered Gaussian with precision $K$ the conditional mean is $-cx/d$ and variance $1/d$. The means agree and the variances differ.

<a id="memory"></a>

**Which history do we integrate?** Give both coordinates unit mobility. Write $\dot x=-ax-cy$ and $\dot y=-cx-dy$, with $d>0$. For $(L*x)(t)=\int_0^t L(t-s)x(s)\,ds$, eliminating $y$ gives

$$\dot x=-ax-ce^{-dt}y_0+(L*x)(t),\qquad L(t)=c^2e^{-dt}.$$

Put $M(t)=c^2e^{-dt}/d$. Then $L=-M'$. Integration by parts gives the same evolution in terms of past velocities,

$$\dot x=-Sx-ce^{-dt}\left(y_0+\frac cd x_0\right)-(M*\dot x)(t).$$

For $K_2,K_8$, the **position** coefficients $L(0)$ are 1 and 16. The **velocity** coefficients $M(0)$ are $1/2$ and 2. These are also the integrals of $L$. Interchanging the kernels changes the prediction. Even at $t=0$, dropping the new initial term works only if $c=0$ or $y_0=-cx_0/d$.

The two static answers $S$ and $r=-c/d$ leave every $d>0$ possible. Take $c=-rd$ and $a=S+r^2d$. If $r$ is nonzero, $M(0)=r^2d$ recovers the rate. If $r=0$, neither history contains the rate. Even a nonzero $r$ needs a dynamical assumption. Multiplying the interior equation by a positive mobility factor on the right changes the decay rate by that factor and preserves $M(0)$. [Compare the two examples](../shipping_pack/F1_16_LIES.md) and [replay the calculation](../pure_relations/timing_rhythm_and_differentials.py).

**What can stationary covariance hide?** In the driven system $A=\bigl(\begin{smallmatrix}-2&1\\-3&-2\end{smallmatrix}\bigr)$ with isotropic noise $Q=4I$, solving $AC_{\rm cov}+C_{\rm cov}A^\top=-Q$ gives $C_{\rm cov}=\tfrac17\bigl(\begin{smallmatrix}6&-2\\-2&10\end{smallmatrix}\bigr)$, determinant $8/7$. The skew part $J$ of $AC_{\rm cov}$ has upper off-diagonal 2. Keeping this same covariance and noise, $A'=-QC_{\rm cov}^{-1}/2$ instead gives zero circulation. The simpler equilibrium $A_{\rm eq}=-2I$ also has zero circulation, at covariance $I$.

- **Reason:** The symmetric part of $AC_{\rm cov}$ fixes dissipation while its skew part can change. The Schur calculation likewise needs the equation of motion to specify the kernel. See [Face III](../axioms/partial_offset_continuum.md) and [Continuum Transfer](continuum_transfer_and_operational_routing.md).
- **Space Bridged:** Bridges phase vs. group dispersive jets, static Schur stiffness aliasing ($K_2$ vs. $K_8$), and non-equilibrium Lyapunov probability circulation $J$ erased by equilibrium dissipation balance.
- **Failing Twin:** Equating dynamics from shared static Schur complement $S = 5/2$ conflates $K_2$ with $K_8$, and dropping skew $J$ collapses driven non-equilibrium steady states onto equilibrium.

---

## 6. Denominator-Retaining Quotients & 42-Cell $(7, 10)$ Step Descent

1. **Denominator-Retaining Moment Hierarchy:** Across dyadic moment pairs $(T_{0,2m}, J_{0,2m}) = (1, 1/2^m)$ ($m = 1, \dots, 8$, terminal $J_{0,16} = 1/256$), normalized ratio $T_{0,2m}$ remains constant at `1` while exterior current halves per step, closing flux conservation $\Delta G_i + M_i = J$ (`G_i` gradient potential flux, `M_i` local memory increment, `J` conserved boundary current).
2. **Exact 42-Cell $(7, 10)$ Quotient-Transition Descent:**
   - Write $10u=7q_u+r_u$ and likewise for $v$, on all 42 ordered distinct pairs from 0 through 6. Advance to $(r_u,r_v)$. Can the current report predict its own next value? Put $T=q_u+q_v$, $D=q_v-q_u$, $S=r_u+r_v$ and $V=r_v-r_u$.

| Report | Present readings with more than one successor |
|---|---|
| $T$ | 5, 6, 7, 12 |
| $(T,S)$ | $(5,5),(6,8),(12,6)$ |
| $(T,V)$ | $(7,-1),(7,1)$ |
| $(T,D)$ | None |
| $(T,\lvert D\rvert)$ | None, if every transition remains available |

- **Reason:** Recover $q_u=(T-D)/2$ and $q_v=(T+D)/2$. Since $10>7$, these quotients alone determine the ordered inputs. Retaining only the absolute difference identifies the two orders, and the step commutes with exchange. The [executable comparison](../pure_relations/timing_rhythm_and_differentials.py) groups the successors of each present reading.
- **Space Bridged:** Descent to a quotient means the step is well-defined there. It need not decrease a numerical value. From $(1,2)$ the sums run $3,12,7,15,6,11$ and repeat. From $(1,6)$ to $(3,4)$ the sum stays 9 while $D$ falls from 7 to 1.
- **Failing Twin:** Withhold the outgoing step from $(1,2)$ alone. The absolute report cannot even determine whether a step is available. Withhold both orders and the partial rule is well-defined again. [Compare the original division](https://github.com/TheCosmicPattern/dossiers/blob/main/Q/Q_DOSSIER.md).
