# Face IV — Residual Closure, Path Independence & Eighteen Structural Laws

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V0, V4)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Given incomplete partial solvers, non-commuting operators, hidden feedback loops, or lossy transitions, this face **composes partial routes into exact global inverses**, derives **spectral selectors (including nilpotent blocks) purely by annihilating competing blocks**, certifies **when hidden states yield unique outputs**, and flags **eighteen exact algebraic failure mechanisms** before they corrupt downstream reasoning.
>
> **Misunderstanding Addressed**: Connecting situated occurrences (`V0`, implicit local domain $K$) to residual closure and duality (`V4`), this edge refutes obstruction and feedback illusions (`M05`, `M12`, `M13`): that non-splitting cohomology invalidates Gram positivity (Pauli $XZ = -ZX$ keeps $I_4 \succ 0$), that zero fundamental cycle curl prevents per-edge bias (`beta = (0, 10, 0, 0)` on $K_4$), that commuting diagonal blocks eliminate order excursions (`PBQAP - PAQBP != 0`), and that non-unique hidden state blocks unique output (`B ker(I - D) = 0`).

---

## 1. Primitive Axioms

- **Axiom IV.1 (Returned Defect Operator of a Partial Route):** Every linear partial route $Q_j : Y \to X$ for a linear map $L : X \to Y$ pairs inseparably with its exact returned defect operator $E_j = I_Y - L Q_j$.
- **Axiom IV.2 (Two Disjoint Opposition Planes):** Every incidence relation $I \subseteq X \times Y$ induces two distinct planes:
  - **Descriptor plane (exterior exclusion):** $\mathrm{Excl}(A) = \{y \in Y : \forall a \in A,\; I(a, y) = 0\}$;
  - **Capability plane (interior alias):** $\mathrm{Alias}(B) = \{x \in X : \forall b \in B,\; I(x, b) = 0\}$.
