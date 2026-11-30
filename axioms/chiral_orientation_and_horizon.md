# Face IX — Chiral Re-Situation, Basepoint-Displaced Reversal, Half-Turn Horizon & Non-Commutative Symmetry

> **Context Header** · Stratum: `GS Core Axiom Face` · $K_6$ Edge `(V2, V4)` · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

> **Purpose**: Bridging Face II (discrete packing) and Face IV (residual closure), this face replaces sign-blind magnitude summaries with **oriented 3-minor sign chirotopes**, proves the **half-turn equipoise horizon ($h = 5$) and 1-step full-field resolution jump**, establishes **basepoint-displaced reversal ($\chi_{s, 10-h} = \chi_{s-3h, h}$)**, retains **non-associative chiral bracketings**, and dissolves **non-abelian finite-group characters and braid relations** into exact rational algebra.
>
> **Misunderstanding Addressed**: Connecting discrete incidence (`V2`) to residual duality (`V4`), this edge refutes sign-blind and real-slice illusions (`M04`, `M05`, `M12`, `M14`): that unsigned inner products preserve helix chirality ($\Xi_1 > 0 \to \Xi_4 < 0$), and that freezing non-tree graph edges real preserves general multi-loop holonomies ($\det G_{K_4}$ requires full complex $\mathbb{Q}[i]$ cycle covers).

---

## 1. Primitive Axioms

- **Axiom IX.1 (Oriented Three-Minor Chirotope of Ordered Re-Situations):** Given $p$-phase embedding $E_s(x) \in \mathbb{Q}^d$ ($s \in \mathbb{Z}/p\mathbb{Z}$) and nonzero stride $h \in \{1, \dots, p - 1\}$, form displacement vectors from basepoint $s$: $v_k = E_{s + k h}(x) - E_s(x)$ ($k = 1, 2, 3$). The **chirotope** $\chi_{s, h}(x)$ records exact minor sign tuple $\operatorname{sgn}\det(v_1, v_2, v_3)_I \in \{-1, 0, +1\}$ across all $\binom{d}{3}$ ordered coordinate triples $I$.
- **Axiom IX.2 (Ordered Chiral Contact Bracketing):** For binary operation $\mu : X \times X \to X$ on three inputs $(a, b, c)$, retain ordered parenthesization pair $A(a, b, c) = (\mu(\mu(a, b), c),\; \mu(a, \mu(b, c)))$ and all three cyclic commutations rather than collapsing onto an unsigned difference flag.
- **Axiom IX.3 (Exact Non-Commutative Character Inner Product & Central Decomposition):** On any finite group $G$ with irreducible characters $\chi_i$, the rational/cyclotomic inner product $\langle \phi, \psi\rangle_G = \frac{1}{|G|} \sum_{g \in G} \phi(g)\overline{\psi(g)}$ splits class functions orthogonally.
- **Axiom IX.4 (Ordered Strand-Crossing Braid Law):** Adjacent strand exchanges $\sigma_1, \sigma_2$ on three channels satisfy $\sigma_1 \sigma_2 \sigma_1 = \sigma_2 \sigma_1 \sigma_2$ while staying non-commutative ($\sigma_1 \sigma_2 \neq \sigma_2 \sigma_1$).

---

## 2. Universal Laws (Derived With Reasons)

1. **Half-Turn Equipoise Horizon & Distance-Modulated Full-Field Contact Resolution:**
   - On any even-period $p = 2m$ cyclic embedding (canonically $p = 10, m = 5$), half-turn stride $h = m$ sets $s + 2h \equiv s \pmod{2m}$, forcing $E_{s + 2m}(x) = E_s(x) \implies v_2 = 0 \implies \chi_{s, m}(x) = \mathbf{0}$. At $p = 10$ across `128` 7-bit states (`120` 3-minors), stride $h = 5$ merges all `128` words into `1` fiber (`8,128` unresolved pairs), whereas modulating stride by `1` to $h = 4$ or $h = 6$ splits all **`128` singleton classes (`0` unresolved pairs)** — a direct witness that varying separation/stride within a declared scope is what brings contact interactions through ([Universal Transition Connections](../relations/universal_transition_connections_and_relative_offsets.md) §10). *(Reason: any $3 \times 3$ determinant containing zero column $v_2 = 0$ vanishes identically.)*

2. **Basepoint-Displaced Reversal Law (`4` Opposed Pairs + `1` Half-Turn):**
   - Reversing stride $h \mapsto p - h$ traces ordered simplex $(s, s+h, s+2h, s+3h)$ in reverse from displaced basepoint $s' = s - 3h \pmod p$:
     $$\chi_{s,\, p - h}(x) = \chi_{s - 3h,\, h}(x).$$
     At $p = 10$, the `9` nonzero strides form four basepoint-displaced pairs `(1, 9), (2, 8), (3, 7), (4, 6)` plus half-turn horizon `5`; holding $s$ fixed breaks reversal equality. *(Reason: reversing four ordered points is an even permutation $(0, 3)(1, 2)$, conserving signed 3-minor determinant iff basepoint shifts to $s - 3h$.)*

