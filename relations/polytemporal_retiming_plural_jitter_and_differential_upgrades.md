# Polytemporal Retiming, Plural Jitter & Differential Syndrome Upgrades

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md) · [`Residual Closure`](../axioms/residual_closure.md) · [`Terminal Return`](../axioms/terminal_return_and_continuation.md) · [`Typed Functors`](../axioms/typed_categories_and_functoriality.md) · Terminology: [Codes, Chirality & Plural Jitter](../terminology/GLOSSARY.md) (`TR41`–`TR180`) · Cross-Links: [Finite Geometry](finite_geometry_and_cyclic_transfers.md) · [Codes & Trace Algebra](codes_trace_algebra_and_combinatorics.md) · [Silicon Bit Routing](silicon_bit_routing_and_carriers.md) · [Time, Timing & Choreography](time_timing_rhythm_and_coupled_choreography.md) · Companion Engine: `DifferentialSyndromeAndRetimingEngine`, `TemporalRhythmAndChoreographyEngine` (`--audit-differential-upgrades`, `--audit-timing-rhythm`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Does a zero syndrome mean that nothing moved? An entire codeword can change. Does a return to time zero erase every intermediate discrepancy? The answer depends on which contacts share a reference. The [program](../pure_relations/timing_rhythm_and_differentials.py) keeps the two questions separate. Run `python3 -B -m pure_relations --audit-differential-upgrades default`.

## 1. Five-Layer Canonical $RM(1,3)$ Hierarchy, 32,640 Rescue & Dual CRC-32 Pulse

1. **Canonical Self-Dual $RM(1,3)$ vs. Bit-Permuted Twin & 128 Horizon Charts:**
   - The canonical extended Hamming code $RM(1, 3) \subset \mathbb{F}_2^8$ is self-dual with check/generator rows `(0xFF, 0xAA, 0xCC, 0xF0)` (spanning `0x0F, 0x33, 0x55, 0x96`). Puncturing bit $0$ yields the 16-word kernel $\ker(\mathtt{0x55}, \mathtt{0x66}, \mathtt{0x78}) = [7, 4, 3]_2$, whereas bit-permuted Turyn companion code `span(0x8E, 0x4D, 0x2B, 0x17)` occupies a distinct subspace while sharing invariance under all eight XOR coordinate relabelings $\tau_h(i) = i \oplus h$ ($16 \text{ codewords} \times 8 \text{ horizons} = 128 \text{ charts}$).
2. **When does addition look like XOR?** On seven bits let $s$ XOR the labels of the selected positions. The word $c=((u+v)\bmod128)\oplus u\oplus v$ consists of the seven incoming carries, low bit zero. Thus $s((u+v)\bmod128)=s(u)\oplus s(v)$ exactly when $c$ belongs to the code. Take $1+15=16$. The carry word 30 is a nonzero codeword.

   Count the pairs giving each $c$. At each of the first six bits, three input pairs keep the current carry and one changes it. Both top bits are free because the carry out is unobserved. A word with $j$ changes between consecutive bits therefore has $4\cdot3^{6-j}$ pairs. Summing over the eight possible codewords with low bit zero gives 4,480 agreements among $128^2$ ordered inputs. Of those, $4\cdot3^6=2916$ have no internal carry. The other 1,564 do. The [59 failures in 64 trials](../pure_relations/verify.py) in D09 concern $u-2v+(u\oplus v)$ on **three-bit** inputs. They count a different operation.

3. **What can we recover?** For seven bits a single flip gives its position. A double flip gives the XOR of two positions. Applying that same double change again restores the old syndrome. In eight bits seven of the 28 double flips touch position zero. The other 21 do not. Each pair preserves total parity and changes the three check bits as a group. The two observations together distinguish a double flip from zero or one flip if no more than two bits changed.

   For each even transmitted byte, compare all 255 different received bytes. Exactly 15 of those changes are nonzero codewords and pass the syndrome check. One chosen representative per nonzero syndrome corrects only 15 of the changes. Retain also the bits at positions $3,5,6,7$ counting from zero. The other four check columns, at $0,1,2,4$, are independent. From the changes of the four retained bits and four check bits solve for the whole difference. All $128\cdot255=32640$ transitions are recoverable **given those differences**. The received byte by itself cannot provide them.

   The program also tests this inverse on 16 reference codewords paired with 256 bytes. These 4,096 pairs and the 4,096 Golay words in §2 have different meanings.

4. **A separate byte-order check.** Denote the forward and reversed IEEE polynomial results by $f,a$ and the forward Castagnoli result by $g$. The identity $(f\oplus a)\oplus(f\oplus g)=a\oplus g$ holds for arbitrary values. It cannot detect an incorrect implementation. At equal lengths the affine convention gives $\mathrm{crc}(x\oplus y)=\mathrm{crc}(x)\oplus\mathrm{crc}(y)\oplus\mathrm{crc}(0)$.

- **Reason:** The carry word is exactly the discrepancy between the two sums. The four additional positions separate every pair in the kernel. [Compare the observed channels](../axioms/residual_closure.md).
- **Space Bridged:** The syndrome alone misses 1,920 nonzero changes. Choosing one correction per syndrome misses 30,720. Retaining the additional differences solves a different decoding problem.
- **Failing Twin:** A palindrome and its reverse agree. Agreement of a fixed-width report alone cannot certify a palindrome. The linear difference of forward and reversed $n$-byte checks has rank at most 32. For $\lfloor n/2\rfloor>4$ the kernel has dimension at least $8n-32$, larger than the $8\lceil n/2\rceil$-dimensional palindrome space.

---

## 2. Turyn $[24, 12, 8]$ Golay Lift & 420-Move Gap-Aligned Boundary Derivative

1. **Twinned Turyn $[24, 12, 8]$ Golay Lift vs. Same-Code Collapse:**
   - Gluing reversed twin $[8, 4, 4]$ subcodes $C_A = \mathrm{span}(\mathtt{0x8E}, \mathtt{0x4D}, \mathtt{0x2B}, \mathtt{0x17})$ and $C_B = \mathrm{span}(\mathtt{0x1E}, \mathtt{0x8D}, \mathtt{0x4B}, \mathtt{0x27})$ ($|C_A \cap C_B| = 2$) via $(b \oplus x,\, c \oplus x,\, b \oplus c \oplus x)$ ($b, c \in C_B$, $x \in C_A$) constructs all `4,096` codewords of the extended binary Golay code $[24, 12, 8]$ with minimum nonzero Hamming weight $d_{\min} = 8$.
2. **420-Move Gap-Aligned Kernel Insertion & Addressed Boundary Derivative:**
   - For prefix XOR $P_i$, the reading $P_i\oplus P_{i-1}$ with $P_{-1}=0$ recovers the byte at $i$. A flip at index 1 of a four-byte stream affects prefixes 1 through 3 but only one recovered byte. The streams $(65,66)$ and $(66,65)$ have equal terminal XOR. Now XOR the same nonzero seven-bit codeword into positions $k<l$ of `PRESENTS`. All $15\binom82=420$ choices preserve the terminal XOR and every prefix syndrome. Exactly the prefixes in $[k,l)$ change. The difference of the two recovered byte sequences gives the chosen word at **both** ends. Two toggles at the same position cancel. To see them, preserve the value between them.

- **Reason:** Zero-syndrome kernel bytes pass linear parity readers unseen and interior pairs telescope out of terminal prefix XORs until addressed first-difference operators extract local jump support ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Residual Closure`](../axioms/residual_closure.md); see [`Codes & Trace Algebra`](codes_trace_algebra_and_combinatorics.md)).
- **Space Bridged:** Bridges twinned $[8, 4, 4]$ Turyn gluing onto Golay $[24, 12, 8]$ ($d_{\min} = 8$) and terminal prefix-XOR blindness vs. addressed boundary derivatives across all `420` kernel-byte insertions.
- **Failing Twin:** Filling all three Turyn blocks with one subcode $C_A$ creates weight-4 codewords such as $(x, 0, 0)$ ($d_{\min} = 4 < 8$), and terminal XOR checks miss all `420` kernel-byte pair insertions.

---

## 3. Plural Jitter, Whole Display Ablation, Schur Minors & Exact Pseudoinverse

1. **Which contacts can share one origin?** Let $d_i$ be the difference between an observed gap and its reference gap. Put $S_0=0$, $S_k=\sum_{i=1}^k d_i$. Errors $e_k=e_0+S_k$ all fit $[-J,J]$ exactly when $\max S_k-\min S_k\le2J$. Indeed $e_0$ must lie between $-J-\min S_k$ and $J-\max S_k$. For the sequence $(1,-1,1,-1,0)$ the least $J$ is $1/2$. Five gaps each displaced by 2 need $J=5$. A finite excess rules out the proposed bound. A permanent drift requires a continuing law. [Compare how the next admissible arrival is determined](https://github.com/TheCosmicPattern/exact-residuals/blob/main/docs/PROOFS_AND_PLAYBOOKS.md).

2. **Which phase was kept?** At integer steps $n$, the phases $n$ and $11n/10$ agree modulo one every ten steps. Within 1 through 24 they meet at 10 and 20. The full differences there are one and two. A codeword displacement such as 7 instead keeps a binary syndrome at zero. A timestamp need not accompany either observation.

3. **Which input enters the calculation?** In the six-row `Whole`, let $p=1/4+m$ with medium term $m$ equal to zero or $3/4$. Vary the display offset $d$ among $0,3/2,7/2$ at each value. The medium fixes $p$ and leaves $p+d$ open. Removing the medium leaves even $p$ open. This is a property of the defined outputs.

4. **What changes when the predictors share a target?** Give two orthogonal unit predictors the same correlation $4/5$ with the target. The three principal determinants of order two are $9/25,9/25,1$. The joint determinant is $-7/25$. Reversing both coupling signs changes none of these values. Replace both magnitudes by $1/2$ and the joint determinant becomes $1/2$. The [same residuals with more predictors](../shipping_pack/F1_16_LIES.md#how-many-signals-were-actually-tested) refer to matrices of different orders.

   For a singular covariance $C=uu^\top$, $u=(1,2)^\top$, the pseudoinverse $C^+=C/25$ makes $CC^+$ the projection onto the span of $u$. The regularized fit $C(C^2+I)^{-1}C$ multiplies that span by $25/26$ and still kills $(-2,1)^\top$. A loss of amplitude within the range does not create a component in the nullspace.

- **Reason:** Shifting one origin moves every error together. Changing a display affects an output only through its definition. Matrix feasibility depends on the complete proposal.
- **Space Bridged:** The signed differences, the covariance and the hidden state each determine the alternatives of a specific observation.
- **Failing Twin:** At $J=2$, the gaps $(3,-6,3)$ give a total of zero and each partial sum has magnitude at most four. Yet the two interior sums differ by six, ruling out every common origin.

---

## 4. Schuchman Dither, `SIGMA-then-DELTA` & Three-Way Delayed Sign-Flip Flush

1. **Which operation was tested?** Across all $128^2$ pairs the seven-bit identity $(x\oplus k)\oplus k=x$ recovers the word given the key. This calculation alone makes no distributional assertion about quantization noise.

   In the separate feedback example add $x$ to $v$, emit $y=1$ at or above $1/2$, $-1$ at or below $-1/2$ and zero otherwise. Subtract $y$. For $|x|\le1$ and $|v_0|\le1/2$, the new state stays in $[-1/2,1/2]$ by the three cases. The signed cumulative error is $v_n-v_0$, so its magnitude is at most one. Compare the positive $3/7$ run from $1/7$ with the run from $1/5$ switching from $3/7$ to $-2/5$. Without feedback 70 inputs of $3/7$ accumulate to 30.

2. **Which proposal enters the delay buffer?** Start with $e_0=540$ and four zeros. Pop the oldest value $u$, append the current $e$ and propose $p=e-\mathrm{trunc}(17u/25)$, truncating toward zero even for negative inputs. When clearing is enabled and $pe<0$, clear the buffer and retain $e$ in place of $p$. When contraction is enabled multiply the selected value by $5/6$ and truncate toward zero.

   After 48 steps the absolute results are 2,470 for contraction alone, 7 for clearing alone and zero for both, with five clears in the combined trial. The separate untruncated recurrence with neither intervention exceeds 5,000 in magnitude during the trial.
3. **Numerical Semigroup $\langle 7, 10 \rangle$ vs. Constant-Grain Greedy Dispatch Control:**
   - Semigroup $\langle 7, 10 \rangle$ has Frobenius number $g(7, 10) = 53$ and Sylvester gap count $\Sigma(7, 10) = 27$ (central antisymmetry $P(v) + P(53 - v) = 1$ in [`Codes & Trace Algebra`](codes_trace_algebra_and_combinatorics.md) §5). Greedy load balancing over paired targets achieves low skew (`21/20 < 23/20`) even on uniform grain size `8`, blocking false attribution of generic greedy balance to $\langle 7, 10 \rangle$ Frobenius symmetry.

- **Reason:** A sign change triggers a choice of which value to retain. Both the order of operations and the retained value enter the next proposal.
- **Space Bridged:** Exact recovery, bounded feedback error and balancing two work queues require different tests.
- **Failing Twin:** Doubling the unipolar input sum instead of applying feedback gives an excess of six over fourteen samples. Using the constant grain of eight in the load trial still gives $21/20$. The bound alone cannot identify a semigroup rule.

---

## 5. Single-Bit Coset Peak, Pythagorean Helix Chirality & Unit-Order Identities

1. **Exhaustive Coset-Leader Decoding Peak & Triadic Dissent:**
   - For each of 16 codewords try all 128 errors. At each weight from zero to seven count **nonzero changes repaired** relative to the number of trials at that weight. The fractions are $(0,1,0,0,0,0,0,0)$. If unchanged words also count as successful, the first entry becomes one. Toggling `0x80` twice restores all 256 bytes, while the XOR of `0x12,0x34,0x3F` is `0x19`.
2. **Pythagorean Constant-Torsion Helix Tumbling ($\Xi_h$) & Four Unequal Transformations:**
   - Under rational rotation $R = \frac{1}{5}\bigl(\begin{smallmatrix} 3 & -4 \\ 4 & 3 \end{smallmatrix}\bigr)$ along integer helix $\gamma(k) = (x_k, y_k, k) \in \mathbb{Q}^3$, the 4-point determinant
     $$\Xi_h[\gamma](t) = \det\bigl(\gamma(t + h) - \gamma(t),\; \gamma(t + 2h) - \gamma(t),\; \gamma(t + 3h) - \gamma(t)\bigr)$$
     is independent of $t$ because translating the parameter applies a rotation and translation to all four points. Put $(x_h,y_h)=R^h(1,0)$. Subtract consecutive columns to use successive step vectors, then subtract the first step from the other two. The determinant becomes $h$ times a planar area. Each planar step has squared length $2(1-x_h)$ and the next is its rotation by $R^h$. Expanding gives $\Xi_h=4h\,y_h(1-x_h)^2$. The signs follow the sampled sine. Strides 1 and 3 give $64/125$ and $30921792/1953125$. Stride 4 gives $-7134511104/244140625$. Reflection of the second coordinate reverses the sign. Parameter reversal preserves it by changing both $h$ and $y_h$. Exchanging two columns reverses it without moving any point. None of these choices specifies a physical clock.
3. **Unit-Group Order-Census Identities ($J_{\mathrm{closed}}, J_{\mathrm{open}}$) & Composite Counterexample:**
   - Across reduced residues modulo $n$ ($2 \le n \le 30$) up to Carmichael exponent $\lambda(n)$ with element-order counts $r_n(k) = |\{a \in (\mathbb{Z}/n\mathbb{Z})^\times : \mathrm{ord}_n(a) = k\}|$, total open-path variation $J_{\mathrm{open}}(n) = \sum_{k=1}^{\lambda(n)-1} |r_n(k+1) - r_n(k)|$ and closed-cycle variation $J_{\mathrm{closed}}(n) = J_{\mathrm{open}}(n) + r_n(1) + r_n(\lambda(n))$ obey
     $$J_{\mathrm{closed}}(n) = 2\varphi(n) - 2\sum_{k=1}^{\lambda(n)-1} \min\bigl(r_n(k),\, r_n(k+1)\bigr) \in 2\mathbb{Z}, \qquad J_{\mathrm{closed}}(n) - J_{\mathrm{open}}(n) - 1 = r_n(\lambda(n)),$$
     yielding `(2, 2, 2, 6, 2, 8, 6, 8, 6, 18, 6, 16)` ($2 \le n \le 13$). On odd primes $p$, maximal elements satisfy $r_p(p - 1) = \varphi(p - 1)$, whereas non-cyclic modulus $n = 8$ breaks both prime relations (`r_8(2) = 3 != phi(2) = 1` and `r_8(7) = 0 != phi(7) = 6`), while `Whole` preserves contrast fibers `(+4, -4)` with defect `2` prior to pooling.

- **Reason:** Discrete step size $h$ aliases helical angular rotation past $\pi$, reversing oriented simplex volume without varying local torsion; $r_n(1) = 1$ bridges $J_{\mathrm{open}}(n)$ to $J_{\mathrm{closed}}(n)$ identically ([`Discrete Incidence`](../axioms/discrete_incidence.md), [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md); see [`Finite Geometry`](finite_geometry_and_cyclic_transfers.md)).
- **Space Bridged:** Bridges single-bit `[7, 4, 3]_2` coset decoding peaks, discrete-stride helical chirality inversion ($\Xi_1 > 0$ vs. $\Xi_4 < 0$), and cyclic vs. non-cyclic unit-group order variation ($J_{\mathrm{closed}} - J_{\mathrm{open}} - 1 = r_n(\lambda(n))$).
- **Failing Twin:** Using unsigned dot products to separate mirror chirality, equating constant differential torsion with constant signed $\Xi_h$ across strides, or applying $r_p(d) = \varphi(d)$ to non-cyclic $n = 8$ at $d = 2$ (`3 != 1`) or $d = 7$ (`0 != 6`) fails immediately.
