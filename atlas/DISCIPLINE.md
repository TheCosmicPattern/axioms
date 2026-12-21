# Implementation, Proof-Precedence & Relation-Naming Protocol

> **Context Header** · Stratum: `GS Atlas & Protocol` · Anchors: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Terminology Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) · [Theorem Atlas](THEOREM_ATLAS.md) · [Open Frontiers](OPEN_FRONTIERS.md)

---

> **Purpose**: Standing mathematical, epistemic, terminology, and software discipline for deriving, auditing, and executing exact relational, packing, rational-continuum, ASCII-boundary, physical-incidence, and residual-closure structures without floating-point drift, quadratic blowups, premature locality collapse, chronological bleed, or vacuous checks.

1. **Match the proof to its domain.** Exhaustion proves a finite claim when every admissible case is represented and the property is checked in each case. To extend it to a larger domain, prove coverage and preservation under the reduction, or give a proof there directly. A counterexample found while exploring a finite range can already refute an unrestricted claim.

2. **Three-Value Epistemic Provenance Typing.** Tag every quantitative claim unambiguously as:
   - `DERIVED` — a proof establishes the claim on the stated domain;
   - `MEASUREMENT` — an exact datum at stated arguments (never used as evidence for an unproved universal claim);
   - `UNRESOLVED` — an exact residual retained in the active frontier.
   Keep ordinary-language `CHART` expositions clearly distinct from formal `OBJECT` proofs.

3. **What survives a change of representation?**
   - Prove conservation or closure for the operations and domain in use. An identity, factorization or involution can supply a proof. A zero after modular reduction still permits a nonzero multiple of the modulus in the original sum.
   - Classify every active lead as `SUPPORTED-FORM`, `STRENGTHENED-FORM` (adapted by involution or plane relocation while preserving both forms), or `ACTIVE-RESIDUAL`.
   - Classify every formal obstruction by what it actually blocks under admissible re-sectioning:
     - `REPAIRABLE`: exact coboundary removed by shifting the section map (`SECTION_MAP`);
     - `DISPLACEABLE`: nonzero $H^2$ extension class still compatible with positive-definite Gram forms whenever homomorphic splitting is not mandated (witnessed by Pauli $XZ = -ZX$ with Hilbert–Schmidt Gram $I_4 \succ 0$);
     - `INCOMPATIBLE`: a negative eigenvalue blocks positive semidefiniteness. An invertible real congruence $P^T H P$ preserves the inertia of a real symmetric matrix. For Hermitian matrices over the complex numbers use $P^\dagger H P$. Already at $H=[1]$, $P=[i]$, plain transpose gives $[-1]$ and the adjoint gives $[1]$.
   - Distinguish excluded values from values a map identifies. When a relation supplies a difference, coboundary, commutator, associator or transport defect, check which distinctions it retains. With $Y=29$ and signed $D=Y-X=12$, $X=17$. With only $|D|=12$, both $17$ and $41$ remain possible. A successful reconstruction at $17$ alone cannot distinguish these descriptions.

4. **Target-Native Zero-Reflection & Non-Two-Valued Operator Guards.** Every sum, quotient, determinant, norm, spectrum, or syndrome is a local observation until its omitted fiber $N$ and whole-relative transport defect $\kappa_T = T\,S(Ox) - S'(O'Tx) = N' - TN$ are accounted for. A local zero, sign, or limit transfers back to attained sources only via a target-native reflection theorem. Outside a two-valued additive carrier, bitwise XOR is prohibited unless transported by a typed homomorphism.

5. **All-Rung Tessellation & Anti-Degeneracy Guard.** Never promote a single-rung or rank-1 observation (where one non-identity element masquerades as a constant) or an equal-cardinality coincidence to a family invariant: tessellate to neighboring rungs $k \pm 1$, verify substrate occupancy before reading any null, and retain explicit incidence maps rather than equating sets by size or weight spectrum alone.

6. **Aperture-vs.-Perturbational Verification & Dual-Sided Witness Symmetry.**
   - Static syntactic checks serve only as candidate apertures, never as structural verdicts. Classify load-bearing sites perturbationally (`ABSORBED`, `DISPLACED`, `REFUSED`, or `NO-NEUTRALIZER`, never conflating `NO-NEUTRALIZER` with `ABSORBED`).
   - Pair every theorem and executable check with **both** a passing witness and an explicit failing twin (tampered, out-of-domain, swapped-order, wrong-parameter, or non-factoring input) proving both preimages are non-empty, and check data outputs by value against generators rather than by count alone.

