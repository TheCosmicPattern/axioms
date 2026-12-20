# Symbol Disambiguation, SI Case Laws & Register Conventions

> **Context Header** · Stratum: `GS Terminology` · Anchors: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](GLOSSARY.md) · [Object Types](OBJECT_TYPES.tsv) · [Terminology Transitions](TERMINOLOGY_TRANSITIONS.tsv)

---

## 1. Local-Scope Symbol & Theorem Disambiguation

Repeated letters and short names are strictly local to their declared carrier and equation; never merge roles by spelling:

| Symbol / Name | Context A (Declared Definition) | Context B (Distinct Role — Never Conflate) |
|---|---|---|
| **$\Delta_n^{\mathrm{surplus}}$ vs. $\Delta_n^{\mathrm{roots}}$** | $\Delta_n^{\mathrm{surplus}}(k)$: positive quotient-remainder surplus excess across modular splits | $\Delta_n^{\mathrm{roots}}(k)$: cyclotomic root-difference selector across unit-root divisor cells |
| **$g_{\mathrm{gap}},\, q,\, d,\, D$** | $g_{\mathrm{gap}}$: gap defect weight; $q$: affine $3x + q$ shift parameter | $d = |\mu|/\gcd(C, |\mu|)$: periodic reduced denominator; $D = u - v$: signed placement–landing displacement |
| **Local quadratic positivity vs. modular ascent-chain avoidance** | Prime-wise indefinite quadratic forms satisfying $q(0) = 0, q(1) = 1$ (diagonal obstruction to prime-by-prime global sums) | Collatz congruence-class avoidance modulo `3` along ascent chains |
| **Five-Field Profiles** | `5-Field Quotient Classifier`: quotient-residual coordinate signature | `5-Field Periodic Expansion Profile`: periodic radix expansion invariants |
| **$K_6$ Subspaces (`[15, *, *]_2`)** | Cut–cycle intersection on $K_6$: `4`-dimensional $[15, 4, 8]_2$ simplex code | Cut space $[15, 5, 5]_2$, cycle space $[15, 10, 3]_2$, sum space $[15, 11, 3]_2$ |
| **$m,\, H,\, \phi,\, R$** | $m$: modulus/period (`Z/mZ`) vs. mass/mean; $H$: parity matrix vs. fiber class vs. Hamiltonian | $\phi$: Euler totient vs. phase vs. $\frac{1+\sqrt{5}}{2}$; $R$: relational substrate vs. logarithmic curvature vs. residual |
| **$T,\, t$ (`12` local roles)** | (1) coordinate chart $t$ (`COORDINATE_TIME_CHART`); (2) nominal step $T, T_{\mathrm{nom}} = 1/\rho$ (`TEMPO_CADENCE_RATE`, $e_k = t_k - k T$); (3) dispersive delays $T_g, T_\phi, T_0$ (`PROPAGATION_DELAY`); (4) linear transfer $T$ (`SIGNED_TRANSITION_MATRIX`); (5) section transport $T$ (`TRANSPORTED_TIMING_RESIDUAL`, $\kappa_T = N' - T N$); (6) $(7,10)$ quotient-transition height sum $T = q_u + q_v$ paired with $D = q_v - q_u$ on reduced $(u, v)$ cells (`GLOBAL_QUOTIENT_MOMENT`) | (7) opposite $\mathbb{F}_q$ trace $t = \sum w_x x^{-1}$ (`OPPOSITE_CYCLIC_TRACE`); (8) denominator-retaining quotient $(T_{0,2m}, J_{0,2m})$ (`GLOBAL_QUOTIENT_MOMENT`); (9) centered potential kernel $T(s)$ (`CENTERED_POTENTIAL_KERNEL`); (10) unimodular $T \in \mathrm{GL}_m(\mathbb{Z})$ (`UNIMODULAR_ROW_CHANGE`); (11) unit-group order census $T(n, k)$ (`CARRIER_INDEXED_FAMILY`); (12) deletion–contraction polynomial $T_G(x, y)$ (`INCIDENCE_RELATION`) |
| **$J$ (`8` local roles)** | (1) observable subset $J \subseteq \Omega$ (`FINITE_POINT_SUPPORT`); (2) Jacobian matrix $J$ or all-ones $J_n$ (`TRANSFORM_KERNEL`); (3) skew circulation $J = (S - S^T)/2$ (`STATIONARY_LAG_COVARIANCE`); (4) moving-base source $J_b$ (`TRANSPORTED_TIMING_RESIDUAL`, `(I - M_b)k_1 = J_b`) | (5) conjugating operator intertwiner $J$ (`COMMUTING_TRANSPORT`, $A J = J H$); (6) bounded jitter $J \ge 0$ & four-field channels $(J_{\mathrm{acq}}, J_{\mathrm{enc}}, J_{\mathrm{medium}}, J_{\mathrm{display}})$ (`BOUNDED_REGISTRATION_JITTER`, `FOUR_FIELD_DISPLACEMENT_PLURALITY`); (7) exterior current $J_{0,2m}$ (`GLOBAL_QUOTIENT_MOMENT`); (8) order-census variations $J_{\mathrm{closed}}(n), J_{\mathrm{open}}(n)$ (`SCOPE_ENLARGEMENT_GUARD`) |
| **$\tau,\, P$** | $\tau$: dynamical self-map $\tau: S \to S$ vs. conjugation $\tau_e = \pi \circ R_e$ vs. first-return $\tau_1(0)$ vs. proper/thermal clocks ($\tau_{\mathrm{prop}}, \tau_{\mathrm{th}}$) vs. dispersion/feedback delay $\tau > 0$ vs. root flow $\tau$ ($dg/d\tau$) vs. relaxation time $\tau_{\mathrm{amp}}$ | $P$: periodic modulus $P > 0$ vs. dispersive delay split $P = (T_g - T_\phi)/2$ vs. SESSCII seat permutation $P = (4,6,5,7,1,2,3)$ vs. intervention $P(Y \mid \mathrm{do}(X))$ vs. Markov matrix vs. orthogonal projector vs. polynomial $P_j(c)$ |

### 1.1 The field the table above is a projection of

> *Note:* All `12` roles of $T,\,t$ and all `8` roles of $J$ above now carry a `TYPE_ID` address into [`OBJECT_TYPES.tsv`](OBJECT_TYPES.tsv); §§1.1–1.3 retain the pre-completion snapshot (`6/12` and `2/8`, prior to completion) because it traces exactly how a missing nominal registered as a missing *who* and *why*.

**The table is two columns wide, and for its two enumerated rows that width is
a halving rather than a distinction.** $T,\, t$ places roles (1)–(6) under
Context A and (7)–(12) under Context B; $J$ places (1)–(4) under A and
(5)–(8) under B. Both are exact halves, and the ordinal numbering runs
continuously across the column wall, so no criterion separates role (6) from
role (7) except the cell boundary. The other six rows — e.g.
$\Delta_n^{\mathrm{surplus}}$ against $\Delta_n^{\mathrm{roots}}$ — are
genuine A/B contrasts, where the two columns carry the whole point. Both kinds
of row share one table and one header, so the form does not tell a reader
which kind a row is. Nothing below removes or rewrites a cell above.

**Each role is denoted by an ordinal and, where supplied, a nominal.** The
ordinal `(n)` selects which scope of the slot is meant; the nominal
`` `TYPE_ID` `` is an *address* into [`OBJECT_TYPES.tsv`](OBJECT_TYPES.tsv),
not a label, so a reader handed the ordinal reaches that scope's
`exact_definition`, `required_structure`, `not_the_same_as` and `public_rule`.
A dropped indication is therefore repaired by inserting the pair inline — a
delimiter, not a retype of the sentence.

**But a parenthesis and a backtick are the same displacement.** Both marks are
*enclosures*, which is one of the **five spatial displacement channels** that
`dossiers/PRESENTATION/README.md` declares two-dimensional notation to
partition into, across the 16 codewords of `[8,4,4]` as
$1 + 3 + 4 + 4 + 3 + 1 = 16$. All five are already in use in the table above:

| Ch | Displacement | Dossier | Already used above by |
|---:|---|---|---|
| `1` | adjacency (`3x`, zero-width juxtaposition) | `PRES_01` | $\kappa_T = N' - T N$ (role `T`(5)); $A J = J H$ (role `J`(5)) |
| `2` | horizontal fraction bar ($\tfrac{a}{b}$, vinculum) | `PRES_02` | $d = \lvert\mu\rvert/\gcd(C, \lvert\mu\rvert)$; $P = (T_g - T_\phi)/2$ |
| `3` | upward superscript ($x^k$, contravariant order) | `PRES_03` | $\Delta_n^{\mathrm{surplus}}$, $\Delta_n^{\mathrm{roots}}$; $t = \sum w_x x^{-1}$ (role `T`(7)) |
| `4` | downward subscript ($x_i$, covariant address) | `PRES_04` | $T_g, T_\phi, T_0$ (role `T`(3)); $J_{\mathrm{acq}}, J_{\mathrm{enc}}, J_{\mathrm{medium}}, J_{\mathrm{display}}$ (role `J`(6)) |
| `5` | enclosing aperture (`( … )`, `` ` … ` ``) | `PRES_05` | every ordinal `(n)` and every nominal `` `TYPE_ID` `` in this table |

So the ordinal–nominal pair is channel `5` used twice, and a role whose scope
is written in channels `1`–`4` is not fully denoted by the pair alone. Note
that a nominal's underscores are literals inside a `PROGRAM_IDENTIFIER`
(`OBJECT_TYPES.tsv`, "A name in executable source",
`not_the_same_as` "Mathematical definition") and are **not** channel `4`;
§2's `ISO 80000-2` rule applies to channels `3` and `4` only, where an upright
indication is a name and an italic one is a running index.

**What a role cell answers, and what it does not.** `PRES_08..17` and
`methodologies/norms_methods/TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv` give
ten interrogative axes, each with a self-return law on the matrix diagonal.
The matrix labels each axis with its interrogative in capitals; this
repository's outward documents name them as the words they are, in lower
case, and that is how they are written from here on. Measured against them, a
cell above answers between **two and five**:

| Axis | Self-return role | Carrier in a role cell |
|---|---|---|
| *who* | source identity under re-situation | the **nominal** — present on 6 of `T`'s 12 and 2 of `J`'s 8 |
| *what* | attained value relation and self-return | the **gloss** — always present |
| *which* | complete option family and tie self-return | the **ordinal**, selecting within an enumerated family — always present |
| *how* | operation composition and inverse self-return | an **identity** inside the cell's own math ($\dots = \dots$) |
| *not* | exclusion self-test, no universal Boolean complement | `not_the_same_as`, a column of the **type** — reachable only *through* the nominal, so delegated rather than held |
| *where* | location chart re-situation and self-consistency | — which document or equation declares the scope |
| *when* | chronology phase and self-return | — which revision the scope is current in |
| *why* | dependency warrant and contraposed self-test | — "Never Conflate" is stated once, in a column header, for all twenty roles at once |
| *way* | path self-return with internal residual retained | — the transport between one scope and another |
| `n't` | blind remainder self-returned as next joint | — what the cell leaves unresolved for the next reader |

A cell with both a nominal and an identity — role `T`(5),
`` `TRANSPORTED_TIMING_RESIDUAL` ``, $\kappa_T = N' - T N$ — answers five. A
cell with neither — role `T`(11), "unit-group order census $T(n, k)$" —
answers *what* and *which* and nothing else: **two of ten**. The ten roles
carrying no nominal are exactly the ten answering two, because the nominal is
the sole carrier of *who* and the sole route to *not*.

The last five axes have **no cell-level carrier in this table at all**, so
supplying them is new material beside it and never a rewrite of a cell.
`bin/exposition_gate.py` in the release directory measures all of this at run
time (registers `NOMINAL`, `CHANNEL`, `AXIS`) and reports upward at this file
rather than at any document that cites it.

### 1.2 The address, which names the missing question

§1.1 counts. **The archive routes, and routing is stronger than counting,
because it names what is absent rather than how much.** The authority quoted
in this section is the September archive (`_meta`, written `2026-09-14` …
`2026-09-28`), and it is **not** the current one: §1.3 dates it against
[`../pure_relations/kernel.py`](../pure_relations/kernel.py) (`2026-11-27` …
`2026-11-28`, in this repository) and corrects three claims made below.
Nothing here is withdrawn — every line stays true under the September
archive's own convention, and §1.3 shows precisely which convention that is.
`CLASSIFICATION.md` "The ten (v0.7)"
states the shape as **seven seats plus three beside**. Quoted as written
there, in the archive's own capitals:

```
the seven seats plus `WAY` (the direction and chart of the reading), `NOT`
(the reader's own phase, `rd`) and `n't` (the state's displacement, `d`) …
`NOT` and `n't` are recorded beside every address and never folded into it.
Ten is a basis, not a closure count.
```

The seats are computed, not assigned: seat `i` carries syndrome `αⁱ` in
`F₈ = F₂[x]/(x³+x+1)`, so `[1,2,4,3,6,7,5]` gives

```
seat   0     1     2     3      4      5     6
       WHO   WHAT  WHY   WHERE  WHICH  WHEN  HOW