3. **Orientation Refines Magnitude, Chiral Connected Sums & Rotation Conservation:**
   - Across `128` 7-bit states, 9-step minor-mass magnitudes take at most `31` values (co-aliasing at least `97` states), whereas full sign chirotopes resolve all `128/128` states off $h = 5$; phase step $s \mapsto s + 1$ conserves $(+, -, 0)$ counts and $L^1$ minor mass.
   - Conjointly, connected sums $A \# B$ vs. chiral mirror sums $A \# \overline{B}$ produce identical symmetric palindromic polynomials whenever factors are palindromic (`1 - t + t^2` yields `1 - 2t + 3t^2 - 2t^3 + t^4` in both orientations), whereas additive signed chirality obeys $\sigma(A \# B) = \sigma(A) + \sigma(B)$ vs. $\sigma(A \# \overline{B}) = \sigma(A) - \sigma(B)$ (`4` vs. `0` at $\sigma = 2$), separating chiral mirror sums invisibly aliased by symmetric polynomials. *(Reason: coefficient reversal preserves palindromes while reversing spatial orientation negates signed additive chirality.)*

4. **H Closure as Kernel Factorization & Separate Source-System Shell:**
   - Complete 7-bit chirotope $Q$ factors parity checks ($\mathrm{Eq}(Q) \subseteq \mathrm{Eq}(H_7)$) directly without basin assignment; distinct external encodings sharing a 7-bit value stay co-aliased until an explicit `source_system` shell separates `177` typed occurrences from `128` bit patterns (`0x20` vs. `0x60` case seam). *(Reason: total injection onto `128` patterns makes every deterministic check factor through $Q$, while script metadata lives outside the 7-bit word.)*

5. **Finite-Group Character Orthogonality, Orbit Counting, Central Idempotents & Cyclotomic Free Brackets:**
   - Finite group $G$ satisfies $\langle \chi_i, \chi_j \rangle_G = \delta_{ij}$, $\sum_i d_i^2 = |G|$, Burnside orbit count $|X/G| = \frac{1}{|G|} \sum_{g \in G} |\mathrm{Fix}(g)|$, and central idempotents $e_i = \frac{d_i}{|G|}\sum_g \overline{\chi_i(g)}\, g$. Simultaneously, degree-$n$ free-bracket Witt dimensions $W_n(k) = \frac{1}{n}\sum_{d \mid n}\mu(n/d) k^d$ (`(2, 1, 2, 3, 6, 9)` for $k = 2$) satisfy exact product $\prod_{n \ge 1}(1 - t^n)^{-W_n(k)} = (1 - kt)^{-1}$ ([Galois & Number Rings](../relations/galois_sheaves_lie_and_number_rings.md) §2). *(Reason: semisimple Wedderburn splitting gives orthogonal projectors in $\mathbb{Q}[G]$, and log-differentiation of Witt products equates $n$-th terms via $\sum_{d \mid n} d\, W_d(k) = k^n$.)*

6. **Exact Rational Braid Representation:**
   - For all $t \in \mathbb{Q} \setminus \{0, -1\}$, reduced Burau $2 \times 2$ matrices $\sigma_1(t) = \bigl(\begin{smallmatrix} -t & 1 \\ 0 & 1 \end{smallmatrix}\bigr)$ and $\sigma_2(t) = \bigl(\begin{smallmatrix} 1 & 0 \\ t & -t \end{smallmatrix}\bigr)$ satisfy $\sigma_1(t)\sigma_2(t)\sigma_1(t) = \sigma_2(t)\sigma_1(t)\sigma_2(t) = \bigl(\begin{smallmatrix} 0 & -t \\ t^2 & -t^2 \end{smallmatrix}\bigr)$ alongside $\sigma_1(t)\sigma_2(t) \neq \sigma_2(t)\sigma_1(t)$. *(Reason: matrix multiplication holds identically over $\mathbb{Q}[t]$ with distinct diagonal traces in pair products.)*

---

## 3. Structural Obstructions & Impossibility Laws

1. **Half-Turn Horizon Is Equipoise, Not Source Destruction:** Vanishing of all `120` minors at $h = 5$ reflects displaced vector coincidence $v_2 = 0$, never missing source distinctions.
2. **Fixed-Basepoint Reversal Breaks Orientation Covariance:** Testing $\chi_{s, 10 - h}$ against $\chi_{s, h}$ without shifting $s \mapsto s - 3h$ compares unequal simplices and fabricates spurious chirality defects.
3. **Symmetric Gap Erases Chiral Route Attribution:** Collapsing $A(a, b, c) = (\mu(\mu(a, b), c), \mu(a, \mu(b, c)))$ to unordered flags discards which association emitted which output.
4. **Magnitude Summaries Hide Orientation:** Any sign-blind minor-mass scalar merges at least `97/128` local patterns resolved cleanly by signed chirotopes.
5. **Local Value Closure Cannot Separate Equal-Address Scripts:** Recovering all `128` 7-bit integers leaves `49` script pairs inside `177` typed codepoints co-aliased without a `source_system` shell.

---

## 4. Canonical Minimal Realizations & Exact Witnesses

