# Getting started with `pure-relations`

What conclusion do the inputs warrant? The examples below show how that answer changes with an error bound, an integer constraint, a weighting rule or an additional record. Each example runs independently.

From the repository root, run `python3 -m pip install --no-deps .` in a Python 3.9+ virtual environment. With that environment active, the imports and the `pure-relations` command also work outside the checkout. The package uses the standard library. Supply exact quantities as integers or `Fraction` objects. The exact input checks reject Python floats.

---

## Is the sum above the threshold?

The partial sum is 101/100 and the threshold is 1. With a tail of magnitude at most 1/10, the final sum could fall on either side. Tighten the bound to 1/200 and even the smallest possible sum is 201/200.
```python
from fractions import Fraction
from pure_relations import CertifiedCompletionEngine

bad  = CertifiedCompletionEngine.archimedean_truncation_audit(Fraction(101, 100), Fraction(1, 10), Fraction(1))
good = CertifiedCompletionEngine.archimedean_truncation_audit(Fraction(101, 100), Fraction(1, 200), Fraction(1))
if (bad["separation_status"], good["separation_status"]) != ("AMBIGUOUS", "POSITIVE"):
    raise ValueError("The two tail bounds should give different conclusions")
equal = CertifiedCompletionEngine.archimedean_truncation_audit(1, 0, 1)
if (equal["separation_status"], equal["certified_strict"]) != ("ZERO", False):
    raise ValueError("An exact tie certifies equality")
```

## Can integer inputs produce the requested output?

The diagonal matrix below is invertible over the rationals. With integer inputs it reaches exactly the outputs whose first coordinate is even and whose second is divisible by six. For example, it reaches (2, 6) and misses (2, 5). The Smith normal form records both divisibility conditions. The quotient is $\mathbb{Z}/2\mathbb{Z}\oplus\mathbb{Z}/6\mathbb{Z}$.
```python
from pure_relations import smith_normal_form_Z

res = smith_normal_form_Z([[2, 0], [0, 6]])
if res["invariant_factors"] != (2, 6) or not (res["uav_equals_d"] and res["unimodular_ok"]):
    raise ValueError("Expected integer changes of basis with invariant factors 2 and 6")
```

## Which population weights enter the comparison?

Each key in the count table is $(Z,X,Y)$. Within the rows with $X=1$, seven of twenty have $Y=1$. Under the model in which $Z$ suffices for adjustment and both treatment levels occur in each stratum, average the two stratum-specific rates using the original population weights. The resulting rate is 1/2. The table supplies the counts; the adjustment assumption is what permits the intervention interpretation.
```python
from pure_relations import InformationAndCausationEngine
from fractions import Fraction

simpson = {(0,0,1):8, (0,0,0):8, (0,1,1):3, (0,1,0):1, (1,0,1):0, (1,0,0):4, (1,1,1):4, (1,1,0):12}
out = InformationAndCausationEngine.structural_causal_do_intervention(simpson, intervene_x=1, target_y=1)
if (out["obs_P_y_given_x"], out["do_P_y_given_do_x"], out["confounding_gap"]) != (
    Fraction(7, 20), Fraction(1, 2), Fraction(3, 20)
):
    raise ValueError("The observed and adjusted rates should differ by 3/20")
```

## Does a lookup still work when another record arrives?

In the first table each sum names one value of `x`. The larger table contains two records with sum zero, one with `x = -2` and one with `x = -1`. Looking up `x` by the sum alone is now ambiguous. Retaining `y` resolves the collision on these records.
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
if (guard["defect_small"], guard["defect_enlarged"], guard["overflow_alias_occurrences"]) != (0, 2, (1,)):
    raise ValueError("The added zero-sum record should break the original lookup")
if w_large.defect_size(["sum", "y"], "x") != 0:
    raise ValueError("The sum and y together should identify x on these records")
```

Now leave the middle record's `x` blank. Save the header `x,y,sum` and the three rows `-2,2,0`, `,1,0` and `1,1,2` in `sum.csv`. Run `pure-relations --audit-table sum.csv --known sum --target x`. The lookup holds on the two rows with both observations. The middle row has a known sum and an unread target. If the columns obey the additional equation `sum = x + y`, its missing value is −1. Enter it and run the same command: the two zero sums now reveal conflicting values of `x`. The table audit checks the records you supply; the inference of −1 uses the equation.

For incomplete tables, the same command reports the row indices behind each minimal lookup in `minimal_basis_domains` (numbered from zero). Two columns can each have a conflict-free lookup on different rows. Check `all_candidate_joint_rows` to see where those columns and the target were observed together.

## Run the diagnostic cases

The built-in suite exercises sixteen documented inference errors. Use the module command from the checkout or the console command from the installed environment.
```bash
python3 -B -O -m pure_relations --audit-misunderstandings default
# Or after `pip install .`:
pure-relations --audit-misunderstandings default
```

---

The [sixteen counterexamples](F1_16_LIES.md) explain the diagnostic cases. For a proof or an open question, use the [axioms](../axioms/), [theorem atlas](../atlas/THEOREM_ATLAS.md) or [open questions](../atlas/OPEN_FRONTIERS.md).

For applications in which the bit representation matters, [the hardware discussion](../relations/silicon_bit_routing_and_carriers.md) covers finite fields, carries, discrete Green’s kernels and bfloat16. [Kernels](https://github.com/TheCosmicPattern/kernels) supplies runnable C99 and Python implementations. [Dossiers](https://github.com/TheCosmicPattern/dossiers/tree/main/demonstrators) maintains independent examples in numerical integration, compression, codes, tomography and schema repair.