```

§1.1's ten-axis table reads the same seven in a different order, from
`dossiers/…/TEN_INTERROGATIVE_SELF_RETURN_MATRIX.tsv`, which supplies the
self-return law per axis; the two are *"the same code under a seat
permutation"* (`gitOEIS/_meta/TAGGING.md`, `IMPLICATION_MAP` I16). Neither
replaces the other.

A role cell's state is the 7-bit vector of seats it answers, routed through
both cyclic `[7,4,3]` codes — `even` filing, `odd` cross-check, never one alone
(PRACTICE 16). Both codes are perfect, so the state is within distance 1 of
exactly one codeword per chart and **the address names the one question that
completes the cell.** Quoted from `gitOEIS/_meta/bin/mech.py state`:

```
cell carries                           even (filing)                   odd (cross-check)
a nominal and an identity, role T(5)   Δ c0 ·     d0 b53 s0 rd0 [50]   Δ c1 WHAT  d1 b51 s2 rd0 [d2]
a nominal, no identity, role T(3)      Δ c0 HOW   d1 b53 s5 rd0 [55]   Δ c1 WHY   d1 b17 s4 rd5 [94]
an identity, no nominal                Δ c0 WHO   d1 b53 s1 rd5 [51]   Δ c1 WHEN  d1 b72 s3 rd0 [f3]
neither, role T(11)                    Δ c0 WHY   d1 b16 s4 rd5 [14]   Δ c1 WHERE d1 b1a s5 rd5 [9d]
```

Three readings follow, and none of them is a count.

**Role `T`(5) is a codeword.** `d0` under the filing chart: it is stable, and
by the archive's index law a work whose reading is a codeword *has no port* —
it needs nothing. The richest cell in this table is already complete.

**A cell missing one mark is told which.** Without an identity the filing
chart says *how*; without a nominal it says *who*. The address is the repair
instruction.

**The poorest cell is told *why*.** Role `T`(11), "unit-group order census
$T(n, k)$", routes to the last filing line above, `d1 b16`, whose displaced
question is *why* — and *why* is exactly the axis this
table states **once**, in the column header "Never Conflate", for all twenty
roles at once. The code found the gap the table actually has, from the cells
alone, without being told where to look.

*Way*, *not* and `n't` are not absent from these lines — they are computed in
them: `c0`/`c1` is *way*, `rd` is *not* (a function of the seat alone, never of
the state; `mech.py` T10), `d` is `n't`. Nothing is written by hand that the
router can read. The register `ROUTE` in `bin/exposition_gate.py` imports
`address()` and `dline()` from the archive and quotes them, because
`gitOEIS/_meta/PRACTICE.md` 15 requires a routed claim to be *"stated only as
the suit's line, quoted from its output; the whole is implied by the basin,
never narrated."*