- **Axiom IV.3 (Bidirectional Asymmetric Delta):** Comparing obligations $P$ against claims $A$ keeps ordered pair $\Delta(P, A) = (P \setminus A,\; A \setminus P)$; swapping $P \leftrightarrow A$ reverses components.
- **Axiom IV.4 (Typed Transition Network, Incidence Descent & Perturbational Sensitivity):** Every transition $F_e : X_u \to X_v$ declares retained vs. dropped data. Passing proved incidence $E_B \subseteq X_B^2$ through view $g : X_B \to Y_C$ yields $E_g = \{(g(x), g(x')) : (x, x') \in E_B\}$ and exact false-join residual $J_g = (g \times g)^{-1}(E_g) \setminus E_B$; neutralizing site $s$ via perturbation $\delta_s$ yields sensitivity $\Delta_s(x) = R(x \oplus \delta_s) - R(x)$.

---

## 2. Universal Laws (Derived With Reasons)

1. **Sequential Residual-Product Closure & Persistence-Under-Repair Trichotomy:**
   - Ordered partial solver $Q^{[1]} = Q_1$, $Q^{[k]} = Q_1 + Q_2 E_1 + \dots + Q_k E_{k-1}\cdots E_1$ satisfies $I_Y - L Q^{[k]} = E_k \cdots E_1 =: P$, closing identically across immediate ($P = 0$), nilpotent ($P^m = 0 \implies \hat{Q} = Q^{[k]}(I + \dots + P^{m-1})$), and contractive ($I - P$ invertible $\implies \hat{Q} = Q^{[k]}(I - P)^{-1}$) stages; open-cover local right inverses glue via partitions of unity $\sum_a \phi_a \hat{Q}_a$ when $L$ commutes with the scalar partition multipliers and local lifts extend on their supported patches (e.g. bundle maps). For differential $L$, the commutator terms must be paid.
   - Obstructions partition strictly by tested requirement into `REPAIRABLE` (coboundary $\delta h$ removed by section shift $s \mapsto s + h$), `DISPLACEABLE` (nonzero $H^2$ extension class still compatible with positive Gram matrices, e.g., Pauli $XZ = -ZX$ with Gram $I_4 \succ 0$), and `INCOMPATIBLE` (Sylvester-invariant negative inertia $n_-(H) > 0$ blocking PSD constraints; [Universal Transition Connections](../relations/universal_transition_connections_and_relative_offsets.md) §2). *(Reason: induction on $I - L(Q^{[k-1]} + Q_k P_{k-1}) = (I - L Q_k) P_{k-1}$ gives the product formula, while group homomorphic splitting and Gram positivity test inequivalent structures.)*

2. **Rest-Annihilation Spectral Selectors, Discrete Spectral Inertia, Complementary Excursions & Hidden Feedback:**
   - *Rest-derived selectors:* Primary projector $P_i = p_i(T)$ annihilates all peer spectral blocks ($p_i(t) \equiv \delta_{ij} \pmod{(t - \lambda_j)^{m_j}}$), yielding $T = \sum_i (\lambda_i P_i + N_i)$ ($N_i = (T - \lambda_i I)P_i$, $N_i^{m_i} = 0$) and, on a differentiable family with distinct semisimple eigenvalues, moving selector $\dot{P}_i = \sum_{j \neq i} (P_j \dot{T} P_i + P_i \dot{T} P_j)/(\lambda_i - \lambda_j)$.
   - *Complete discrete spectral inertia & Laguerre–Hankel transport:* For conjugation-symmetric atomic measures accumulating only at `0`, $\sup_N n_-(H_N) = \#\{\text{negative real atoms}\} + \#\{\text{nonreal conjugate pairs}\}$; odd shift $s \mapsto s + 1$ separates negative weights from negative coordinates; zero-boundary cross-coupling $C$ touching $\ker H_k$ forces indefiniteness ($H_1 = [0], H_1^{(z^2)} = [11], C = [3] \implies \det H_2 = -9 < 0$); and Laguerre levels $L_m(P)(x)/P(x)^2 = e_m((x - r_k)^{-2})$ can stay positive through $m^*(k) \sim k - \sqrt{k}/2$ while $H_2$ catches every $P_k(x) = x^k(x^2 + 1)$ at fixed size `2` ([Universal Transition Connections](../relations/universal_transition_connections_and_relative_offsets.md) §4).
   - *Complementary excursions & hidden-feedback output uniqueness:* For projector $P$ and $Q = I - P$, $P(BA - AB)P = [PBP, PAP] + PBQAP - PAQBP$ preserves nonzero order excursions through $Q$ even when diagonal blocks commute; memory integrates as $\int_0^t L_{PQ} e^{(t-s)L_{QQ}} L_{QP} p(s)\,ds$. Under $y = Cx + Dy$, $o = Ax + By$ ($K = I - D$), **exactly one output exists iff $Cx\in\mathrm{im}K$ and $B\ker K=0$**, with hidden states $y_0+\ker K$ when feasible, while skew energy splitting keeps $v = 0$, $v$-deletion, and $v$-relaxation strictly distinct. *(Reason: differentiating $P_i^2 = P_i$ annihilates diagonal projections $P_i \dot{P}_i P_i = 0$, while $y_0 + \ker K$ shifts output strictly by $B \ker K$.)*

3. **Path Independence, Directed Arborescence Scope, Incidence Descent & Descended Rhythms:**
   - On non-invertible directed graphs, spanning arborescences certify equality only on **attained root images** (undirected cycle-basis tests demand invertibility); invertible networks close iff all fundamental cycles close. Lifting involutions to symmetric sections requires fixed-point lifts ($p(E[2]) = Q[2]$). Incidence $E_B$ descends losslessly through $g$ iff $J_g = \varnothing$, while a step $S$ failing 1-step descent can descend deterministically at higher iterate $S^k$. *(Reason: $(g \times g)^{-1}(E_g) = E_B$ rules out cross-fiber collision.)*

4. **Schedule-Free Monotonic Fixed-Point Closure:**
   - Least closure $\mathrm{Cl}(S) = \bigcap\{Z : S \subseteq Z,\, M_i(Z) \subseteq Z\;\forall i\}$ across monotonic rules $\{M_i\}$ is independent of execution schedule; on a finite carrier, fair inflationary iteration $Z\mapsto Z\cup M_i(Z)$ over finitely many monotone rules stabilizes at this same least closure. Monotonicity keeps every iterate inside every closed superset, and fairness forces the stabilized set to be closed. Infinite carriers may not terminate: $M(Z)=\{n+1:n\in Z\}$ from $\{0\}$ gives successively larger finite initial segments.

5. **Opposition Lock (`Excl / Alias`), `+2` Motion Commutator & Open $m$-Way Disruption:**
   - Galois operators obey $\mathrm{Excl} \circ \mathrm{Alias} \circ \mathrm{Excl} = \mathrm{Excl}$ and $\mathrm{Alias} \circ \mathrm{Excl} \circ \mathrm{Alias} = \mathrm{Alias}$; on $\mathbb{Z}/2^w\mathbb{Z}$, exterior flip $\mathrm{Comp}(x) = -1 - x$ and negation $\mathrm{Neg}(x) = -x$ satisfy $\mathrm{Neg}(\mathrm{Comp}(x)) - \mathrm{Comp}(\mathrm{Neg}(x)) \equiv +2 \pmod{2^w}$; every obstructed comparison spawns a 3rd disruption coordinate $D$ continuing openly ($m = 3, 4, 5, \dots$). *(Reason: $-(-1 - x) - (-1 + x) = +2$ identically.)*

6. **Non-Vacuous Predicate Partition, Finite-Quotient Closure, Pairing Conservation & Site Sensitivity:**
   - Predicate $P : \mathcal{D} \to \{\mathrm{T}, \mathrm{F}\}$ carries nontrivial separation iff both $P^{-1}(\mathrm{T})$ and $P^{-1}(\mathrm{F})$ are nonempty; finite testing closes universal $g$ on infinite $K$ iff a bound-free proof first builds finite quotient $q : K \twoheadrightarrow I$ with $D(q; g) = \varnothing$; conservation laws hold by exact algebraic identity or involution cancellation; and $\Delta_s(x) = R(x \oplus \delta_s) - R(x)$ classifies sites as `ABSORBED`, `DISPLACED`, `REFUSED`, or `NO-NEUTRALIZER`. *(Reason: singleton image $P$ induces $\mathrm{Eq}(P) = \mathcal{D}^2$, separating zero pairs.)*

7. **Orthogonal Cut–Cycle Edge Split, Singular Block Guard, Graph Eigenprojectors & 3-Port Loop:**
   - Graph coboundary $(Dp)_{ij} = p_j - p_i$ splits flows orthogonally via $f = D\hat{p} + c$ ($c \in \ker D^*$), giving $K_6$ dimensions `5 + 10 = 15`. For block matrix $M$ with interior block $M_{JJ}$, invertible $M_{JJ}$ yields isomorphism $\ker(M / M_{JJ}) \xrightarrow{\sim} \ker(M)$ ($M / M_{JJ} = M_{II} - M_{IJ} M_{JJ}^{-1} M_{JI}$); when $M_{JJ}$ is singular, closure requires **both** column-space membership $M_{JI} u_I \in \mathrm{im}(M_{JJ})$ and explicit retention of $\ker(M_{JJ}) \cap \ker(M_{IJ})$.
   - On the Petersen graph (the 10-vertex Kneser graph $K(5, 2)$, satisfying $A^2 + A - 2I_{10} = J_{10}$), rest annihilation yields rational idempotents $I_{10} = E_0 + E_1 + E_2$ (`rank 1 + 5 + 4`), while complex 3-port coherence $\Gamma_{ij}\Gamma_{jk} - \Gamma_{jj}\Gamma_{ik} = 0$ catches rank-2 thermal mixing missed by $|\Gamma_{ij}|^2 \le \Gamma_{ii}\Gamma_{jj}$ ([Spectral Boundary](../relations/spectral_boundary_and_physical_responses.md) §6). *(Reason: $\mathrm{im}(D)^\perp = \ker(D^*)$ and range+null guard preserves singular interior modes.)*

8. **Unified Carry-Cocycle Convergence Principle:**
   - Across all fifteen $K_6$ faces, lift shifts ($\kappa_s$), frame carries ($\kappa_T$), tree reassociation ($R_h(T) - R_h(T')$), Hamming leader 2-cocycles ($\kappa(s, t)$), integral torsion ($(M v)/p$), radix area cocycles ($\mathcal{A}_{\delta q}$), origin-free $\Xi_m$, atlas handoffs ($\tau_{\gamma\beta}\tau_{\beta\alpha} = \tau_{\gamma\alpha}$), and complementary excursions ($PBQAP - PAQBP$) manifest one universal structure: **residual-preserving quotient-and-section closure without privileged substrate**.

9. **Chain Homology ($\partial^2 = 0$), Stage Defect Transport (`Flex -> Pressure -> Flux`) & Persistent Pairing:**
   - Chain complex $0 \to C_2 \xrightarrow{\partial_2} C_1 \xrightarrow{\partial_1} C_0 \to 0$ ($\partial_1\partial_2 = 0$) preserves alternating rank $\sum (-1)^k \dim C_k = \sum (-1)^k \beta_k^{\mathrm{hom}}$ and pairs birth–death filtration simplices via $|\mathrm{Essential}| + 2\,|\mathrm{Paired}| = |\mathrm{Total\ Simplices}|$.
   - Stage discrepancies $R_i = D_i - S_i$ compose non-additively: $D_2 D_1 - S_2 S_1 = R_2 D_1 + S_2 R_1 = D_2 R_1 + R_2 S_1$, separating static **Flex** $\mathsf{H}(R)$, common-source **Pressure** $\Pi_u$, and dynamic **Flux** $P_{uv}^x$. Contractible covers $U \cup V$ whose overlap has $c \ge 2$ pieces birth $c - 1$ global loops ($\beta_1^{\mathrm{hom}}(X) = c - 1$), matching 3D exact sequences $\mathrm{curl}(\mathrm{grad}\,\phi) = 0$ and $\mathrm{div}(\mathrm{curl}\, A) = 0$. *(Reason: rank-nullity telescopes across boundary dimensions, and disconnected overlap pieces link two separate paths between components.)*

10. **Jacobi Bracket, Nilpotent BCH Defect, Tropical Idempotence, Confluence & Flow–Cut Duality:**
    - Commutator brackets obey $[X,[Y,Z]] + [Y,[Z,X]] + [Z,[X,Y]] = 0$, while Heisenberg matrices ($X^3 = Y^3 = 0$) obey exact $\log(e^X e^Y) = X + Y + \frac{1}{2}[X, Y]$ over $\mathbb{Q}$. Min-plus $W_{\min}^*$ closes idempotently iff zero negative cycles exist; max-plus Karp cycle mean $\lambda_{\max}$ certifies via node potential slack $s(u, j) \le 0$; a terminating string-rewriting system is confluent iff all overlap and inclusion critical pairs are joinable; and integral network max flow equals min cut $c(S, \bar{S})$ at residual reachable set $S$. *(Reason: residual augmenting paths halt iff $t \notin S$, saturating every forward edge across $(S, \bar{S})$.)*

---

## 3. Eighteen Structural Obstructions & Safeguard Laws (Families A–E)

### Family A — Blindness, Horizon-Mode Contact & False Joins
1. **Downstream Consensus Blindness & Dual Fixed-Mode Obstruction:** For intake $q$ and downstream $f_i$, $\mathrm{Eq}(q) \subseteq \bigcap_i \mathrm{Eq}(f_i \circ q)$; only intersecting transverse source view $r$ sharpens $\mathrm{Eq}(q)$, and $(I - P) z = y$ requires $\lambda(y) = 0$ for all $\lambda \in \ker(I - P^*)$.
2. **Co-Equal Modes, Scope Calibration & Interworking Horizon Contact:** Operational modes (`16 + 112` vs. `8 x 16`) interwork at bit-puncture horizons; zero on one mode probe marks a mode-scoped horizon rather than source absence, and an out-of-scope residual (such as `[10, 6, 3]` syndrome `13` whose coset leader `4096 >= 1024` exits `10`-bit carrier $K$) serves as an active alignment indicator demanding scope enlargement $K \to K'$ or distance/character modulation ([Universal Transition Connections](../relations/universal_transition_connections_and_relative_offsets.md) §10).
3. **Lossy Incidence False-Join Obstruction:** Passing unsaturated $E_B$ through lossy $g$ creates false edges $J_g = (g \times g)^{-1}(E_g) \setminus E_B$.
4. **Discrepancy as Coordinate:** Nonzero check residuals identify exact residual coordinates rather than dismissible noise.

### Family B — Evaluation Order, Inline Collapse & Conservation Traps
5. **Inline Collapse Curvature Loss:** Thresholding or rounding mid-step erases between-step curvature $\nabla = u - 2v + w$.
6. **Non-Commuting Evaluation-Order Defect (`FIRST -> NEXT`):** Center before scale ($(a - 1)\beta$ bias), read before latch, subtract $K[v,v]$ before $J^{-1}$, fold check before sum.
7. **Premature Coarse-Snap & Position-Fold Erasure:** Early snapping discards interior path invariants, and unordered XOR folds lose seat positions.
8. **Whole-Footprint Absence Pressure & Aggregate Zero-Trap:** Unvisited absence pressure requires a full footprint, and conserved zero sums measure arrangement rather than identity.

### Family C — Complements, Cross-Modulus Coupling & Placement Distortion
9. **Two-Valued Complement Flattening & Complement Conflation:** Replacing exclusion with $1 - f$ leaves $\mathrm{Eq}(1 - f) = \mathrm{Eq}(f)$, and all five complement types remain distinct without explicit bridges.
10. **Independent Per-Modulus Cleave:** Per-prime projections discard cross-prime couplings invisible to individual residue rings.
11. **Loop-Zero Vertex Bias Kernel:** Vertex potential shift $y'_e = y_e + \beta_v - \beta_u$ satisfies $\mathrm{curl}(y') = \mathrm{curl}(y)$, requiring edge bounds $|y_e| \le L_e$ to catch node bias.
12. **Single Flat Placement & Boundary-Wrap Obstruction:** Curved/periodic carriers tear under single flat charts, and endpoint jets miss added turns $k P H(u)$.

### Family D — Reference Anchors, Circularity, Cardinality & Self-Superseding Apertures
13. **Moving-Reference, Concyclic-Tie & Coarse-Grouping Obstruction:** Moving weights leave a $(2N - 2 - 2d)$-dimensional history kernel; three landmarks fail on concyclic circles; transverse groupings reverse majorities.
14. **Circular-Derivation, One-Sided Bound & Exact Cardinality Laws:** $G_{\mathrm{deriv}}$ descendants satisfy $E(t) \subseteq E(d)$ and add zero independence; `AtLeast`/`AtMost` and `VOID` stay outside equating classes; $|D(S; g)|$ and $|N(\Omega)|$ compute combinatorially without full Cartesian expansion.
15. **Zero-Residual Non-Redundancy & Multi-Layer Separation:** $D(\Omega \setminus \{c\}; c) = \varnothing$ yields zero refinement; whether substrate, transport and meaning can be treated separately requires the actual participation relations. Changing a material condition, a rule or an inscription can change admissibility even when an earlier reading stays equal. See [the changing conditions below](#when-the-conditions-participate-in-the-return).
16. **Aperture and retained distinctions:** For readings $q_j:K\to I_j$ with finite image sets, if $|K|>\prod_j|q_j(K)|$ then some distinct native occurrences agree on every reading. A finite collection alone does not imply this: an injective joint reading has no such alias. For a fixed admitted scene adjoining another reading refines its agreement classes; if the observer changes the native conditions, recompute admissibility itself. The non-incidence operator of IV.2 is not automatically this agreement relation. For an example where sharing a physical condition changes existence, not merely the resolution of a report, see [shared thermal conductances](https://github.com/TheCosmicPattern/dossiers/blob/main/PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md#which-occurrences-share-the-full-record).

### Family E — Midpoint Asymmetry & Carrier-Bias / Anti-Topography Safeguards
17. **No Forced Midpoint Symmetrization:** Under $T_q(x) = (3x + q)/2$ (odd $x$) and $x/2$ (even $x$), involution midpoint shift $c$ yields odd/even equivariance defect product $c(q - c)/4$ vanishing **if and only if** $c \in \{0, q\}$ (never at $c = q/2$), and $3\,\mathrm{Comp}(x) + q = \mathrm{Comp}(3x + q) + 2(q - 1)$ holds uniquely at $q = 1$.
18. **Carrier-Bias, Anti-Topography & Dual-Sided Witness Safeguard:** Never treat a radix, bit-weight sum, or imposed metric/smoothing as the underlying pure relation: inspect order uniqueness, exterior exclusion, and dispersed effects *first*, pairing every claim with both passing and failing boundary witnesses.

---

## 4. Canonical Minimal Realizations & Exact Witnesses

1. **Two-Step Linear Projector Closure:** For $He = I_r$, $S = eH$ and $K = I - S$ give $E_2 E_1 = 0$ and $Q^{[2]} = S + K = I$.
2. **Incidence-Descent Witness:** On 6-cycle $S(x) = (x + 1) \bmod 6$ under lossy $g = (0, 1, 0, 2, 0, 3)$, $J_g \neq \varnothing$ blocks $S^1$ while $S^2$ descends cleanly.
3. **Loop-Zero Vertex Bias Witness:** On $K_4$, vertex bias $\beta = (0, 10, 0, 0)$ leaves all `3` fundamental cycle curls identically `0` while breaching all `3` edge caps incident to vertex `1`.
4. **Nilpotent Selector, Excursion Commutator & Hidden Feedback Witnesses:**
   - $T = [[2,1,0],[0,2,0],[0,0,5]]$ decomposes into $2P_2 + 5P_5 + N_2$ via $P_5 = (T - 2I)^2/9, N_2 = (T - 2I)P_2$;
   - Diagonal blocks $P = \mathrm{diag}(1, 0), Q = \mathrm{diag}(0, 1)$ give $[PBP, PAP] = 0$ alongside $PBQAP - PAQBP \neq 0$;
   - Singular $K = [[1,-1],[0,0]]$ ($Cx = (x,0), A = 0$) leaves $y = (x + t, t)$ free yet $B = [1, -1]$ gives $B \ker K = 0$ and unique output $o = x$.

---

### When the conditions participate in the return

A fixed reading partitions its admitted domain into fibres. The calculation must be redone when a condition changes that domain, its transitions or the meaning of a recorded occurrence. The [shared-conductance and heated-support calculations](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-conditions-are-actually-shared) exhibit changes of the physical law. Within this face, the following corrections make the participating conditions explicit and yield constructions beyond the earlier formulas.

**A moving nilpotent block retains more than its eigenvalue.** Let a differentiable finite-dimensional family have differentiable primary projectors for distinct eigenvalues, with constant block dimensions locally. Put $T_i=\lambda_i I+N_i$ on the image of $P_i$, where $N_i^{m_i}=0$. Differentiating $P_i^2=P_i$ makes the two diagonal blocks of $\dot P_i$ zero. Differentiating $TP_i=P_iT$ gives

$$[T,\dot P_i]=[P_i,\dot T].$$

For each $j\ne i$ put $\delta=\lambda_i-\lambda_j$. The block $X=P_j\dot P_iP_i$ obeys $\delta X-N_jX+XN_i=P_j\dot TP_i$. The other block $Y=P_i\dot P_iP_j$ obeys $\delta Y+N_iY-YN_j=P_i\dot TP_j$. Both are recovered by the same finite inverse. For nilpotents $A^m=B^n=0$, the equation $\delta Z+AZ-ZB=C$ has the unique solution

$$Z=\sum_{k=0}^{m+n-2}\frac{\mathcal D^k(C)}{\delta^{k+1}},\qquad \mathcal D(Z)=ZB-AZ.$$

Left and right multiplication commute. Every term in the binomial expansion of $\mathcal D^{m+n-1}$ contains either $A^m$ or $B^n$, so it vanishes. Multiplying the finite series by $\delta I-\mathcal D$ telescopes to the identity. Use $(A,B)=(-N_j,-N_i)$ for $X$, and $(A,B)=(N_i,N_j)$ for $Y$. Sum these blocks over $j$ to recover $\dot P_i$. This inverse is also supplied by Law 1 in this face. On the space of blocks take $L=\delta I-\mathcal D$ and the partial solver $Q=\delta^{-1}I$. Its returned defect is $E=I-LQ=\mathcal D/\delta$. Nilpotence makes the repaired solver $Q(I+E+\cdots+E^{m+n-2})$ exact. Thus the residual-product construction determines the missing moving-projector terms. The semisimple formula is the zeroth term when every nilpotent part vanishes. Eigenvalue collisions require a separate cluster analysis.

For a concrete moving family let $T_0$ have rows $(0,1,0),(0,0,0),(0,0,1)$, $P_0=\mathrm{diag}(1,1,0)$ and $K=E_{31}$. Conjugate both by $I+tK$, whose inverse is $I-tK$. At zero, $\dot T=E_{32}-E_{31}$ and $\dot P=E_{31}$. Using only the eigenvalue gap incorrectly gives $E_{31}-E_{32}$. The next nilpotent term restores $E_{32}$. The static selector, the moving decomposition and its derivative now retain the same internal block. This also returns to the [evolving-reading defect](#recompute-rival-explanations-before-closing-their-ambiguity), where the derivative of the reading participates in the evolution.

**Joinable immediate choices can conceal incompatible later endpoints.** Take the rules $a\to b,c$, $b\to a,d$, $c\to a,e$, with $d,e$ terminal. Every immediate fork joins. The fork at $a$ joins through $a$ again, the fork at $b$ joins at $d$, and the fork at $c$ joins at $e$. Yet $a$ reaches both distinct terminal states. Termination prevents this circular use of a joining witness. For a terminating relation, well-founded induction on the common ancestor proves confluence from local confluence. Join the first steps locally, then apply the induction hypotheses below those steps to join their later descendants through the local join. For string rewriting, disjoint redexes commute and every overlapping or included redex is a critical-pair case. This gives the terminating criterion recorded in [the theorem atlas](../atlas/THEOREM_ATLAS.md). The [grounded-proof criterion](#when-local-proofs-return-to-their-own-premises) explains the same need to retain dependencies when a witness is reused. It does not identify rewriting with proof inference.

**An invariant output still needs a realization.** The feedback equation $Ky=Cx$ has no output at an input with $Cx\notin\mathrm{im}K$. When feasible its outputs form $Ax+By_0+B\ker K$, so exactly one exists precisely when $B\ker K=0$. For $K=0$, $B=0$ and $Cx=1$, the kernel test holds but there is no solution. This is the same existence requirement retained in [joint target determination](#which-joint-relations-determine-a-target). Additional restrictions on hidden states replace the whole kernel by differences of the actual feasible solutions.

Run the three exact regressions through `python3 -B verification/probes.py`. They test the nilpotent inverse against its defining equation on matrix-unit inputs for block sizes one through four, retain the explicit moving-family counterexample, compare local and global reachability in the five-state rewriting example, and enumerate every two-dimensional feedback matrix, output row and right side over the binary field. The finite checks accompany the arguments above.

### Source arity and retained return

A small reading is not necessarily a small relation. Let the admissible scene be $R\subseteq\prod_{i=1}^n X_i$, with retained reading $h:R\to Y$ and proposed target $t:R\to Z$. The target is reconstructible from the reading exactly when $\mathrm{Eq}(h)\subseteq\mathrm{Eq}(t)$: every pair of realizations in the same reading fiber has the same target. Necessity follows by composition; sufficiency defines the decoder on $\mathrm{im}(h)$, independently of representative. This uses pairs to test the fibers, not to restrict the arity of the underlying relation.

**Unbounded native arity.** For every $n\ge 2$ and nontrivial finite group $G$, let $h(x)=x_1\cdots x_n$ (in that order). The graph $R_h=\{(x_1,\ldots,x_n,y):y=h(x)\}$ has full projection onto every proper subset of its $n+1$ coordinates: if $y$ is missing, multiply; if $x_j$ is missing, uniquely recover $x_j=(x_1\cdots x_{j-1})^{-1}y(x_{j+1}\cdots x_n)^{-1}$. Any relation conjunction inspecting only proper native-coordinate subsets that accepts all of $R_h$ must therefore accept the entire product. Also, changing just one source coordinate while fixing the others changes $y$ by cancellation. Thus one group-valued reading retains an irreducible $n$-source dependence; every proper reading of the graph misses its forbidden tuples. Auxiliary partial products permit binary reconstruction, but the auxiliary coordinates carry the intervening relation and do not lower its native arity.

For example, in the binary five-source product (XOR), every four-source view, even with the output bit retained, permits all patterns, but the full source plus output has exactly 32 admissible assignments out of 64. Each output bit has 16 antecedents. This is the finite binary closure model, not an assertion that a nonabelian lattice Bianchi identity is XOR.

**Returned ambiguity.** In an affine scene $Ax=b$ over $\mathbb F_q$, write $x=x_0+Kz$ with columns of $K$ a basis of $\ker A$. For linear readings $Lx$ and targets $Tx$, the exact unresolved target dimension is
$d=\mathrm{rank}\begin{bmatrix}LK\\TK\end{bmatrix}-\mathrm{rank}(LK)=\dim TK(\ker LK).$
Every attained reading has exactly $q^d$ attainable targets. The first equality is rank-nullity on the restriction; the second count follows by affine translation. Retaining a new relation means recomputing the restricted kernel; the new reading participates in the next computation.

More generally, for a nonempty finite relation $R$ over finite nonempty coordinate alphabets, call a partial assignment minimally forbidden if it has no extension in $R$ but each proper restriction does. The largest support size of these partials is exactly the least arity sufficient to witness exclusion **of every forbidden partial assignment directly** (take zero if there are none). Indeed each forbidden partial restricts to a minimally forbidden one, whereas every proper restriction of a minimally forbidden partial extends a member. The same projections reconstruct the full relation, but the least arity for full reconstruction can be smaller because their conjunction can imply exclusion through other coordinates. For example, with Boolean seats $z_1=x_1\land x_2$, $z_2=z_1\land x_3$, the relation is rebuilt by ternary constraints, but the partial $x_1=x_2=x_3=1,z_2=0$ has minimal forbidden support four. This separates direct exclusion arity from reconstruction arity.

In an infinite product of nonempty finite discrete alphabets with the product topology, a discrete-valued reading is continuous exactly when it has finite source support: continuity gives constant-reading cylinder neighborhoods, compactness gives a finite subcover, and their union of coordinates gives a finite sufficient reading. Across a family, the sufficient support need not be uniformly bounded.

<details>
<summary>Exact replay: XOR, ordered nonabelian products and the auxiliary-seat distinction</summary>

Run the following with Python 3 (standard library only; checks remain active under `-O`). The finite replay illustrates the proofs above; the general statements use the cancellation and fiber arguments, not enumeration.

```python
from itertools import product, permutations, combinations

checks = 0
def verify(ok):
    global checks
    if not ok:
        raise RuntimeError(f"failed after {checks} checks")
    checks += 1

for n in range(2, 11):
    rows = [x + (sum(x) % 2,) for x in product(range(2), repeat=n)]
    for i in range(n + 1):
        verify(len({r[:i] + r[i+1:] for r in rows}) == 2**n)
    verify(sum(r[-1] == 1 for r in rows) == 2**(n-1))
    for x in rows:
        for i in range(n):
            y = list(x[:n])
            y[i] ^= 1
            verify(sum(y) % 2 != x[-1])

G = list(permutations(range(3)))
def ordered_product(xs):
    q = (0, 1, 2)
    for p in xs:
        q = tuple(q[p[i]] for i in range(3))
    return q

for n in range(2, 6):
    rows = [x + (ordered_product(x),) for x in product(G, repeat=n)]
    for i in range(n + 1):
        verify(len({r[:i] + r[i+1:] for r in rows}) == len(G)**n)

R = [(a,b,c,a&b,a&b&c) for a,b,c in product(range(2), repeat=3)]
def extends(part):
    return any(all(r[i] == v for i,v in part) for r in R)

max_support = 0
for n in range(1, 6):
    for ix in combinations(range(5), n):
        for vals in product(range(2), repeat=n):
            p = tuple(zip(ix, vals))
            if not extends(p) and all(extends(p[:i]+p[i+1:]) for i in range(n)):
                max_support = max(n, max_support)
                verify(n <= 4)
verify(max_support == 4)
for x in product(range(2), repeat=5):
    verify((x in R) == all(extends(tuple((i,x[i]) for i in ix))
                            for ix in [(0,1,3), (2,3,4)]))
print(f"{checks} checks passed")
```

Expected output: `18564 checks passed`. This is an independent appendix replay, not part of the existing package's release-gate census.

</details>

#### Counting the false joins of a coarsened shared interface

The exact set residual in Axiom IV.4 identifies false identifications. When local observations have several explanations, the following finite counting identity adds their multiplicity. It concerns actual occurrence equality at an interface, not merely agreement of a reported value.

Let finitely many local explanation sets have an actual shared interface X. For each i, let a_i(x) be the number of its explanations with interface x. Let c:X→Y be a possibly many-to-one description of the interface. The number of exact joint explanations is

$N=\sum_{x\in X}\prod_i a_i(x).$

If we instead regard equality of c(x) as enough to match, the relaxed count is

$\widetilde N=\sum_{y\in Y}\prod_i\left(\sum_{x:c(x)=y}a_i(x)\right).$

Expanding the latter product, the terms for which all interfaces are the same are exactly N. The surplus is the sum of the remaining nonnegative terms over tuples with at least two distinct interfaces:

$\widetilde N-N=\sum_{y\in Y}\ \sum_{\substack{c(x_i)=y\ \forall i\\\text{not all }x_i\text{ equal}}}\prod_i a_i(x_i)\ \ge 0.$

For at least two local sets, equality holds iff for each active y (every factor has nonzero total), the supports of all the a_i in that fibre are a common singleton. Proof: if one support has two distinct points or two supports differ, choose a mixed tuple of positive multiplicity. Conversely common singletons admit only the diagonal. Inactive fibres contribute zero to both counts. This is an exact match-count statement about free combinations of local explanations subject only to interface equality. Further constraints, weights with cancellation or target-specific questions require their own analysis. A positive surplus need not change a particular target; it does invalidate certification of arbitrary explanations by the compressed join alone.

For a concrete digit case in the [Dossiers presentation atlas](https://github.com/TheCosmicPattern/dossiers/blob/main/PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md#what-changes-when-the-marks-range-over-every-digit), over any radix m≥2, generalize D,E to n≥1 independent shared digits and denote their sum mod m by c. Each hidden tuple fixes A by A+sum=p modulo m and permits m pairs (B,C) with B+C+sum=q. The exact count is m^(n+1). Each sum has m^(n−1) tuples, giving relaxed count m^(2n). Thus the ratio is m^(n−1). At m=10,n=2 the counts are 1000 and 10000, surplus 9000; with n=1 no surplus. This supplies a usable quantitative distinction, not a universal recommendation to retain every coordinate.

[Exact finite checks](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/tools/check_interface_join.py) include mixed-support, inactive-fibre and false-compatibility twins. Their finite enumeration tests the stated identity; the expansion argument proves it. This is an elementary counting consequence of coarsening, not a claim of novelty about natural joins. [Follow the research question](https://github.com/TheCosmicPattern/TheCosmicPattern/issues/1).

#### Retaining differences and anchors: the common-shift residual

Let G be any finite undirected graph on a nonempty set of numbered seats (choose an orientation for each edge); its c connected components may be isolated seats. Each seat has a value in R=Z/mZ, m≥2. Retain the oriented differences x_v−x_u on every edge and one weighted sum A(x)=Σ_v w_v x_v. For a realizable edge report, pick one realization x*. Every other realization is x* plus a constant d_j on component j: subtract the reports, and propagate the zero differences along a path. Conversely each such shift preserves every edge. If S_j=Σ_(v in component j) w_v, the anchor imposes exactly

    Σ_j S_j d_j = A(x) − A(x*),    d in (Z/mZ)^c.

Put g=gcd(m,S_1,...,S_c). Bezout gives image gR of size m/g, so the anchor is attainable iff its right side is a multiple of g. Every attainable anchor leaves exactly m^(c−1)g assignments, by the homomorphism fibre count. No prior assumption of uniformity or injectivity is needed.

For a proposed linear target T with total coefficients T_j on the components, the target is uniquely retained iff the module row (T_1,...,T_c) is a scalar multiple of (S_1,...,S_c) modulo m. Proof: uniqueness iff the target homomorphism vanishes on ker S. It then factors through S onto gR. A homomorphism gR→R sends g to an element killed by m/g, necessarily a multiple kg of g, and thus is multiplication by k on that subgroup. The converse is immediate.

On a connected graph with unit weights, the remaining number is gcd(m,n), not necessarily one (n seats). On integers instead of modular residues the exact sum fixes the common shift when n>0. For two decimal seats the modular sum and modular difference leave exactly two assignments: (0,0) and (5,5) have the same pair of readings. Even an exact signed difference alone added to the modular sum need not remove this twin. In contrast exact integer sum plus exact integer difference determine the pair, subject to parity and range admissibility. A single independent seat report in the connected case always removes the whole common shift. The modular kernel is a torsion effect of the actual retained relations, not a new phenomenon of the decimal carrier.

The common-shift residual is determined by the simultaneous differences; connected components help calculate it, while the weights determine the surviving anchor and target relation. The count is a full fibre result, and the target test may certify a quantity even when that fibre is not a singleton. Return routes: [two-column incidence and signed difference](https://github.com/TheCosmicPattern/dossiers/blob/main/CONCEPTS/H_INCIDENCE_PAIR_RECONSTRUCTION_MIXED_DEFECT_AND_AMBIGUITY_BOUNDARY_DOSSIER.md), [graph transport under faults](https://github.com/TheCosmicPattern/notes/blob/main/notes/E3_SLAM_HOLONOMY_BRIEF.md), the integral homotopy/support scene in [BSD](https://github.com/TheCosmicPattern/bsd/blob/main/SCENE.md). The last is an explicit finite-module example of why ranks cannot settle integral torsion, not an identification of this graph model with Selmer complexes.

#### When differences and traces retain nonuniform freedom

The uniform cyclic count above is a special case. For integer marks with arbitrary admitted sets $A_v$, choose a realization $x^*$ of the retained exact differences. Subtracting any two realizations shows that all remaining occurrences have $x_v=x_v^*+t_C$, constant shift on each connected component $C$ of the retained differences (including isolated members). The actual conditions are $t_C\in T_C=\bigcap_{v\in C}(A_v-x_v^*)$. Keep the family of these sets, even when they have gaps.

For simultaneous weighted traces write $N=b+Wt$, with $b_j=\sum_v w_{jv}x_v^*$ and $W_{jC}=\sum_{v\in C}w_{jv}$. A division report gives an additional actual equation $N_j=p_j+h_jk_j$ with integer quotient $k_j$ and whatever conditions it shares. When the finite sets $T_C$ are independently admissible, the Laurent polynomial

$$P(z)=z^b\prod_C\sum_{t\in T_C} z^{W_{\cdot C}t},\qquad z^u=\prod_j z_j^{u_j}$$

has coefficient $[z^N]P$ equal to the number of configurations satisfying the entire trace vector: its expansion selects one shift per component. With other cross-conditions, sum over the jointly admitted shifts instead. Retain those choices as labels if reconstruction is required. On a nonempty fibre, a second linear trace is fixed iff it annihilates every difference of admitted shifts in that fibre; global injectivity of the first trace holds iff no nonzero feasible difference lies in $\ker W$. Changing the chosen $x^*$ only translates the shift coordinates, leaving the reported trace and its counts unchanged.

For five marks in $\{0,1,2\}$, require equality within a group of two and within the remaining group of three. The total $2a+3b$ admits exactly $\{0,2,3,4,5,6,7,8,10\}$, each once. Total 9 lies between attained totals but is excluded. Its divisibility readings at 2 and 3 require odd $b$ and $a$ divisible by 3; the joint choice $(0,1)$ actually totals 3, not 9. Exact quotient witnesses distinguish these relations. With nonconsecutive marks, even the permitted shifts of one connected component need not fill an interval. Consequently a range, a divisibility report, and an exact total cannot replace the original relation by default.

The [Delta](https://github.com/TheCosmicPattern/dossiers/blob/main/FIELDS/02_LOGIC_AND_COMPOSITION/GR_04_DELTA_DOSSIER.md) and [Theta](https://github.com/TheCosmicPattern/dossiers/blob/main/FIELDS/06_DESCRIPTION/GR_08_THETA_DOSSIER.md) configurations retain these native conditions. Odd/even readings can enter through $N_j=2k_j+p_j$; actual exclusions enter through the admitted configurations, not a universal interpretation of NOT.

<a id="which-joint-relations-determine-a-target"></a>

**Which joint relations determine a target?** For an arbitrary admitted relation, a target is determined by a reading exactly when every pair of admitted assignments with the same reading has the same target. This requires no algebraic carrier. If the admitted domain is a group and both reading $a$ and target $t$ are homomorphisms, that condition is precisely $\ker a\subseteq\ker t$: compare two assignments by their group difference. Each attained reading has a fibre that is a coset of $\ker a$, and $t$ factors through $\mathrm{im}\, a$. Use that specialization only when the actual relations supply these operations.

For a nonempty admitted set of simultaneous assignments $S\subseteq R^n$, $R=\mathbb Z/m\mathbb Z$, a linear target $t$ is fixed on S iff it annihilates

$$K_S=\langle x-y:x,y\in S\rangle_R.$$

This follows by subtracting target values, then taking their linear span. The span is an instrument for testing linear targets, not a replacement for S: in general it includes differences never attained together. Neither the participants nor their relations need be ordered, paired, oriented or reconstructible from one another.

When the actual relations are affine equations $Ax=b$ over R, with arbitrary integer coefficient matrix A, this becomes an exact classification. If the equations are compatible then $S=x_*+\ker A$. Write an integral Smith normal form $UAV=D=\mathrm{diag}(d_1,\ldots,d_r,0,\ldots)$ with unimodular U,V and nonzero positive $d_i$; put $g_i=\gcd(m,d_i)$. The equations are compatible iff $g_i\mid (Ub)_i$ for each nonzero diagonal place and every remaining row of $Ub$ vanishes modulo m. Every compatible b then admits exactly

$$m^{n-r}\prod_{i=1}^r g_i$$

assignments. Indeed in coordinates $y=V^{-1}x$ the nonzero diagonal equations each have $g_i$ solutions and the remaining coordinates are free. A linear target $t x$ is determined iff $t$ belongs to the row module of A modulo m: after the same coordinate change, target coefficients must be divisible by $g_i$ at the nonzero diagonal places and vanish at the free places. These are exactly the multiples of the diagonal rows. Its determined value is $\lambda b$ for any $\lambda$ satisfying $t=\lambda A$ modulo m. Compatibility makes this value independent of the chosen expression. The proof uses Smith reduction to discern the relations; none of its changes of basis constitute or modify the admitted assignments.

For example modulo twelve the simultaneous equations $2x+4y=6$ and $3x+3y=3$ admit six assignments. Neither participant is determined, but subtracting the actual equations gives $x-y=9$. The diagonal invariants are 1 and 6. No directed starting place or reversible individual relation is needed.

The preceding graph count is one economical evaluation of this more general result. In a component with reversible pair relations, elimination along any spanning tree expresses each variable as $A_v z_j+C_v$ with unit $A_v$; the remaining equations restrict $z_j$ to a coset of $(m/g_j)R$, where $g_j$ is the gcd of m and the remaining coefficients. Write a rival root difference as $(m/g_j)h_j$ with $h_j\bmod g_j$. For a weighted anchor let $S_j=\sum_{v\in j}w_v A_v$ and $d=\gcd(m,(m/g_j)S_j:\text{all }j)$. Every attainable anchor leaves exactly $(d/m)\prod_j g_j$ assignments, since the anchor image is $dR$. A target with analogous coefficients $T_j$ is determined iff $T_j\equiv kS_j\pmod{g_j}$ for one common k, by the same factor-through-the-anchor argument as above. Ordinary differences give $A_v=1,\ g_j=m$; these coordinate choices do not confer a distinguished root or tree.

The [cyclic carry equations](https://github.com/TheCosmicPattern/dossiers/blob/main/NUMERALS/NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md#which-carries-can-be-recovered-from-a-closed-sequence) supply a direct nonunit example of the general simultaneous-equation result. The [pose comparison](https://github.com/TheCosmicPattern/notes/blob/main/notes/E3_SLAM_HOLONOMY_BRIEF.md) concerns a different admissible relation on group-valued poses; do not transfer the module formula to that group merely because both admit circuit elimination.

#### Which residue patterns have an exact realization?

A congruence obtained from an exact integer relation retains some but not necessarily all of its admissibility conditions. The omitted relation can be recovered at the residue itself. For integer $A$ of rank $r$ on $n$ coordinates, put $L=\ker_{\mathbb Z}A$. Let $m\ge2$ and write a Smith reduction $UAV=D$ with nonzero diagonal entries $d_1,\ldots,d_r$. A residue $p$ has an exact integer lift in $L$ iff the first $r$ coordinates of $V^{-1}p$ vanish modulo $m$. It need only satisfy $d_i(V^{-1}p)_i=0\bmod m$ if the law is genuinely a congruence. Thus

$|L\bmod m|=m^{n-r},\qquad |\ker(A\bmod m)|=m^{n-r}\prod_{i=1}^r\gcd(d_i,m).$

These counts are exact: for exact lifts the first $r$ transformed coordinates vanish and the others are arbitrary; each diagonal congruence instead admits the stated number of residues. Their difference counts the residue patterns with no exact lift. At $A=(2,-2)$ and $m=2$, all four patterns satisfy the congruence but only (even, even) and (odd, odd) have exact lifts. Equations with nonzero integral right-hand sides admit the same lift description translated by a particular integral solution, when one exists. The Smith coordinates are an instrument; no change of basis is a change to the actual law.

**Realign the exact relation and its reading.** Let $Ax=b$ be required over the integers, with $s$ rows of $A$, and let $p$ be a reported residue modulo $m$ with $Ap\equiv b\pmod m$. At any representative $\widehat p$, form the integer residual

$d=\frac{b-A\widehat p}{m},\qquad [d]\in\mathbb Z^s/A\mathbb Z^n$

Changing the representative changes $d$ by an element of $A\mathbb Z^n$, so its class is unchanged. An exact realization of the report exists iff $[d]=0$: writing $x=\widehat p+mz$ gives precisely $Az=d$. This is the residual of the **same** relation through the reported congruence; it is not a new independent branch.

All attained residual classes are precisely those satisfying $m[d]=[b]$ in the quotient: the displayed relation proves necessity, and if $m[d]=[b]$, choose an integral $\widehat p$ with $A\widehat p=b-md$. Any two reports with the same residual class differ by the reduction of an exact kernel vector. Indeed $A(\widehat p'-\widehat p)$ then belongs to $mA\mathbb Z^n$, so subtracting a suitable multiple of $m$ yields an integral kernel vector. Conversely such a difference preserves the residual class. Thus the classes are not just a count of false lifts: they discern exactly which omitted divisibilities remain, even for an inconsistent affine equation. For $b=0$ these are the elements annihilated by $m$ in the quotient, and the zero class is precisely the set of reported exact solutions. For $2a-2b=0$ at modulus two, the omitted residual is the parity of $b-a$; this is how the raw congruence realigns with the equality.

The same calculation holds for any declared lattice of differences $\Lambda$: if the reading identifies $x$ with $\widehat p+\Lambda$, its exact feasibility is $b-A\widehat p\in A\Lambda$. This condition is independent of the chosen representative. Unequal coordinate moduli, exact readings and their simultaneous relations may be incorporated by the actual $\Lambda$; if the readout is instead $B x\equiv p$ with individual moduli $m_i$, the complete integer system is $Ax=b,\ Bx-\mathrm{diag}(m_i)z=p$. Solvability of that joint system, not separate readout checks, is what determines a common realization. Further restrictions on $x$ must still participate.

For a cyclic seam $Dc=R$, a proposed carry residue $p$ with $Dp\equiv R\pmod m$ lifts exactly when $(R-Dp)/m$ is divisible by $D$. Equivalently, $R\equiv Dp\pmod{m|D|}$ for $D\ne0$. The [native carry result](https://github.com/TheCosmicPattern/dossiers/blob/main/NUMERALS/NUM_11_REPTEND_CARRY_AND_RADIX_DILATION_DOSSIER.md#which-carries-can-be-recovered-from-a-closed-sequence) is this realignment with the actual seam relation. In [finite Collatz reports](https://github.com/TheCosmicPattern/collatz/blob/main/COLLATZ_COMBINED_CLOSURE.md#which-finite-parity-reports-can-belong-to-one-odd-offset) the terminal value is an unreported integer variable; eliminating it yields the congruence on the shared odd offset. There the congruence is sufficient for the stated finite parity word because the native recurrence supplies the intermediate integrality. It is not an approximation merely because it is modular, and it neither supplies a trajectory bound nor a termination proof.

**When native inequalities participate.** Let a rational homogeneous strict condition $Fx>0$ coexist with $Ax=0$. If feasible over the reals, rational density in $\ker A$ gives a rational witness, hence an integral direction $v$ with $Fv>0$. Every exact residue class of $L$ then has a witness satisfying the strict conditions: start with an integral lift $x$ and use $x+Mm v$ for sufficiently large integer $M$. Consequently strict inequalities of this kind either exclude the whole branch or preserve its complete set of exact residue patterns. This does not hold for fixed upper bounds, nonlinear conditions, or affine inequalities without such a direction. For positive coordinates, a primitive integer realization (gcd one) exists with a prescribed parity exactly when the residue is nonzero and lifts to $L$ in a feasible branch. A positive lift of nonzero parity has odd gcd, so dividing by it preserves parity. There are exactly $2^{n-r}-1$ such patterns per feasible branch. An all-even lift is not a primitive pattern, and an even coordinate can be strictly positive. Absence of an integer normalization in another scene does not mean parity zero.

A direct modulo-two test avoids Smith reduction: clear denominators, retain independent integer equations, and repeatedly replace a row belonging to a nonempty modulo-two dependence by half the sum of its dependent rows. The rational row space is unchanged and a fixed nonzero maximal minor is halved, so this ends with independent reductions. Their kernel modulo two is precisely $L\bmod2$ (an odd maximal determinant allows a parity-preserving integral lift). It is not enough to cancel only an obvious factor on individual rows when different rows interact. The [shared-rate thermal scene](https://github.com/TheCosmicPattern/dossiers/blob/main/PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md#which-occurrences-share-the-full-record) derives its own integral group lengths, feasibility conditions and normalized parity patterns. A modular carry rule and an exact thermal equality need not admit the same residues even when their written coefficients agree.

#### Can each change, or can all change together?

On any admitted set $S$, let $f_i$ name the distinction at place $i$; it need not be numerical. Set $D_i=\{(x,y)\in S^2:x\ne y,\ f_i(x)\ne f_i(y)\}$. “Each can differ” asserts $D_i\ne\varnothing$ for each $i$; “all can differ together” asserts $\bigcap_i D_i\ne\varnothing$. Neither the choice of order nor a designated source or direction supplies this intersection.

For finite S, write $n_J(v)=|\{x\in S:(f_j(x))_{j\in J}=v\}|$. The number of ordered distinct pairs differing at every selected place $i\in I$ is exactly

$\sum_{J\subseteq I}(-1)^{|J|}\sum_v n_J(v)(n_J(v)-1).$

Indeed the inner sum counts pairs agreeing at every place of J; inclusion–exclusion removes the union of agreement events. The empty projection has one fibre of size $|S|$. This is an exact count from joint agreement multiplicities; separate margins generally cannot supply it.

**When the actual relations are linear over a finite field.** Suppose $S=x_*+K$ with $K$ a d-dimensional subspace over $\mathbb F_q$, and the $f_i$ are linear readings (affine constants cancel). Put $\ell_i=f_i|_K$. For nonempty I the number of differences realizing every requested distinction is

$N_I=\sum_{J\subseteq I}(-1)^{|J|}q^{d-\mathrm{rank}(\ell_j:j\in J)}.$

Each difference has precisely $q^d$ ordered realizations, so the preceding pair count is $q^d N_I$. Neither the nullspace basis nor the rank computation adds a relation to S.

If each requested reading can differ, every $\ell_i$ is nonzero. **At most q such readings can always differ together; q+1 may be impossible, even though every proper subset can differ together.** For d=1 a nonzero difference changes every nonzero reading. For d≥2 choose one kernel. There are $(q-1)q^{d-1}$ vectors outside it; each other distinct kernel contains only $(q-1)q^{d-2}$ of these. With at most q kernels their union therefore misses a vector. Sharpness already occurs on two free quantities x,y: the q+1 readings $x$ and $y-tx$ for all $t\in\mathbb F_q$. If $x=0$ the first reading cannot differ; otherwise exactly one of the latter differences vanishes. Every proper subfamily has at most q members and hence admits common change.

For q=2 this is the parity triple $(x,y,x+y)$: each mark can differ from its value at zero, any two can differ at once, but all three cannot. Compare the [three slips and parity scene](https://github.com/TheCosmicPattern/dossiers/blob/main/PRESENTATION/00_PRESENTATION_AND_10_PLUS_INTERROGATIVE_ATLAS.md#which-differences-can-coexist), where the actual three-slip alternatives instead differ at all three addresses. The bound is a property of the finite-field affine relation, not of the vocabulary, the number of printed digits, or arbitrary subsets of a field. See [exact finite replay](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/tools/check_relational_returns.py).

#### When does a common answer exist without a common description?

Let X be a finite set of admissible occurrences. For each allowed occasion of observation e, each occurrence x may or may not participate. If it does, let $A(e,x)$ be the set of acceptable answers at that occasion; no group, order, single answer or deterministic target is assumed. Different occasions may ask different questions. The underlying objects are the whole admissible occurrences and their relations, not pairs of them or a predetermined answer space. **For the particular shared-mark question**, suppose the encoder can only distinguish a specified partition $\mathcal P$ of X, and that the scene permits choosing answers independently across different inhabited mark/occasion combinations. A class B of partition cells may share one mark exactly when, at every occasion e where it is present,

$\bigcap_{x\in\bigcup B:\ x\text{ participates in }e}A(e,x)\ne\varnothing.$

Necessity: the mark and occasion are identical at all those occurrences, so any answer must be in every displayed set. Sufficiency: for each inhabited mark/occasion combination choose an element of the intersection. An absent combination asks nothing. An admissible occurrence with an empty answer set is not absent: it blocks that mark/occasion combination even if its readings coincide with another's. If reporting infeasibility is permitted, add a distinct, warranted tag only at occurrences where it is true.

This gives an exact finite marking problem without assuming pairwise separation. Make a hyperedge from each inclusion-minimal collection of encoder cells whose common-answer test fails at some occasion. A marking is valid iff no hyperedge is monochromatic. Hence the minimum marks equal the chromatic number of this hypergraph (a singleton edge makes a marking impossible). This is an equivalence, not a claim that coloring is the only way to work the relation. If every answer is a singleton, the failing collections are singletons or pairs and the previous conflict graph suffices. There is no universal arity bound on an obstruction. In the scene with n allowable answers $Y=\{1,\ldots,n\}$ and n occurrences allowing respectively $Y\setminus\{i\}$, every proper collection is jointly answerable (choose an omitted index), yet the whole is not. Two marks suffice for n≥2. Thus minimal incompatibility can involve arbitrarily many occurrences; the arity is discerned in the actual answer relation. A graph representation cannot establish this.

With one fixed occasion and an unrestricted encoder this reduces to the least number of answers meeting every nonempty set. Select those answers as the marks; conversely every available mark has a single common answer, giving the opposite bound. The full family of possible answers is not replaced by a selected answer or its minimum marking. See [the singular action scene](https://github.com/TheCosmicPattern/dossiers/blob/main/PRESENTATION/PRES_17_ALTERNATIVE_AND_CLOSURE_WHETHER_OR_DOSSIER.md#how-this-arises-within-the-joint-system) and [the existing deterministic shared-record calculation](https://github.com/TheCosmicPattern/dossiers/blob/main/CONCEPTS/SCENE_DOSSIER.md#one-record-under-changing-conditions). If answers at different occasions themselves participate in a joint relation W (for example, a single choice is required to survive several reports), do not use independent selection. For a fixed marking let $C_{e,l}$ be each inhabited mark/occasion intersection in the displayed test. The complete warranted selections are exactly $W\cap\prod_{e,l} C_{e,l}$, with W on the actual applicable places; the separate nonempty intersections need not have a joint realization. This remains meaningful when the questions do not ask for a label at all: retain W and its local admissible restrictions directly. Neither a minimum marking nor an arbitrary chosen member replaces that full relation.

#### When local proofs return to their own premises

Consider typed inference occurrences. Each has a conclusion and a family of premises. A previously derived rule can itself occupy a premise position. Retain the occurrence that supplies each premise, including its provenance when two proofs have the same conclusion. Start with the declared sources. At successor stages add every conclusion whose premises have already appeared. At limit stages take the union. On a set of judgements this stabilizes, since every strict stage adds a distinct judgement.

**Grounding criterion.** A judgement occurs exactly when it has a well-founded derivation tree with leaves at sources or nullary inferences. Attach trees for the premises when a conclusion first enters. Their entry ordinals are strictly smaller. Conversely induction up a well-founded tree puts its root in the closure, by taking a stage above all the premise stages. With finitary rules each attained judgement has a finite proof. The conclusion follows by induction at finite stages and closure of their union. No uniform finite depth is required.

**Gluing.** Suppose local proofs identify the same named occurrences on their overlaps. Retain every dependency and assume these identifications give one consistent supplier per premise. The joined justification is grounded exactly when its dependencies admit ordinal ranks decreasing toward the premises. Such ranks forbid infinite descent. Conversely assign each occurrence the supremum of the ranks of its suppliers plus one per supplier, with empty supremum zero, by well-founded recursion. For a finite graph this is the absence of directed cycles. Local proofs of B from A and A from B fit their common labels perfectly. Their union supplies neither fact from the empty source. Supplying A independently grounds both, while the circular attempt remains a distinct record.

**What changes when the proof itself participates?** For finitary positive inference and independent optional source labels, let $M(t)$ be the inclusion-minimal source sets of finite proofs of $t$. For each inference take one support from every premise, form their union, and keep the minimal alternatives across all inferences and source leaves. Iterate from the leaves. Each round accounts for proof trees up to that height by substitution. Removing a superset cannot remove a smaller union later. Every finite proof support contains a minimal one by finiteness. Hence a withdrawal destroys all proofs exactly when it meets every set in $M(t)$. An empty support survives any withdrawal. An empty family means there was no proof to destroy.

Shared hypotheses are counted once in these unions, even if used several times in the proof tree. If a withdrawal changes the inference law or the meaning of a label, recompute the family in the changed scene. [The experiment with recomputed coordinates](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-coordinates-were-computed) derives a different family of sets to meet, from rival rules rather than premise supports. [Executable grounding and withdrawal comparisons](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/tools/check_relational_returns.py).

**When forgetting the derivation changes the next inference.** Suppose $a$ can produce $b$ either directly or via $u$, and a later incident asks which route produced it. Both proofs have the same minimal support. Retain a constructor at each inference, its incident and time, and the ordered premise occurrences with their brackets. Two uses of the same premise have distinct places. If sharing itself is observed, also retain their common occurrence identifier.

For finite proof trees, cutting at every transition between investigations and retaining the matched holes gives an exact reconstruction. Each edge between different owners is cut once. Grafting its recorded child back into its recorded place restores that edge and all its labels. Induction from the leaves restores the tree. Cutting in stages gives the same pieces when the final cut edges agree. With shared occurrences, glue by their identifiers as well. A shared premise and two copies have the same unfolded tree, so forgetting these identifiers loses the distinction. This explains why [returning just the minimal supports](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/RESEARCH.md#what-can-each-return-to-all-the-others) can answer every question of derivability and still lose a subsequent question about the proof.

#### Recompute rival explanations before closing their ambiguity

Let X be a finite set of admissible sources and let each x have a nonempty set R(x) of possible reports. Join x and x' in the confusability graph exactly when their report sets intersect. A target t is absolutely recoverable on every report iff it is constant on every connected component: an edge forces equality, and equality on components permits the decoder on each report. Components give the finest universally recoverable partition, not the complete explanation set of one particular report.

Now supply an independent exact side reading L(x). The new graph is the disjoint union of the induced graphs on the fibres of L. Crucially, **take components after restricting the edges**, not intersections of old components with the new fibres. The latter is correct iff each such intersection is connected. This is a genuine gain beyond the simple noiseless equality-fibre intersection.

For a binary linear code C with arbitrary replacements of up to t visible coordinates and a fixed erased coordinate set E, define the visible projection p. Two codewords have a common report iff wt(p(x−x'))≤2t: split the disagreement into two parts of at most t. The graph is translation-invariant, so its components are cosets of

    W_t = span_F2 { h in C : wt(p(h)) ≤ 2t }.

Indeed each generator is an edge step, and any path is a sum of steps. With an exact linear side reading L, within each attained side fibre replace W_t by

    W_(t,L) = span_F2 { h in C ∩ ker L : wt(p(h)) ≤ 2t }.

The new quotient has dimension dim C−dim W_(t,L), including the supplied side information. In general W_(t,L) is strictly smaller than W_t ∩ ker L. For C=span(1100,0011), t=1 and L selecting the parity of the two generator coefficients, W_t=C but W_(t,L)=0: the two sources in each side fibre differ in all four positions. Each reading separately is ambiguous, yet the joint scene corrects one arbitrary error in all four coordinates. An extra bit did not simply split old components; it destroyed their connecting paths.

For the binary Hamming code with parity-check columns all nonzero vectors in F_2^r, r≥2, no erasures and t≥2, W_t=C. The weight-three vectors with labels a,b,a+b generate the code: take any nonzero codeword support, choose distinct a,b in it and add that triple. The support decreases by either one or three; repeat until zero (no weight-one or weight-two codeword exists). Hence no nonconstant target is uniformly recoverable under two unconstrained visible errors without additional relations. This does not say every individual report is ambiguous about every target; it concerns a single decoder required to work on all reports. The same conclusion holds after fixed erasures because visible weight only decreases.

The fault graph of [the SLAM brief](https://github.com/TheCosmicPattern/notes/blob/main/notes/E3_SLAM_HOLONOMY_BRIEF.md) uses group-valued poses, so the component criterion still applies but the binary span formula does not automatically transfer. The [optimal balanced parity](https://github.com/TheCosmicPattern/kernels/blob/main/docs/bf16_secded_inplace.md#optimal-one-bit-rectangle-check-opt-in-balanced-format) is a different constructive use: maximize the number of actual low-weight rival differences cut by one extra linear bit. It optimizes triple rejection, not universal correction of two errors.

**When does a changed reading also change the evolving relation?** A compact description does not itself reduce the arity of the actual relation. An invertible reading may preserve its admissible states but fail to express the same evolution. If the scene concerns the original flow, the reading is a means of discernment; if it concerns the relation between the two specified evolutions, the reading and its time dependence participate in that comparison. Neither role follows simply from the word “carrier.” If $x'=F_t(x)$, $y=T_t(x)$, and $G_t$ is the proposed evolution in the new scene, then the exact defect is

$$y'-G_t(y)=\partial_t T_t(x)+D T_t(x)F_t(x)-G_t(T_t(x)).$$

This follows from the chain rule; it holds for differentiable maps between the stated finite-dimensional scenes. For discrete evolving scenes the exact comparison is $T_{j+1}(F_j(x))-G_j(T_j(x))$ (when the codomain supports subtraction; otherwise compare the two as an ordered pair). In either setting equivalence requires this defect to vanish on the admissible states, not merely that the readings be reversible. When a reading is scalar multiplication by a changing weight, the extra derivative is the product-rule term.

Three concrete returns in the [trajectory theorem](https://github.com/TheCosmicPattern/navier-stokes/blob/main/docs/analysis/trajectory_return.md): (i) independently oriented planar nonlinear profiles of arbitrary amplitude become a globally regular interacting family by paying *all* cross returns; (ii) every smooth datum has a reversible critical-Fourier-norm-preserving regular carrier, but the heat generator fails to commute with its swaps; (iii) for every original datum, an evolving enstrophy weight gives cutoff-uniform total variation of both signed chiral budgets, with the derivative of the weight returned to the conserved surplus. This is a new bound in the actual unmodified flow, not an unweighted regularity theorem. The elementary chain-rule identity is an interface for comparing these scenes, not a novelty claim about differentiation.

#### Which finite mixtures can irregular observations discern?

A collection of observations need not use uniform sampling to identify a finite response family. The whole signed thermal circuit calculation uses the following exact separation: for distinct positive $\lambda_i$ and $\alpha>0$, a nonzero $m$-term sum $\sum_i c_i(x+\lambda_i)^{-\alpha}$ has at most $m-1$ distinct positive zeros. Multiplying by $(x+\lambda_1)^\alpha$ and differentiating leaves a positive factor times an $(m-1)$-term sum with exponent $\alpha+1$ and nonzero coefficients $c_i(\lambda_i-\lambda_1)$; induction and Rolle give the bound. The [five-contact thermal scene](https://github.com/TheCosmicPattern/dossiers/blob/main/PRESENTATION/PRES_19_FIEFDOM_AS_FRAME_PRESENTATIONS_AND_R_MUTUAL_BLOCKING_TO_ZERO_DOSSIER.md#which-occurrences-share-the-full-record) applies it to the derivative of a signed log-temperature law and establishes exactly two shared conductances for one signed circuit.

For a known exponent $\alpha$ and a declared mixture of at most $m$ distinct positive locations with real signed weights, any $2m$ distinct positive sample values determine the entire **net weighted location measure** if it exists. Subtract rival mixtures, combine equal locations, and use the zero bound on at most $2m$ terms. If locations are known beforehand, $m$ distinct samples determine the weights. The same conclusion holds for the family $\sum_i c_i e^{-\lambda_i x}$: multiply by $e^{\lambda_1 x}$, differentiate to eliminate one term, and invoke induction and Rolle. Multiplicities of observations at the same point do not count unless actual independent differential readings are supplied. Neither identification result determines how a net weighted atom may be split among different actual participants at that location.

For $\alpha=1$, there is an exact construction from the irregular samples $(x_i,y_i)$. Solve the linear equations $P(x_i)=y_iQ(x_i)$ with $\deg P\le m-1$, $\deg Q\le m$, $Q\not\equiv0$. If a genuine proper rational mixture $P_*/Q_*$ of at most $m$ simple poles exists, any such solution gives $PQ_*-P_*Q$ of degree at most $2m-1$, zero at all $2m$ distinct samples because $Q_*(x_i)\ne0$. It is therefore identically zero. Cancel common factors, then inspect the actual poles and residues; to establish feasibility require the reduced poles to be distinct negative reals, the residues real, and every sample defined and matched. This works even when the actual number of poles is below $m$ and the unreduced polynomial pair is nonunique. The [confluent inversion scene](https://github.com/TheCosmicPattern/notes/blob/main/notes/B3_SYMPY_CONFLUENT_AUDIT.md) considers a different but compatible source of equations: value and derivative readings at coalescing nodes.

Exact discernibility is not uniform robustness. On $x\ge0$, $1/(x+a)-1/(x+a+\epsilon)=\epsilon/((x+a)(x+a+\epsilon))$ tends uniformly to zero for $a>0$ and $\epsilon\downarrow0$, although the two signed coefficients remain $1,-1$. The actual locations and their separation, the observation conditions, and the target to recover all participate in a quantitative guarantee. A finite sampling proof must not be promoted to arbitrary infinite mixtures or arbitrary nonlinear evolution.

### When finitely many readings exclude *every* additional positive participant

Suppose the actual records are $y_i=\int K(x_i,\lambda)\,d\mu(\lambda)$ at arbitrary distinct $x_i$, with $\mu$ a positive measure and all indicated integrals finite. Use either $K(x,\lambda)=e^{-x\lambda}$ on real $\lambda$, or $K(x,\lambda)=(x+\lambda)^{-\alpha}$ with fixed $\alpha>0$ and positive $x_i$ on $\lambda\ge0$. The latter functions are analytic on a common open interval containing this domain. If the records at $2m+1$ distinct observation points agree with an $m$-location positive measure, they determine that measure **among all positive measures**, not merely measures with at most $m$ locations.

The zero-count proof above also counts multiplicity: multiplication by a nonvanishing factor preserves it, and differentiating a function with $r$ zeros counted with multiplicity leaves at least $r-1$ zeros, by the local multiplicities and Rolle's theorem between the distinct zeros. Now let $\lambda_1,\ldots,\lambda_m$ be the occupied locations of the candidate. In the $2m+1$ distinct functions of $\lambda$, impose the $2m$ homogeneous equations

$$F(\lambda_j)=F'(\lambda_j)=0,\qquad F(\lambda)=\sum_i c_i K(x_i,\lambda).$$

There is a nonzero coefficient vector; linear independence and the multiplicity bound ensure $F$ has exactly these double zeros and no others on the interval. Choose its sign to make $F$ positive elsewhere. On the candidate, $\sum_i c_i y_i=\int F\,d\mu=0$. Every other positive realization of all the exact readings must therefore be supported on the same locations; the first $m$ distinct observations then determine every weight. This also covers missing continuous or infinitely many discrete participants. The derivatives are of the *constructed function*, not extra measured derivatives. The positivity premise is indispensable: signed measures can cancel. At $m=0$ a single zero reading of a strictly positive kernel excludes every positive participant.

The additional observation is necessary in the unrestricted positive scene in the worst case. For any $2m$ distinct observations and $2m+1$ distinct allowed locations, the evaluation matrix has full row rank. All its ordered maximal minors have the same nonzero sign by continuity on the connected set of ordered distinct locations in the common interval and the zero theorem. The alternating signed minors form a null vector with alternating nonzero signs. Its positive and negative parts are genuinely different positive measures with respectively $m+1$ and $m$ locations (up to swapping the sign), yet they give exactly the same $2m$ readings. A more restricted discrete scene can have additional information; this example applies whenever all the chosen locations are actually allowed.

This is the finite positive boundary mechanism of classical Chebyshev moment theory, cf. [Dette–Schorning](https://arxiv.org/abs/1306.4872). The [shear energy application](https://github.com/TheCosmicPattern/navier-stokes/blob/main/docs/analysis/trajectory_return.md#when-irregular-energy-readings-exclude-all-other-shells) uses it without prescribing sum-time observations or a competitor's support size. The [sparse real-positive moment scene](https://github.com/TheCosmicPattern/relational-distinction/blob/main/RESULTS.md#sparse-moment-observations-when-order-gaps-leave-no-ambiguity) has the same multiplicity proof; no theorem of native zeta positivity is implied.

### An unknown positive Stieltjes support can be read from arbitrary sampling locations

For $N$ arbitrary distinct positive $x_i$, let $y_i=\int (x_i+\lambda)^{-1}d\mu(\lambda)$ with positive $\mu$ on $\lambda\ge0$. Form the strictly positive polynomial $Q(\lambda)=\prod_i(x_i+\lambda)$ on that domain. The supplied $N$ readings determine the first $N$ polynomial moments of the measure $d\rho=d\mu/Q$ exactly:

$$s_k=\int\lambda^k\,d\rho=\sum_{i=1}^{N}\frac{(-x_i)^k\,y_i}{\prod_{j\ne i}(x_j-x_i)},\qquad 0\le k<N.$$

Indeed $\lambda^k/Q(\lambda)$ has the displayed partial fractions: after multiplying by $Q$, evaluate the degree-at-most-$N-1$ polynomial identity at each $-x_i$. All indicated moments are finite because their positive rational integrands are bounded by finite linear combinations of the original kernels. With $h=\lfloor(N+1)/2\rfloor$, use the actual symmetric matrix $H=(s_{i+j})_{0\le i,j<h}$. Its quadratic forms integrate polynomial squares. Hence $\mathrm{rank}\, H<h$ occurs exactly when $\mu$ has fewer than $h$ occupied locations and the rank is their number; otherwise the rank is $h$. The minimum-degree monic polynomial in the kernel is the product of the actual locations' linear factors. Its roots determine them, and the original readings recover the positive masses. Conversely a verified positive finite support fitting all the readings is a certificate against *all* positive competitors whenever its size is below $h$. The raw data need not be assumed to have such a realization: positivity and exact fit must be checked before asserting it.

For example observations $1,3/4,1/2$ at $x=1,2,4$ yield moments $(1/24,1/12,1/6)$; the matrix with entries $s_0,s_1,s_2$ forces the single root $2$, and the original samples give weight $3$. The three observations did not supply a number of poles or any particular spacing. This gives an exact implementation route for the [confluent rational inversion work](https://github.com/TheCosmicPattern/notes/blob/main/notes/B3_SYMPY_CONFLUENT_AUDIT.md#positive-support-without-a-supplied-pole-count). Related classical work: [rational moment problems and multipoint Padé approximants](https://lirias.kuleuven.be/1946219). It does not interpret arbitrary signed rational functions as positive Stieltjes measures.

## 5. Applied Operational Procedures (How to Use Face IV)

1. **Compose Partial Solvers Into Right Inverse:** Form $E_j = I_Y - L Q_j$, $Q^{[k]}$, and $P = E_k \cdots E_1$; exit cleanly at $P = 0$, $P^m = 0$, or $(I - P)^{-1}$ (else annihilate $\ker(I - P^*)$ via a complementary solver).
2. **Extract Primary Selectors & Nilpotent Actions:** Find minimal polynomial $\mu_T(t) = \prod (t - \lambda_i)^{m_i}$, invert CRT congruences $p_i(t) \equiv \delta_{ij} \pmod{(t - \lambda_j)^{m_j}}$, and return $P_i = p_i(T), N_i = (T - \lambda_i I) P_i$.
3. **Audit Hidden Feedback & Cycle-Blind Drift:** Check $Cx \in \mathrm{im}(I - D)$ and $B \ker(I - D) = 0$; test both cycle curls AND individual edge bounds $|y_e| \le L_e$.
4. **Audit Lossy Views & Separation Predicates:** Compute $J_g$, check higher iterates $S^k$ for emergent descent, and require both $x^+ \in P^{-1}(\mathrm{T})$ and $x^- \in P^{-1}(\mathrm{F})$ on every predicate.
5. **Decompose Edge Flows & Guard Singular Blocks:** Split $f = D\hat{p} + c$ ($c \in \ker D^*$); before Schur reduction $M/M_{JJ}$, test invertibility of $M_{JJ}$ and enforce column-space inclusion plus $\ker(M_{JJ}) \cap \ker(M_{IJ})$ retention whenever singular.
6. **Verify Homology, Min-Cut Optimality & Negative Cycles:** Check $\partial_1 \partial_2 = 0$ and $\beta_k^{\mathrm{hom}}$; certify max flow by saturated residual cut $S$; detect negative cycles via non-stabilizing $(\min, +)$ power $W^{\otimes n}$.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V0, V4)` — 4 Triangles, 8 Links)

Residual closure sits at the seam where a local failure becomes an informative coordinate rather than discarded noise:

- **$\to$ Multi-View Core ([Face I](relational_whole.md)):** Downstream blindness $\mathrm{Eq}(q) \subseteq \mathrm{Eq}(f \circ q)$, opposition planes, and bidirectional deltas recover `Whole`, distinction defects, and dual complement/alias Wholes — proving that exclusion and alias fibers are the relational origin of every algebraic defect operator.
- **$\to$ Discrete Packing ([Face II](discrete_incidence.md)):** Setting $He = I_r$, $S = eH$, $K = I - S$ reproduces split code/check subspaces directly via $E_2 E_1 = 0$, showing that syndrome decoding is a 2-step residual product.
- **$\to$ Continuous Geometry & Cascades ([Face III](partial_offset_continuum.md)):** Global lifts $DR(x)V(x) = -R(x)$, excursion memory kernels $K_Q(\tau)$, and pullback residuals drive continuous cascades without dropping non-commuting interior excursions.
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V0, V4)` of $K_6$, Face IV closes four opposite triangles (paired with [Residual Transport](../relations/residual_transport_and_compactification_walls.md) and [Logic, Categories & Games](../relations/logic_categories_games_and_optimization.md)):
  - **`V1` triangle:** [Face I](relational_whole.md) `(V0, V1)` $\leftrightarrow$ [Face VIII](paired_evidence_and_exclusion.md) `(V1, V4)` — independent support and refutation channels keep exclusion pressure separate from scalar zero;
  - **`V2` triangle:** [Face II](discrete_incidence.md) `(V0, V2)` $\leftrightarrow$ [Face IX](chiral_orientation_and_horizon.md) `(V2, V4)` — oriented chirotopes and endpoint involutions prevent forced midpoint symmetrization;
  - **`V3` triangle:** [Face III](partial_offset_continuum.md) `(V0, V3)` $\leftrightarrow$ [Face X](terminal_return_and_continuation.md) `(V3, V4)` — symplectic invariants and retained denominators stop finite truncations from masquerading as global convergence;
  - **`V5` triangle:** [Face XI](refinement_holonomy_and_torsion.md) `(V0, V5)` $\leftrightarrow$ [Face XV](typed_categories_and_functoriality.md) `(V4, V5)` — integral torsion, diagonalization obstructions, and relabeling invariance protect every transition from chart artifacts.

