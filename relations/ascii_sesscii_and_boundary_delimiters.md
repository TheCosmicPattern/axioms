# ASCII Apertures, Complementary Parity Addresses, Borrow Cocycles & SESSCII Delimiter Framing

> **Context Header** · Stratum: `GS Relation Compendium` · Generating Core Faces: [`Discrete Incidence`](../axioms/discrete_incidence.md) · [`Relational Whole`](../axioms/relational_whole.md) · [`Residual Closure`](../axioms/residual_closure.md) · [`Chiral Horizon`](../axioms/chiral_orientation_and_horizon.md) · Terminology Anchors: [`ASCII_APERTURE_TRIPLE`..`ABELIAN_AFFINE_WALL_TUPLE`](../terminology/OBJECT_TYPES.tsv) (`TR47–TR52`) · Companion Engine: `AsciiSessciiAndBoundaryEngine` (`python3 -B -m pure_relations --audit-ascii-sesscii default`) · Navigation: [Overview](../README.md) · [Master Index](../INDEX.md) · [Glossary](../terminology/GLOSSARY.md) · [Theorem Atlas](../atlas/THEOREM_ATLAS.md)

---

Everyday byte inspections routinely mistake character-glyph habits (such as treating bit `5` as a flat case flag or raw XOR distance as signed step difference) for topological boundaries. Separating the intrinsic integer coordinates of a byte from derived alias views, complementary `[7, 4, 3]` parity coordinates, directed bitwise borrow terms, and parsed frame delimiters removes these collapses.

## 1. Exact Byte Aperture Decomposition & Opcode Contact Square
**Space Bridged:** Between raw 8-bit integer arithmetic (`128h + 32p + c`) and derived glyph/case flags, keeping observational alias projections separate from wire-format delimiters.
Every 8-bit integer $x \in \{0, \dots, 255\}$ decomposes arithmetically modulo $32$ and modulo $128$ into three exact integer coordinates $(h, p, c)$ without encoding textual semantics into the byte carrier itself:
$$x = 128\, h + 32\, p + c, \qquad h = \lfloor x / 128 \rfloor \in \{0, 1\},\quad p = \lfloor (x \bmod 128) / 32 \rfloor \in \{0, 1, 2, 3\},\quad c = x \mathbin{\&} \mathtt{0x1F} \in \{0, \dots, 31\}.$$
Derived bit flags computed from $(h, p, c)$ — `placement_zero` ($c = 0$), `is_letter` ($1 \le c \le 26$ with $p \in \{2, 3\}$), `is_upper` ($p = 2$), `is_lower` ($p = 3$), and `is_post_letter` ($c \ge 27$ with $p \in \{2, 3\}$) — are purely observational alias projections; they neither modify $x$ nor delimit serialized units (the `20`-operator 7-bit complement involution table is tabulated in [`Foundational Constructs`](foundational_constructs_and_operators.md) §2). Fixing lower-five placement $c \in \{0, \dots, 31\}$ yields the four-phase **opcode contact square** $\{c,\, c + 32,\, c + 64,\, c + 96\}$ together with the four cross-bank transitions (`TR47` in [Terminology Transitions](../terminology/TERMINOLOGY_TRANSITIONS.tsv), and cross-script case seam `0x20 -> 0x60` detailed in [`Scene Presentation & Standards`](scene_presentation_and_standards.md) §4).
- **Reason:** Because $128 = 4 \times 32$ and $0 \le c < 32,\, 0 \le p < 4$, mixed-radix uniqueness holds as an exact 256-of-256 integer bijection $x \leftrightarrow (h, p, c)$.
- **Failing Twin:** Inferring letter boundaries or case shifts solely from low-five residue $c$ collapses control codes (`0x00..0x1F`), digits/punctuation (`0x20..0x3F`), uppercase (`0x40..0x5F`), and lowercase (`0x60..0x7F`) sharing the identical residue $c$ (e.g., `NUL = 0x00`, `' ' = 0x20`, `'@' = 0x40`, ``'`' = 0x60`` all share $c = 0$).

---