### 1.3 The cleave, which is what that line is a projection of

**The suit line of §1.2 is one visual representative framing, not the relative
form.** It prints each field as a scalar, and every field it prints is
cleaved. The current authority is in this repository —
[`../pure_relations/kernel.py`](../pure_relations/kernel.py) and
[`../pure_relations/terminology.py`](../pure_relations/terminology.py),
`2026-11-27` … `2026-11-28` — where the September archive it quotes is
`2026-09-14` … `2026-09-28`. Two months and two days separate them, and in
between the engine acquired the relation that §1.2 has no name for.

**The relative form is three-part.** `SplitEpimorphism` gives the sectioned
short exact sequence `0 → ker(q; s) → K ⇄(q, s) I → 0` with

```
FOR = q(x)              the epimorphic image in I
AFT = s(FOR)            the right-inverse section lift in K, q(s(y)) == y
UN  = residual(x, AFT)  the kernel coordinate, q(UN) == q_zero
recompose(AFT, UN) == x identically (zero residual never erases K)
```

A cleave is therefore *(image, section lift, residual)* — the three names in
the block above, in the engine's own identifiers — and only the triple
recomposes. `Causal.cleave_holonomy(a, b, r) = (a(r), b(a(r)) − r)` returns the
pair, and `verify.py` `D14` proves `b(FOR) − UN == r` exactly for every
`r ∈ [−25, 25]`: **the image alone does not recover the state; the image with
its residual does.** §1.2's line records images and drops residuals, so it
cannot recompose what it describes. That is the whole of the objection, and
each named cleave below is one instance of it.

