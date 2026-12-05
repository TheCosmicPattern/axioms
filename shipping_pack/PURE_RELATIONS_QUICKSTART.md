# `pure-relations` Quickstart — 5 Exact Audits in Zero-Dependency Python

> **What `pure-relations` Is:** A zero-dependency Python (`3.9+`) exact-arithmetic (`int` / `Fraction`) audit library (`~7 ms` lazy cold import) that **rejects runtime `float` values (`TypeError`)** and pairs every check with an explicit failing counterexample.
>
> Install locally via `pip install .` (zero external dependencies) or run directly with `python3 -B -m pure_relations`. Instead of reading all `68` exported classes on day one, start with these **five practical utilities** (all `-O`-safe).

---

## 1. Certified Rational Intervals (Catch Truncation & Floating-Point Lies)
- **Scene & situation:** An iterative series yields a running partial sum `101/100` above threshold `1`, while the remaining uncomputed tail can still swing by up to `+- 1/10` (`bad`) vs. `+- 1/200` (`good`).
- Never mistake a crossing partial sum for a proved inequality without comparing the margin against the tail bound:
```python
from fractions import Fraction
from pure_relations import CertifiedCompletionEngine

bad  = CertifiedCompletionEngine.archimedean_truncation_audit(Fraction(101, 100), Fraction(1, 10), Fraction(1))
good = CertifiedCompletionEngine.archimedean_truncation_audit(Fraction(101, 100), Fraction(1, 200), Fraction(1))
# bad["separation_status"] == "AMBIGUOUS", bad["truncation_misleads"] == True
# good["separation_status"] == "POSITIVE", good["certified_strict"] == True
```

## 2. Exact Integral Smith Normal Form (`U * A * V == D`, Catching Torsion Invisible Over $\mathbb{Q}$)
- **Scene & situation:** An engineer solves an integer constraint lattice $A x = y$ (for instance a 2-channel gear-ratio or crystal sublattice with coupling matrix `[[2, 0], [0, 6]]`) where rational Gaussian elimination sees an invertible matrix and hides indivisible remainders.
- Over $\mathbb{Z}$, diagonal invariant factors $d_i > 1$ expose the exact finite torsion subgroup $\mathbb{Z}/2\mathbb{Z} \oplus \mathbb{Z}/6\mathbb{Z}$ before coordinates divide away integers:
```python
from pure_relations import smith_normal_form_Z

res = smith_normal_form_Z([[2, 0], [0, 6]])
# res["invariant_factors"] == (2, 6), U * A * V == D with |det(U)| == |det(V)| == 1
```

## 3. Exact Rational Causal `do`-Calculus & Markov Data-Processing Audit
- **Scene & situation:** A clinical or observational contingency dataset tracks a confounder $Z$, an intervention/treatment $X$, and an outcome $Y$, where passive filtering $P(Y \mid X)$ mixes the confounder weights with treatment effect.
- Separate passive conditioning from surgical intervention $P(Y \mid \mathrm{do}(X))$ and verify Markov data-processing monotonicity with zero float rounding:
```python
from pure_relations import InformationAndCausationEngine

simpson = {(0,0,1):8, (0,0,0):8, (0,1,1):3, (0,1,0):1, (1,0,1):0, (1,0,0):4, (1,1,1):4, (1,1,0):12}
out = InformationAndCausationEngine.structural_causal_do_intervention(simpson, intervene_x=1, target_y=1)
# Passive P(Y=1|X=1) == Fraction(7, 20) vs. Surgical P(Y=1|do(X=1)) == Fraction(1, 2) (confounding_gap = 3/20)
```

## 4. Exact Functional-Dependency, Alias-Fiber & Scope-Enlargement Audit (`Whole`)
- **Scene & situation:** A validation rule checks whether a summary column `sum` determines coordinate `x` on an initial two-row dataset (`w_small`), and then a third record arrives outside that narrow sample (`w_large`) with the same `sum = 0` (`(-2, 2)` vs. `(-1, 1)`).
- Surface colliding alias pairs directly and audit `K -> K'` scope enlargement before deploying a local lookup rule into production:
```python
from pure_relations import Whole

w_small = Whole.from_dicts([
    {"x": -2, "y": 2, "sum": 0},
    {"x":  1, "y": 1, "sum": 2},
])
w_large = Whole.from_dicts([
    {"x": -2, "y": 2, "sum": 0},
    {"x": -1, "y": 1, "sum": 0},
    {"x":  1, "y": 1, "sum": 2},
])
guard = w_small.scope_enlargement(w_large, ["sum"], "x")
# guard["enlargement_breaks_determination"] == True  (defect 0 -> 2; overflow alias at row 1)
# w_large.defect_size(["sum", "y"], "x") == 0  (restored across enlarged scope K')
```

## 5. Run the Built-In 16-Misunderstanding Diagnostic Suite (`M01–M16`)
```bash
python3 -B -O -m pure_relations --audit-misunderstandings default
# Or after `pip install .`:
pure-relations --audit-misunderstandings default
```

---

## Connecting to the Wider `TheCosmicPattern` Ecosystem

`pure_relations` stays **100% standalone** (Python standard library only, verified in isolated temporary directories). This repository serves as the shared verification and foundational core alongside sibling `TheCosmicPattern` releases:

- **Domain Demonstrators & Benchmarks (`TheCosmicPattern/dossiers`):** Standalone zero-import Python demonstrators (`demonstrators/`) and quantitative benchmarks covering stabilizer codes, symplectic integrators, `bfloat16` lossless compression, sensor tomography, and relational schema repair.
- **Hardware, Coding & Physical Realizations:** Finite-field, `bfloat16` winding, discrete Green's kernels, and carry invariants formalized in [`../relations/silicon_bit_routing_and_carriers.md`](../relations/silicon_bit_routing_and_carriers.md) §5 connect exact algebra directly to integer/bitwise hardware paths without floating-point rounding.
- **Deep Theory & Counterexamples (This Repository):** Explore the `16` standalone counterexamples in [`F1_16_LIES.md`](F1_16_LIES.md), the `15` Core Axiom Faces ([`../axioms/`](../axioms/)), [`../atlas/THEOREM_ATLAS.md`](../atlas/THEOREM_ATLAS.md), and [`../atlas/OPEN_FRONTIERS.md`](../atlas/OPEN_FRONTIERS.md) alongside the `kernels` sibling repository (`TheCosmicPattern/kernels`) for C99 and Python exact-arithmetic weight kernels.