## 2. Complementary ASCII Parity Coordinates `(r, H(x))` & `CR-LF / LF-CR` Path Separation
**Space Bridged:** Between low-nibble remainders `r` and linear parity checks `H(x)` (which jointly form a `128/128` bijection), and between commutative XOR folds (`0x07`) and ordered line-ending trajectories (`CR-LF` vs. `LF-CR`).
Expressing each 7-bit code point $x \in \{0, \dots, 127\}$ as high 3-bit bank $a \in \{0, \dots, 7\}$ and low 4-bit nibble $r \in \{0, \dots, 15\}$ ($x = 16a + r$) under the `[7, 4, 3]` check map $H(x) = H_{\mathrm{hi}} a \oplus H_{\mathrm{lo}} r \in \mathbb{F}_2^3$ with check rows $(\mathtt{0x55}, \mathtt{0x66}, \mathtt{0x78})$ decomposes syndrome evaluation:
$$H(x) = H_{\mathrm{hi}} a \oplus H_{\mathrm{lo}} r \in \mathbb{F}_2^3, \qquad \Delta a = H_{\mathrm{hi}}^{-1}\!\bigl(\Delta s \oplus H_{\mathrm{lo}} \Delta r\bigr).$$
Because $H_{\mathrm{hi}} : \mathbb{F}_2^3 \to \mathbb{F}_2^3$ has full rank `3`, the joint tuple `(r, H(x))` forms a **128-of-128 bijection** with $x = 16a + r$: neither $r$ (`4` bits) nor $H(x)$ (`3` bits) suffices alone, whereas both together invert $a$ without tables (`TR48`; unique linear section equivalence `1 / 4,096` detailed in [`Scene Presentation & Standards`](scene_presentation_and_standards.md) §2). Extending to Unicode / UTF-8 transport preserves scalar-vs.-byte residual $\Delta U = \Delta S \oplus \Delta R$ and distinguishes compatibility normalization changes (`NBSP -> SP`: `(00, 42)`, superscript `U+00AA -> 'a'`: `(4B, 09)`, micro `U+00B5 -> Greek mu U+03BC`: `(09, 05)` with cross-projection residual `0x0C`). On line endings, `CR-LF` (`0x0D, 0x0A`) and `LF-CR` (`0x0A, 0x0D`) produce identical XOR folds `0x07` and second-difference syndromes `(6, 6)` while separating along their ordered interior paths `(0x2D, 0x2A)` vs. `(0x2A, 0x2D)`.
- **Reason:** Splitting $H(16a + r)$ gives invertible high-nibble columns `4, 5, 6` equal to $(1, 0, 1)^T$, $(0, 1, 1)^T$, and $(1, 1, 1)^T$ ($\det H_{\mathrm{hi}} \equiv 1 \pmod 2$), so $r$ pins the `4` low bits while $H(x) \oplus H_{\mathrm{lo}} r$ recovers all `3` high bits; ordered transition tuples retain direction erased by commutative XOR.
- **Failing Twin:** Evaluating only `CR ^ LF = LF ^ CR = 0x07` or symmetric second differences `(6, 6)` merges opposite line-ending orders, and dropping $H(x)$ forfeits unique high-bank reconstruction $a \in \{0, \dots, 7\}$.

---