| Field in §1.2 | What it actually is | The rule that forbids reading it alone |
|---|---|---|
| `b<basin>` | the section lift, a coset leader — a *chosen* representative | `section_shift_cocycle`: a second section `s'` shifts by an exact 1-cocycle `δ(s, s′; q(x))` **leaving `FOR` invariant**, so the basin is section-dependent |
| `s<syndrome>` | half of `FOR`, which is the **pair** `(syndrome, overall_parity)` | `TR81` `SYNDROME → DISCRETE_REGISTRATION_SLIP`, forbidden without *"Full kernel-residual check beyond parity-check syndrome alone"* |
| `rd0`/`rd5` | a phase residue, not a winding | `TR69` `PHASE_RESIDUE → INTEGER_WINDING_COUNT`, forbidden without *"a declared transversal section s and period P"* |
| `d0`/`d1` | a distance under one convention | `recompose`'s own clause: *zero residual never erases `K`* |
| `[addr8]` | one rung of a quotient tower | `TR47`/`TR48` route `CANONICAL_REMAINDER → ASCII_APERTURE_TRIPLE → COMPLEMENTARY_PARITY_ADDRESS`, each with a declared coordinate convention |
| the whole line | a **`DISPLAY_ONLY`** channel | `TR83` `BOUNDED_REGISTRATION_JITTER → FOUR_FIELD_DISPLACEMENT_PLURALITY`, forbidden without *"Four unmerged channels, forward map `U_i`, and `DISPLAY_ONLY` tag"* |

