# Working with the Axioms examples

A partial sum of 1.01 has crossed 1. Has the full sum crossed it? If the remaining terms can change the sum by 0.1 in either direction, both answers are possible. If they can change it by at most 0.005, the full sum exceeds 1. The first example in the quickstart makes that distinction using exact fractions. Try a partial sum of exactly 1 with zero remainder. The threshold calculation certifies equality and leaves its strict-comparison flag false.

---

## Choose a question

| What do you want to do? | Where to start |
|---|---|
| Run the threshold example, then try an integer constraint, an adjusted rate or a lookup on changing data | [Python quickstart](PURE_RELATIONS_QUICKSTART.md) |
| Find a concrete case where an inference fails | [Sixteen counterexamples](F1_16_LIES.md) |
| Interpret an entry from `--explain-misunderstandings` | [Diagnostic reference](../atlas/MISUNDERSTANDINGS.md) |
| Keep the same two residuals but change how many signals are hidden | [Withdraw one, then two](F1_16_LIES.md#what-if-the-named-signals-stay-fixed) |
| Locate an argument, the meaning of a symbol or the expected test results | [Repository index](../INDEX.md) · [Release evidence](../INDEX.md#release-evidence) |

---

## 2. Repository Structure & Verified Scope

Run a block from [the counterexamples](F1_16_LIES.md) with just the Python standard library. Inspect `witness`. Then compare the result at the same diagnostic with `python3 -B -m pure_relations --explain-misunderstandings M03`, replacing `M03` with the number on your example.

Try changing the proposed target correlations while leaving the predictors alone. In M03 each matrix tested still includes the target. In M13 the two interior rates belong to different matrices with the same effective stiffness. [Follow the elimination](../relations/time_timing_rhythm_and_coupled_choreography.md#memory) to see why the initial response depends on whether you retain position or velocity history.

The [package](../pure_relations/__init__.py) uses integer and rational arithmetic, including certified intervals. The [numerical comparison](../verification/verify_relational_arithmetic.py) and the [floating-point experiment](F1_16_LIES.md) intentionally study different numerical questions.

---

## 3. How `axioms` Connects to Companion Publications

* [Relational Distinction](https://github.com/TheCosmicPattern/relational-distinction) and [Collatz](https://github.com/TheCosmicPattern/collatz) compare a last digit with the starts and histories that can realize it.
* [Dossiers](https://github.com/TheCosmicPattern/dossiers) and [Notes](https://github.com/TheCosmicPattern/notes) connect an operation to a worked example and a proof. [Exact Residuals](https://github.com/TheCosmicPattern/exact-residuals) and [Kernels](https://github.com/TheCosmicPattern/kernels) test which information survives a measurement or an arithmetic operation. Each supplies its own conditions. The [open problems](../atlas/OPEN_FRONTIERS.md) need further arguments.

---

## 4. Automated Verification for `shipping_pack/`

The [shipping verifier](verify_shipping_pack.py) runs the examples in ordinary and optimized Python. It compares each card’s named results with the corresponding library calculation after the block has run. In the quickstart it also checks which documented operations ran. A second interval example cannot stand in for the adjusted-rate example even if every block exits successfully.

```bash
python3 -B shipping_pack/verify_shipping_pack.py
```

To check the [census](../CENSUS_MANIFEST.tsv) use `python3 -B verification/self_audit_axioms.py --check-manifest`. This preserves the supplied observations. The census covers the core texts, terminology tables, license, notice, package metadata and code, verification programs and this pack. Its times record earlier observations. Contents must match even on a machine with different file times. The [release instructions](../CONTRIBUTING.md) distinguish checking an edition from recording an edited one.