## 3. Signed-Difference to Bitwise-Borrow Identity & 3-Endpoint Borrow Cocycle
**Space Bridged:** Between unsigned bitwise XOR (`a ^ b`) and signed integer subtraction (`b - a`), bridged identically by the weighted borrow 2-cocycle `-2*(a & ~b)`.
For all non-negative binary integers $a, b$, integer subtraction pairs bitwise symmetric difference $a \oplus b$ with weighted bitwise borrow $B(a, b) = a \mathbin{\&} \neg b$:
$$b - a = (a \oplus b) - 2\,(a \mathbin{\&} \neg b).$$
Across three ordered endpoints $(a, b, c)$, borrow discrepancy forms the exact **3-endpoint borrow 2-cocycle** (`TR51`), whose defect equals the bitwise overlap of adjacent steps:
$$B(a, b) + B(b, c) - B(a, c) = (a \oplus b) \mathbin{\&} (b \oplus c),$$
while across `(0x65 = 'e', 0x20 = ' ', 0x74 = 't')`, relative XOR mask `0x2D` cancels the anchor `a` identically (`(a ^ b) ^ (a ^ c)`). Over 14-bit word pairs $(x, y)$, mapping $(x, y) \mapsto (x \oplus y,\, (x \mathbin{\&} y) \text{ stepwise overlap})$ partitions the $16\,384$-state space into $8\,192$ attained images (`2,048` 1-parent, `4,096` 2-parent, `2,048` 3-parent).
- **Reason:** At every bit $i$, $b_i - a_i \in \{-1, 0, +1\}$ matches $(a_i \oplus b_i) - 2(a_i \land \neg b_i)$ case-by-case ($(1, 0) \mapsto +1$, $(0, 1) \mapsto -1$, equal bits $\mapsto 0$); weighting by $2^i$ proves the subtraction identity and the Boolean expansion for $(a \oplus b) \mathbin{\&} (b \oplus c)$.
- **Failing Twin:** Omitting $-2(a \mathbin{\&} \neg b)$ equates unsigned Hamming mask $a \oplus b$ with signed difference $b - a$, mis-signing every coordinate where $a_i = 1, b_i = 0$.

---

## 4. Base-Free Abelian Affine-Wall Theorem & Cyclic `142857` Specialization
**Space Bridged:** Between general abelian-group wall identities over arbitrary $(G, w)$ and their decimal (`w = 9`) or signed mod-`16` hex display realizations, preventing glyph collisions from becoming premises.
Let $(G, +)$ be any abelian group, $w \in G$ an arbitrary complement wall, and $r = (r_0, \dots, r_{n-1}) \in G^n$ a cyclic row (indices modulo $n$). Define the four local relation words:
$$H_i = r_{i+1} - r_i, \qquad V_i = w - 2 r_i, \qquad D_i = w - r_i - r_{i+1}, \qquad U_i = w - r_i - r_{i-1}.$$
Independently of numeral base, modular display convention, or glyph labeling (`TR52`), group algebra and cyclic telescoping yield uniformly over $G$:
$$D_i = H_i + V_{i+1} = V_i - H_i, \qquad U_i = V_i + H_{i-1} = V_{i-1} - H_{i-1}, \qquad V_{i+1} - V_i = -2 H_i, \qquad \sum_{i=0}^{n-1} H_i = 0.$$
Specializing to $b = 10$, wall $w = b - 1 = 9$, cyclic row $r = (1, 4, 2, 8, 5, 7)$ (`142857`), and modulo-`16` signed hex glyph display (`E = -2, D = -3, A = -6, C = -4, F = -1, B = -5`) produces `H = 3 E 6 D 2 A`, `V = 7 1 5 9 F B`, and `D = 4 3 F C D 1`. Here `9` simultaneously occupies two distinct typed roles — decimal complement wall $w = 9$ and one attained mod-`16` entry in `V` — whose value collision never elevates radix `10` into a mathematical premise.
- **Reason:** Summing $(r_{i+1} - r_i) + (w - 2 r_{i+1}) = w - r_i - r_{i+1} = D_i$ uses only commutativity and associativity in $G$, and cyclic indexing makes shift action equivariant across $(H, V, D, U)$.
- **Failing Twin:** Inverting sign in $V_{i+1} - V_i = +2 H_i$ breaks adjacent wall continuity whenever $2 H_i \neq 0$, and treating mod-16 glyphs (`E, D, A`) as chart-invariant numbers fails in non-hexadecimal radices.

---