7. **Carrier-Bias Guard, Anti-Topography Precedence & No Forced Midpoint Symmetrization.**
   - Inspect pure-order uniqueness, negative rendition (exclusions and complement fibers), and dispersed multi-way effects *before* introducing any metric, smoothing, radix carrier, or coordinate topography.
   - Never mistake a many-to-one carrier collapse for the intrinsic relation, and never force an asymmetric seam or two-face involution to look symmetric around an artificial midpoint when exact equivariance vanishes strictly at the endpoints.
   - Separate metric, smoothing, radix/coordinate, cluster/threshold, and interpolation topographies explicitly against genuine-obstruction twins (`check_topography`).

8. **Exact Runtime Arithmetic, Certified Intervals, $O(n)$ Partitions & Iterative Traversal.**
   - Reject runtime floating-point values (`TypeError`) and disallow floating-point AST literals across `pure_relations`; represent incomplete or transcendental real bounds strictly through verified rational `CertifiedInterval` enclosures ([Face XIII](../axioms/certified_archimedean_completion.md)) and emit explicit `AtLeast`/`AtMost` bounds whenever finite search depth caps an exact reading.
   - Store equivalence relations as $O(n)$ block partitions, test anti-incidence membership in $O(1)$ without materializing Cartesian products, preserve integral torsion via unimodular diagonalization ($U A V = D$), retain denominator-free scale-transported cocycles across limits, strip chart artifacts via $G_{\mathrm{deriv}}$ while emitting surviving blind fibers as next coordinates, enforce relabeling invariance across all functorial views ([Face XV](../axioms/typed_categories_and_functoriality.md)), and keep verified finitary scopes separated from open infinite problems in [Open Frontiers](OPEN_FRONTIERS.md).
   - Use strictly iterative strongly-connected-component traversal on deep transition chains.

9. **Three-Layer Comparison Standard & Eight-Field Transport/Certificate Contract.**
   - Every cross-domain correspondence declares three separate layers: (1) implementation-local exactness, (2) representation-independent law, and (3) target-closing transport.
   - Populate the eight-field transport contract (`Source/Target`, `Map`, `Retained information`, `Kernel/fiber`, `Law`, `Lift`, `Boundary`, `Consequence`) across `{Split, Re-reference, Compose, Join, Reflect, Refine, Eliminate, Certify}`.
   - Serialize portable verification certificates using eight canonical slots (`Native domain`, `Forbidden configuration`, `Observations & joint incidence`, `Reference section & transported residual`, `Exact conservation or capacity statement`, `Witness / separating inequality`, `Conditions required by the witness`, `Status`), keeping pre-operation obligation envelopes free of expected verdicts until execution completes.

10. **Whole-Relation Enumeration Law for Verifiers.** Every automated verification check enumerates its declared finite domain from the object itself rather than sampling a fixed corner, fails explicitly on unenumerated obligations, emits `SKIP` (never `PASS`) on inapplicable domains, and preserves `-O`-safe checks alongside independent adversarial probes.

11. **Relation-Derived Naming, In-Situ Clarity & Reversible Terminology Transitions (`Object Before Name`).**
    - Names of files, modules, classes, headings, and symbols arise directly from the mathematical relations they express, never from session chronology (`Wave` numbers, docket/stub tags, or ad-hoc part tags).
    - Every symbol is introduced before use ([Symbol Conventions](../terminology/SYMBOL_CONVENTIONS.md) §4), ordered canonically rather than appended chronologically, given a single authoritative home with bidirectional cross-links, and written directly with anticipated human misunderstandings (`Misunderstanding Addressed` and `Failing Twin`).
    - Crossing between mathematical or serialization disciplines requires a reversible bridge in [Terminology Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv) stating source type, target type, hypotheses, inverse reading, and forbidden-without guard. State only the exact domain and scope proved without defensive negation flags.

12. **Raw Placement Integrity & Open Arbitrary-Cardinality Extension.** Separate intrinsic coordinate identity from accumulated contextual readings, and grant delimiter isolation (`FS/GS/RS/US` = `0x1C..0x1F`) strictly when delimiter framing is serialized and parsed (`SESSCII` boundary separation). Keep dimensional and relational families open across arbitrary finite subsets ($I(K) = \bigcup_S I(S)$) via affine-invariant balance ($\sum \lambda_k = 0$) and retained exponent boxes ($d_{ji}$), never artificially locking families to fixed bucket cardinalities.
