# Algebraic Laurent Residues in $\mathbb{Q}(z)$, Möbius Cross-Ratios & Harmonic Uncertainty

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) · [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) · [`Toric Interworking`](../axioms/toric_phase_interworking.md) · Terminology: [Fourier Support & Divisors](../terminology/GLOSSARY.md) (`TR13`, `TR14`, `TR141`) · Companion Engine: `ComplexAndHarmonicAnalysisEngine` (`--audit-analysis-and-pde`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Contour integrals, conformal maps, and uncertainty bounds are frequently assumed to depend on transcendental path integration and floating-point arithmetic. Over rational functions $\mathbb{Q}(z)$, Gaussian rationals $\mathbb{Q}[i]$, and exact cyclotomic rings $\mathbb{Q}(\zeta_N)$, Laurent residues, Argument Principle zero-pole counts, four-point Möbius invariants, Poisson subgrid dualities, and tight Donoho–Stark support floors all hold exactly as finite algebraic identities.

## 1. Algebraic Laurent Residues in $\mathbb{Q}(z)$ & Logarithmic-Derivative Valuations

**Generating Core Faces**: [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`).

Let $f(z) = P(z)/Q(z) \in \mathbb{Q}(z)$ be a rational function with a finite pole $z_0 \in \mathbb{Q}$ of exact multiplicity $m \ge 1$, so $Q(z) = (z - z_0)^m Q_{\mathrm{rest}}(z)$ with $Q_{\mathrm{rest}}(z_0) \neq 0$.

1. **Exact Jet Extraction Modulo $(z - z_0)^m$ (Zero Quadrature):** Substituting $h = z - z_0$, expand both numerator $P(z_0 + h)$ and nonvanishing denominator $Q_{\mathrm{rest}}(z_0 + h)$ as polynomials in $h$ and invert $Q_{\mathrm{rest}}(z_0 + h)$ term-by-term inside the truncated power-series ring $\mathbb{Q}[h]/(h^m)$ (possible without roots because $Q_{\mathrm{rest}}(z_0) \neq 0$). The exact residue equals the coefficient of $h^{m-1}$:
   $$\operatorname{Res}_{z = z_0} f(z) = [h^{m-1}] \left(\frac{P(z_0 + h)}{Q_{\mathrm{rest}}(z_0 + h)} \bmod h^m\right) \in \mathbb{Q}.$$
   Never assume a first-order limit $(z - z_0)f(z)$ extracts the residue at multiplicity $m \ge 2$: higher-order poles carry residue information strictly in derivatives up to order $m - 1$.
2. **Global Projective Residue Conservation & Formal Valuation Residues:** Including the point at infinity via $\operatorname{Res}_{z = \infty} f(z) = -\operatorname{Res}_{w = 0}\bigl(w^{-2} f(1/w)\bigr)$, total residue across $\mathbb{P}^1(\mathbb{Q})$ sums identically to zero: $\sum_{z \in \mathbb{P}^1} \operatorname{Res}_{z}(f) = 0$. For any nonzero formal two-sided series $g(z) = c_v z^v + c_{v+1} z^{v+1} + \dots$ ($c_v \neq 0$, $v \in \mathbb{Z}$, [`Face VI`](../axioms/sectioned_quotient_folds.md)), its logarithmic derivative obeys
   $$\operatorname{Res}_{z = 0}\!\left(\frac{g'(z)}{g(z)}\right) = v,$$
   recovering exact signed multiplicity $Z - P$ (`zeros minus poles`) to the integer (Cauchy Argument Principle) purely algebraically, while codimension-$2$ punctures in $n \ge 2$ variables separate isolated removable singularities from divisor poles (Hartogs–Bochner separation).

- **Reason:** Multiplying $f(z_0 + h) = h^{-m} A(h)$ by $h^m$ aligns $[h^{-1}]f(z_0 + h)$ identically with $[h^{m-1}]A(h)$, avoiding all numerical contour paths; factoring $g(z) = z^v u(z)$ with invertible unit $u(0) \neq 0$ splits $g'/g = v z^{-1} + u'/u$ with regular tail $u'/u$.
- **Space Bridged:** Bridges analytic contour quadrature and exact truncated jet arithmetic in $\mathbb{Q}[h]/(h^m)$, preserving higher-order pole residues, projective balance at $\infty$, and exact integer zero-pole valuations.
- **Failing Twin:** Truncating a double-pole jet ($m = 2$) at order $h^0$ computes $[h^0]A(h)$ instead of $[h^1]A(h)$, misreporting $\operatorname{Res} = 0$ on $1/(z - 1)^2 + 1/(z - 1)$ (`true = 1`), or dropping $\operatorname{Res}_{z=\infty}$ from projective balance ($\sum_{\mathrm{finite}} = -\operatorname{Res}_\infty \neq 0$).

---

## 2. Exact $\mathbb{Q}[i]$ Möbius Cross-Ratios & Three-Trial Rational Inversion

**Generating Core Faces**: [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`, Law 2), [`Sectioned Quotient Folds`](../axioms/sectioned_quotient_folds.md) (`Face VI`).

Every non-degenerate fractional linear map $T(z) = \frac{a z + b}{c z + d}$ with coefficients in $\mathbb{Q}[i]$ and determinant $\det(T) = a d - b c \neq 0$ forms an invertible group under composition acting on $\mathbb{P}^1(\mathbb{Q}[i])$.

1. **Exact Four-Point Cross-Ratio Invariance in $\mathbb{Q}[i]$:** For any four distinct points $z_1, z_2, z_3, z_4 \in \mathbb{Q}[i]$, the cross-ratio
   $$[z_1, z_2; z_3, z_4] := \frac{(z_1 - z_3)(z_2 - z_4)}{(z_1 - z_4)(z_2 - z_3)} \in \mathbb{Q}[i]$$
   is conserved identically under every non-singular Möbius map: $[T(z_1), T(z_2); T(z_3), T(z_4)] = [z_1, z_2; z_3, z_4]$ with zero irrational square roots or floating-point phase rounding.
2. **One-Step Three-Trial Rational Law Inversion:** Because cross-ratio invariance removes all unknown parameters $(a, b, c, d)$ simultaneously, any unknown rational fractional-linear sensor or calibration law $y = \frac{a x + b}{c x + d}$ is inverted in **one exact algebraic step** from any three distinct input–output calibration pairs $(x_1, y_1), (x_2, y_2), (x_3, y_3)$:
   $$[x, x_1; x_2, x_3] = [T, y_1; y_2, y_3] \implies x(T) \in \mathbb{Q},$$
   directly extracting the singularity pole $x_{\mathrm{pole}} = -d/c$ (where $T \to \infty$) and far-field asymptote $y_\infty = a/c$ (where $x \to \infty$) without iterative solver loops.

- **Reason:** Because $T(z_j) - T(z_k) = \frac{(a d - b c)(z_j - z_k)}{(c z_j + d)(c z_k + d)}$, every common denominator $(c z_m + d)$ and common numerator factor $(ad - bc) \neq 0$ cancels pairwise between top and bottom of the four-point ratio.
- **Space Bridged:** Bridges projective fractional-linear transformations in $\mathbb{Q}[i]$ and three-trial rational sensor calibration without iterative parameter fitting or floating-point phase rounding.
- **Failing Twin:** Applying a singular matrix ($ad - bc = 0$, e.g., $a=1, b=2, c=2, d=4$) maps every point onto the single constant value $1/2$, collapsing distinct cross-ratios to `0/0` undefined; permuting point indices asymmetrically breaks cross-ratio equality.

---

## 3. Cyclotomic DFT Parseval Conservation & Subgroup Poisson Summation

**Generating Core Faces**: [`Toric Interworking`](../axioms/toric_phase_interworking.md) (`Face VII`), [`Discrete Incidence`](../axioms/discrete_incidence.md) (`Face II`).

On the finite cyclic group $\mathbb{Z}/N\mathbb{Z}$ ($N \ge 1$), let $\zeta_N$ denote a primitive $N$-th root of unity realized algebraically over the exact cyclotomic field $\mathbb{Q}[t]/(\Phi_N(t))$ (requiring zero floating-point cosines or sines). For signal $x : \mathbb{Z}/N\mathbb{Z} \to \mathbb{Q}$, define the forward DFT $\widehat{x}_\xi = \sum_{k=0}^{N-1} x_k\,\zeta_N^{-k\xi}$.

1. **Exact Cyclotomic Parseval Conservation:** Using complex conjugation $\overline{\zeta_N} = \zeta_N^{-1} = \zeta_N^{N-1}$ inside $\mathbb{Q}(\zeta_N)$:
   $$N \sum_{k=0}^{N-1} |x_k|^2 = \sum_{\xi=0}^{N-1} |\widehat{x}_\xi|^2 \in \mathbb{Q}.$$
   Energy conservation holds as an exact polynomial identity modulo $\Phi_N(t)$ with zero rounding accumulation across arbitrary transforms and inverse reconstructions $x_k = \frac{1}{N}\sum_\xi \widehat{x}_\xi \zeta_N^{k\xi}$.
2. **Exact Subgroup Decimation Poisson Summation:** Whenever subgroup stride $M$ divides $N$ ($N = M Q$), summing spatial samples on every $M$-th grid coordinate isolates the dual orthogonal subgroup $(N/M)\mathbb{Z}/N\mathbb{Z} = Q\mathbb{Z}/N\mathbb{Z}$ in frequency:
   $$\sum_{j=0}^{Q-1} x_{j M} = \frac{1}{M} \sum_{r=0}^{M-1} \widehat{x}_{r Q}.$$
   Coarse spatial subsampling folds dual frequencies onto exact cosets of $Q\mathbb{Z}/N\mathbb{Z}$ rather than truncating higher frequencies away.

- **Reason:** Because character orthogonality $\sum_{\xi=0}^{N-1} \zeta_N^{(j - k)\xi} = N\,\delta_{j, k}$ and $\sum_{r=0}^{M-1} \zeta_N^{-k r Q} = M\,\mathbf{1}[M \mid k]$ hold identically in the quotient polynomial ring $\mathbb{Q}[t]/(\Phi_N(t))$, every cross term annihilates algebraically without approximate quadrature.
- **Space Bridged:** Bridges spatial subgroup decimation ($M \mid N$) and dual frequency coset folding in $\mathbb{Q}[t]/(\Phi_N(t))$ with exact Parseval conservation and zero trigonometric rounding.
- **Failing Twin:** Applying subgroup Poisson summation at a non-dividing stride ($M \nmid N$, e.g., $M = 3$ on $N = 8$) breaks subgroup closure in $\mathbb{Z}/N\mathbb{Z}$, leaving non-cancelling boundary remainder terms where $Q = N/M \notin \mathbb{Z}$.

---

## 4. Donoho–Stark Discrete Support Uncertainty & Subgroup Picket Fences

**Generating Core Faces**: [`Partial-Offset Continuum`](../axioms/partial_offset_continuum.md) (`Face III`), [`Toric Interworking`](../axioms/toric_phase_interworking.md) (`Face VII`).

A common misconception suggests that a sufficiently tailored non-zero finite signal can stay narrowly localized in both space and frequency simultaneously. For finite cyclic groups, sparsity obeys an unbreakable discrete cardinality floor.

1. **Donoho–Stark Discrete Support Uncertainty Floor:** For every nonzero signal $x : \mathbb{Z}/N\mathbb{Z} \to \mathbb{Q}(\zeta_N)$ ($x \not\equiv 0$), let $|\operatorname{supp}(x)| = |\{k : x_k \neq 0\}|$ and $|\operatorname{supp}(\widehat{x})| = |\{\xi : \widehat{x}_\xi \neq 0\}|$ count nonzero coordinates in space and frequency respectively. Then unconditionally:
   $$\lvert \operatorname{supp}(x) \rvert \cdot \lvert \operatorname{supp}(\widehat{x}) \rvert \ge N.$$
   For prime $N = p$, even stricter Chebotarëv matrix non-singularity forces every $|\operatorname{supp}(x)| \times |\operatorname{supp}(\widehat{x})|$ Fourier minor nonzero, making $|\operatorname{supp}(x)| + |\operatorname{supp}(\widehat{x})| \ge p + 1$.
2. **Exact Extremizer Characterization (Subgroup Picket Fences):** Equality $|\operatorname{supp}(x)|\cdot|\operatorname{supp}(\widehat{x})| = N$ holds **if and only if** $x$ is a constant-amplitude scalar multiple (modulated by a single character) of an indicator on a translate $k_0 + d\mathbb{Z}/N\mathbb{Z}$ ($d \mid N$): space support $N/d$ pairs with frequency support $d$. Generic single-coordinate impulses ($|\operatorname{supp}(x)| = 1$) saturate $1 \cdot N = N$ by exploding completely flat across all $N$ frequencies.

- **Reason:** Choosing $k_0 \in \operatorname{supp}(x)$ ensures $|\widehat{x}_\xi| \le \|x\|_1$ while Cauchy–Schwarz yields $\|x\|_2^2 \le \|x\|_1 \|x\|_\infty$; combining with Parseval gives $N \|x\|_2^2 = \|\widehat{x}\|_2^2 \le |\operatorname{supp}(\widehat{x})| \|x\|_1^2 \le |\operatorname{supp}(\widehat{x})| |\operatorname{supp}(x)| \|x\|_2^2$, cancelling $\|x\|_2^2 > 0$ iff $x \neq 0$ and forcing equality exclusively on uniform subgroup cosets.
- **Space Bridged:** Bridges finite spatial sparsity and frequency support via the Donoho–Stark floor $|\operatorname{supp}(x)|\cdot|\operatorname{supp}(\widehat{x})| \ge N$ and its exact subgroup picket-fence extremizers.
- **Failing Twin:** Evaluating $|\operatorname{supp}(x)| \cdot |\operatorname{supp}(\widehat{x})| \ge N$ on the zero vector ($0 \ge N$ fails vacuity) or dropping frequency rows from the $N \times N$ character matrix into a rank-deficient punctured submatrix allows $|\operatorname{supp}(x)| \cdot |\operatorname{supp}(\widehat{x})| < N$ falsely.