## 5. SESSCII Seat-Permutation Chart Transport & Raw Placement vs. Path State
**Space Bridged:** Between static coordinate-chart transport ($J_P$ with 2-element polarity kernel `{0, 0x7F}`) and stateful path traversal, separating terminal scalar collisions (`(24, 63)`) from raw storage and history.
Relating dual `[7, 4, 3]` parity checks $H_C = (\mathtt{0x17}, \mathtt{0x2D}, \mathtt{0x4B})$ (columns `[7, 5, 3, 6, 1, 2, 4]`) and $H_\Sigma = (\mathtt{0x39}, \mathtt{0x5A}, \mathtt{0x6C})$ (columns `[1, 2, 4, 7, 3, 5, 6]` matching $\Sigma = [0, 1, 4, 2, 5, 6, 3]$) admits a **unique label-preserving coordinate permutation** $P = (4, 6, 5, 7, 1, 2, 3)$ (image convention $(P x)_{P[j]-1} = x_j$; order `10` in $S_7$, among `168` projective chart transports of orders `2:7, 4:21, 6:77, 10:42, 12:21`) satisfying $H_\Sigma(P x) = H_C(x)$ on all `128` vectors $x \in \mathbb{F}_2^7$. Let $\Delta_P(x) = x \oplus P x$. The joint transport operator
$$J_P(x) = \bigl(\Delta_P(x),\; H_C(x)\bigr)$$
has $\mathbb{F}_2$-rank `6` with blind kernel $\{0,\, \mathtt{0x7F}\}$, resolved uniquely by any linear polarity functional satisfying $\lambda(\mathtt{0x7F}) = 1$ (`64` choices), and pairs linearly with the literal bijection $\mathbb{F}_2^7 \leftrightarrow \{0,\dots,15\} \times \mathbb{F}_2^3$ ($c(b) = 8b + p(b)$ with 3-bit parity XOR matching basin bit `1` despite zero pairwise correlations). Simultaneously, raw storage placement $m$ must remain separate from traversal state (parity shadow `shadow ^= d` paired with nonlinear state accumulator `acc = ((acc ^ (r << 3)) * 11 + 7) & 0x7F` starting from `(0, 0)`), maintaining `(m, contextual_state, path_history)` separation (`TR49`): updates `(0, 0, 0, 16, 8)` with routes `(0, 0, 0, 3, 7)` and `(0, 0, 0, 8, 16)` with routes `(0, 0, 0, 7, 3)` arrive at the identical terminal scalar pair **`(24, 63)`** while keeping distinct histories intact.
- **Reason:** Global bit complement $x \mapsto x \oplus \mathtt{0x7F}$ lies inside $\ker H_C$ (`H_C(0x7F) = 0`) and commutes with every coordinate permutation $P$ (`P(0x7F) = 0x7F`), forming the exact 2-element kernel of $J_P$; decoupling placement, context, and path preserves trajectory order invisible at terminal endpoints.
- **Failing Twin:** Reconstructing $x$ from $(\Delta_P(x), H_C(x))$ without polarity $\lambda(x)$ aliases $x$ with $x \oplus \mathtt{0x7F}$, and overwriting path identity from terminal scalar `(24, 63)` collapses `(16, 8)` and `(8, 16)`.

---

## 6. ASCII Horizon Delimiters (`FS / GS / RS / US`) as Typed Serialized Boundaries
**Space Bridged:** Between raw numeric control bytes inside unparsed data and active wire-format framing tokens enforcing unambiguous 4-tier hierarchy (`file > group > record > unit`).
In stream serialization, the four ASCII separator control bytes `FS = 0x1C` (File / Corpus), `GS = 0x1D` (Group / Stratum), `RS = 0x1E` (Record), and `US = 0x1F` (Unit / Occurrence) define a strict 4-tier containment hierarchy matching `file > group > record > unit` (`TR50`). Crucially, these numeric codes isolate structure **only** when actually serialized, escaped or excluded from payloads, and actively parsed as boundary tokens — raw appearance inside unframed payload bytes confers no isolation guarantee.
- **Reason:** Disjoint non-payload delimiter tokens establish unambiguous parse trees (exact injectivity on delimiter-free payloads) without separate out-of-band length headers.
- **Failing Twin:** Concatenating unframed strings `["ab", "c"]` and `["a", "bc"]` yields the identical byte sequence `"abc"`, while assuming arbitrary byte values `0x1C..0x1F` inside unparsed data mark structural boundaries fabricates non-existent delimitation.