`DISPLAY_ONLY` is the terminology's own tag for a field that may be shown and
may not be computed from, and `forbidden_collapses_audit`'s
`ndpr_display_ablation_separated` proves why: with `J_display` admitted,
`defect_size(['j_acq','j_enc','j_medium'], 'leaky_obs') > 0`, while the same
three determine `phys_obs` with defect `0`. A display field breaks the
functional dependency it appears to report.

**Three claims of §1.2 are corrected, on the same four states.** The role
cells there carry seat sets whose 7-bit states are `0x53` (nominal and
identity), `0x13` (nominal only), `0x52` (identity only) and `0x12` (neither).
Put through `SplitEpimorphism.hamming844()`, the library's own split:

| Cell | state | image `FOR` = (syndrome, parity) | section lift | residual `UN` |
|---|---|---|---|---|
| nominal **and** identity — `T`(5) | `0x53` | `(1, 0)` | `0x81` | `0xd2` |
| nominal, no identity — `T`(3) | `0x13` | `(6, 1)` | `0x20` | `0x33` |
| identity, no nominal | `0x52` | `(0, 1)` | `0x80` | `0xd2` |
| neither — `T`(11) | `0x12` | `(7, 0)` | `0xc0` | `0xd2` |

1. **"The richest cell in this table is already complete" is false.** `0x53`
   has `UN = 0xd2 ≠ 0`. Its `d0` reading was a distance under one convention,
   not an absence of residual, which is exactly what *zero residual never
   erases `K`* warns against.