- **10-Phase Chirotope Witness:** Embedding $E_s(x) = (c_{7,10}(s + j)\cdot \mathrm{bit}_j(x))_{j=0}^9$ vanishes at $h = 5$ (`8,128` pairs tied) and resolves `128/128` at $h = 4, 6$ obeying $\chi_{s, 6}(x) = \chi_{(s + 8) \bmod 10, 4}(x)$.
- **$S_3$ Character & Orbit Witness:** Classes `1 (1), (12) (3), (123) (2)` with rows `(1, 1, 1), (1, -1, 1), (2, 0, -1)` satisfy $\sum d_i^2 = 6$ and emit exact rational central idempotents.
- **Rational Braid Witness:** At $t = 2$, triple products equal $\bigl(\begin{smallmatrix} 0 & -2 \\ 4 & -4 \end{smallmatrix}\bigr)$ while pair products $\bigl(\begin{smallmatrix} -2 & -2 \\ 2 & -2 \end{smallmatrix}\bigr)$ and $\bigl(\begin{smallmatrix} -2 & 1 \\ -4 & 0 \end{smallmatrix}\bigr)$ diverge.
- **Borsten–Fano Octonion Associator Witness:** Oriented Fano lines `((1,2,3), (1,4,5), (1,6,7), (2,4,6), (2,7,5), (3,7,4), (3,6,5))` give $[e_1, e_2, e_3] = 0$ on Fano lines and $[e_1, e_2, e_4] = -2 e_7$ off Fano lines ([Codes & Trace Algebra](../relations/codes_trace_algebra_and_combinatorics.md) §6).

---

## 5. Applied Operational Procedures (How to Use Face IX)

1. **Escape Half-Turn Blind Horizons:** Step one stride off half-turn $h = m$ to $h = m \pm 1$ and track full signed chirotope tuples rather than absolute magnitudes.
2. **Test Genuine Chiral Asymmetry:** Transport $s \mapsto (s - 3h) \bmod p$ before comparing $\chi_{s, p - h}$ against $\chi_{s - 3h, h}$.
3. **Preserve Non-Associative Route Provenance:** Output ordered pairs $(\mu(\mu(a, b), c), \mu(a, \mu(b, c)))$ instead of binary difference flags.
4. **Decompose Non-Abelian Group Actions:** Verify $\langle \chi_i, \chi_j\rangle_G = \delta_{ij}$, construct central rational idempotents $e_i$, and count orbits via $\frac{1}{|G|}\sum_g |\mathrm{Fix}(g)|$.
5. **Verify Strand Coherence Over $\mathbb{Q}$:** Check $\sigma_1 \sigma_2 \sigma_1 = \sigma_2 \sigma_1 \sigma_2$ alongside $\sigma_1 \sigma_2 \neq \sigma_2 \sigma_1$ identically in $\mathbb{Q}$.

---

## 6. Symmetric $K_6$ Reproduction & Implications Between Faces (`Edge (V2, V4)` — 4 Triangles, 8 Links)

Face IX guards the seam where orientation, stride, and non-commutativity enter discrete structures: a vanishing half-turn determinant ($h = 5$) is not source emptiness, and reversing direction without shifting the basepoint ($s \mapsto s - 3h$) manufactures false asymmetry:

- **$\to$ Core Retraction ([Face II](discrete_incidence.md) & [Face IV](residual_closure.md)):** Seat puncture signs, 3-minor chirotopes, octonion associators, and braid/character idempotents connect discrete packing (`Face II`) directly to non-commuting path independence (`Face IV`), separating genuine chiral obstruction from sign-blind magnitude collapse.
- **$\to$ Symmetric $K_6$ Triangle Incidence (`15` Faces, `4` Triangles / `8` Neighbors per Edge):** As edge `(V2, V4)` of $K_6$, Face IX closes four opposite triangles:
  - **`V0` triangle:** [Face II](discrete_incidence.md) `(V0, V2)` $\leftrightarrow$ [Face IV](residual_closure.md) `(V0, V4)` — oriented bracketing and non-commutative closure stop unsigned summaries from erasing route provenance;
  - **`V1` triangle:** [Face V](source_substantiation.md) `(V1, V2)` $\leftrightarrow$ [Face VIII](paired_evidence_and_exclusion.md) `(V1, V4)` — `10`-phase chirotope sweeps and directional pressure asymmetry expose how stride `h = 4, 6` recovers all `128` states hidden at `h = 5`;
  - **`V3` triangle:** [Face VII](toric_phase_interworking.md) `(V2, V3)` $\leftrightarrow$ [Face X](terminal_return_and_continuation.md) `(V3, V4)` — affine torus reversal ($t \mapsto 13 t + 27$) connects finite chiral flips to open continuation of surviving alias fibers;
  - **`V5` triangle:** [Face XIII](certified_archimedean_completion.md) `(V2, V5)` $\leftrightarrow$ [Face XV](typed_categories_and_functoriality.md) `(V4, V5)` — separating the `source_system` shell from 7-bit values protects cross-script transport (`0x20` vs. `0x60`) from silent codepoint aliasing.