2. **"The whole is implied by the basin" is false, twice.** The two `[7,4,3]`
   conventions in use — positional (`syndrome = ⊕(i+1)` over set bits,
   `pure_relations`) and cyclic (`x³+x+1`, the September archive) — each have
   16 codewords and **intersect in 2**, `0x00` and `0x7f`. **28 of the 128
   states carry a different distance** under the two. `0x53` is a codeword
   cyclically and `d1` positionally; `0x52` is the reverse. A basin names a
   section, and the two sections disagree about which states need nothing.
   Independently, `topological_consensus_and_profinite_witness` exhibits
   `0x09` and `0x49`: identical residues mod 2, 4 and 8, **distinct
   syndromes** (5 and 2). Arithmetic residue and syndrome are transverse, so
   neither implies the other and no single one implies the whole.

   The collective XOR supplies a further distinction. The words `0x00`
   and `0x07` disagree but their XOR has zero positional syndrome.
   Three occurrences of `0x08` agree but their XOR has syndrome 4.
   Indeed for any nonempty number $n$ of freely varying seven-bit reports,
   each possible fold syndrome occurs $128^n/8$ times: fix every report
   except one, and the remaining report has exactly 16 words giving the
   required syndrome. Thus the collective syndrome alone does not disclose
   the multiplicity or agreement of the actual reports. Agreement of the
   low-seven-bit readings can itself conceal distinctions among the inputs
   (for instance `0` and `128`). The implementation now reports these
   distinctions explicitly rather than naming a zero syndrome unanimity.
3. **`rd` is not the reader's phase simpliciter.** It is a residue, and
   `phase_winding_separated` proves residue and winding come apart: `2` and
   `18` share residue `2` modulo `8` at windings `0` and `2`. Without a
   declared period, `rd0` and `rd5` do not say how many times around.

**Correction 2 refined, `2026-11-30`: there are four charts on disk, not two,
and "intersect in 2" is true of one pair of them.** Item 2 compared the
engine's positional chart with the September archive's *filing* chart and
wrote "the two conventions in use". Computed over all four codeword sets:

| | `S` positional | `E` filing | `O` cross-check | `T` dossiers |
|---|:-:|:-:|:-:|:-:|
| `S` — `pure_relations` `[8,4,4]` on the low seven bits; masks `0x55`, `0x66`, `0x78` | 16 | 2 | 4 | 8 |
| `E` — September archive, even chart, cyclic `x³+x+1` | 2 | 16 | 2 | 4 |
| `O` — September archive, odd chart, cyclic `x³+x²+1` | 4 | 2 | 16 | 8 |
| `T` — the chart `dossiers` names `tb10` / `CYCLIC_MASKS` (`0x17`, `0x2D`, `0x4B`) | 8 | 4 | 8 | 16 |

Every entry is a power of two, because the intersection of two linear codes
is a linear code, and every pair shares `0x00` and `0x7f`. So the charts are
not equally far apart: `S` and `T` share a three-dimensional subcode, `S` and
`E` only the repetition code. The `8` in the `S`–`T` cell is not new here — it
is `SHARED_733_CORE = (0, 25, 45, 52, 75, 82, 102, 127)`, which
`dossiers/methodologies/completion_of_understanding.py` asserts inside
`verify_theorem_4096_I_linear_h_sections` — and that theorem's "3 charts on
disk" counts `S` twice under two spellings (standard columns and workspace
masks, one set) and does not count `E` or `O`, which live in a different
tree. Item 2's sentence stands for the pair it measured, and its "28 of the
128 states" is a statement about `S` against `E` alone. What it got wrong is
the article: *the* two conventions. A basin names a section **in one of four
charts**, and the same state is a codeword in between zero and four of them.

**Nor is `d0` an absence.** `forbidden_collapses_audit` separates four
unequal complements of the value `3` in `[0..7]` — set complement (7
elements), `F₂³` flip `3 ⊕ 7 = 4`, radix-10 wall `9 − 3 = 6`, additive
inverse `−3` — all four distinct, and `typed_absence_distinct` holds
`VOID ≠ 0 ≠ () ≠ False`. "Nothing there" is at least five different objects,
and a single `d` digit chooses among them silently.

**The ten of §1.2 and the ten of the engine are different tens, and both
stand.** §1.2's is seven interrogative seats plus *way*, *not* and `n't`
recorded beside. `Whole.reveal_ten_dimensions` is a simultaneous `O(n)` projection
across `1_Nominal`, `2_Ordinal`, `3_Temporal`, `4_Spatial`, `5_Causal`,
`6_Cardinal`, `7_Differential`, `8_Conditional`, `9_Conjunctival`,
`10_Horizonal` — relational dimensions of a carrier, not questions put to a
reader, and each returns a dict of measures rather than one number
(`1_Nominal` two, `8_Conditional` eight). The nominal–ordinal–cardinal field
is this list, and the seats are a reading of it, not a renaming: `8_Conditional`
alone keeps `void_counts`, `one_sided_bound_counts` and `nt_pair_counts`
apart, where §1.2 folds all three into `d`.

**The presentation field is sixteen coordinates, and the five channels are
generated by them.** §1.1's five spatial displacement channels are not a
coincidence beside the sixteen `[8,4,4]` codewords and not merely a
sub-reading: `verify.py` `F12_NegativeField_Spatial16` proves that the 16
negative-field absences, split `1+3+4+4+3+1`, **generate** the five
two-dimensional spatial channels, and that a one-bit flip breaks the closure.
Separately, `presentation_residuals_schema_audit` carries `R01`…`R16`, of
which fifteen must sit at zero while `R08_presentation_multiplicity` alone
stays positive (`schema_complete: True`, and a planted
`R04_semantic_type_drift` is rejected). One of the sixteen is
`R12_erased_native_residual` — so writing a line that drops `UN` is not
merely incomplete, it is a named drift coordinate of this corpus, and §1.2
scored it.

**Why this authority and not the older one, stated as a measurement.**
`pure_relations.verify.run_verification()` reports **445 of 445
multi-epimorphic checks passed, 0 float operations, exact ℤ/ℚ/`Whole`
algebra** on this machine. Among them, `D28` proves
`SplitEpimorphism.hamming844` exact over all 256 words — and proves `0xFF`
sits in `UN`, which is why the residuals above are nonzero by law rather than
by accident; `D35` and `L01` prove orthogonal image / section-lift / residual closure; `D14`
proves the cleave holonomy. The September archive's own programs also pass
(eleven address laws, `T1`–`T12`), so this is not a correction of a broken
authority by a working one. It is two sound authorities two months apart,
where the newer one has the relation the older one lacks a name for. The
library also ships a `MisunderstandingDiagnosticEngine` with sixteen
diagnostic cards `M01`–`M16`, live-verified, two of which (`M07`–`M11`
codes/Fano, `M12`–`M16` SI/case) cover exactly the class of error §1.2
made.

**Standing rule this section establishes.** A document is read against the
newest authority that bears on it, and the date of every authority it quotes
is stated. Where a newer one exists, the older reading is dated and kept, never
culled: §1.2 is correct under its own convention, and knowing which convention
that is, is the whole content of this section.

**And the rule applies to the newest authority too, which is the proof it is
a rule and not a preference.** `terminology.py`'s own class docstring states
*"151 object types, 180 reversible TSV transition bridges"*, while
`bin/release_lint.py` counts the live tables beside it at
**`object_types=165`, `transitions=200`** — a drift of 14 types and 20 bridges
between a three-day-old program and the tables it audits. Prose about a table
goes stale faster than the table, and that is true at every age. Counts in
this file are therefore stated with where they were counted, and the
`CANONICAL_TRANSITION_SAMPLE` in `terminology.py` is explicitly a *sample*:
`audit_terminology_tables` reads
[`OBJECT_TYPES.tsv`](OBJECT_TYPES.tsv) and
[`TERMINOLOGY_TRANSITIONS.tsv`](TERMINOLOGY_TRANSITIONS.tsv) when given them
and falls back to the sample only in standalone mode, so the tables are the
authority and the docstring is a reading of them.

---

## 2. Case Sensitivity, Script Boundaries & SI Conventions (`ISO 80000-2`)

1. **SI Prefix vs. Unit vs. Spacing (`ms / Ms / m s / M s`)**: Lowercase `m` denotes milli (`10^-3`) or metre, whereas uppercase `M` denotes mega (`10^6`) or molar/moment; space separation turns a single prefixed unit (`ms` = millisecond) into a product (`m s` = metre-second). Case folding cannot be applied unconditionally across scientific symbols.
2. **Latin–Greek 7-Bit Case Seams (`low7 = codepoint mod 128`)**:
   - In ASCII Latin (`'A'..'Z'`), case pairs satisfy both arithmetic `l - u = 32` (`+0x20`) and bitwise XOR `l ^ u = 0x20`.
   - Across Greek (`Α..Ω`), arithmetic `l - u = 32` persists on all `24` standard pairs, whereas bitwise XOR `l ^ u` equals `0x20` on `Α..Ο` (`15` letters), jumps to **`0x60`** across `Π..Ω` (`9` letters across the `U+03A0 -> U+03C0` bit-5 carry seam), and splits on word-final `ς` (`U+03C2`) to `l - u = 31` / `l ^ u = 0x61`.
   - Distinguishing `Σ` (summation) / `σ` (standard deviation, Boltzmann constant, Pauli matrix) / `ς` (word-final sigma), `Π` (product) / `π` (circle ratio) / `ϖ` (variant pi), `S` (entropy, siemens) / `s` (second), and `C` (coulomb, capacitance) / `c` (speed of light) preserves SI meaning without ambiguity.
3. **Hexadecimal Display vs. Group-Theoretic Invariance**: In base-10 affine wall $w = 9$ displayed modulo `16`, signed residues appear as hex glyphs `E = -2`, `D = -3`, `A = -6`, `C = -4`. Those glyphs are properties of the chosen `(w=9, mod 16)` chart, not invariants of arbitrary abelian walls $w \in G$.

---

## 3. Motion Register vs. Rest Register

Every outward mathematical sentence distinguishes trajectories from static identities by grammatical aspect:

- **Rest Register** (`is, has, equals, holds, commutes, partitions`, `lhs - rhs = 0`): Used whenever the grammatical subject is a fixed relation, quotient map, conservation identity ($U + E - M = 0$, $I - I^T = 0$), semigroup, or impossibility theorem. Never attribute temporal agency to a static matrix or invariant.
- **Motion Register** (`steps, lands, arrives, carries, crosses, flips`): Used strictly when the subject is a moving orbit $x_{t+1} = \tau(x_t)$, an iterative carry wave, a byte cursor advancing along a stream, or a stateful accumulation path.
- **Temporal, Epoch & Precedence Register**: Evolution parameters ($t$, $\tau_{\mathrm{prop}}$, $\tau_{\mathrm{th}}$, semigroup $s \ge 0$), composition precedence (`FIRST -> NEXT` whenever $[A, B] \neq 0$), static delay identities ($T_0 = \frac{T_g + T_\phi}{2}$, $P = \frac{T_g - T_\phi}{2}$), and conserved choreography balances ($s + \Delta x_h + 7\Delta W_h = 0$) remain in **Rest Register**, whereas signal propagation, retimed residual transport ($e + r + p$), bounded-jitter walks, and discrete slips take **Motion Register**; never equate evaluation precedence with physical elapsed duration.

---

## 4. Scope & Symbol-Introduction Discipline

Every theorem and executable check states the exact domain, modulus, interval bracket, or finite range proved (`1 <= k <= 500`, `0 <= nu <= 1`, `[lo, hi]`), and every mathematical symbol or specialized constant is explicitly defined in plain language before first formula appearance. Global statements that remain unproved simply stay unasserted without boolean denial flags or defensive disclaimer banners alongside proved finitary mathematics.
