---
title: 'AXIOMS & pure-relations: Exact Integer, Rational, and Split-Epimorphic Verification in Zero-Dependency Python'
tags:
  - Python
  - exact arithmetic
  - formal verification
  - relational algebra
  - coding theory
  - causal inference
authors:
  - name: TheCosmicPattern
    affiliation: 1
affiliations:
  - name: Independent Researcher
    index: 1
date: 06 December 2026
bibliography: paper.bib
---

# Summary

Software pipelines, statistical estimators, and discrete hardware models routinely project a structured state $x \in K$ onto a reduced representation $q(x) \in I$, pick a section $s(q(x))$ satisfying $q \circ s = \mathrm{id}_I$, and discard the kernel residual $r(x) = x - s(q(x))$. Dropping that remainder erases integer torsion, collapses distinct types (`False == 0`), masks joint matrix non-positivity behind valid $2 \times 2$ minors [@Simpson1951], and breaks modular arithmetic at wrap boundaries. `pure-relations` (hosted in the `axioms` repository) is a zero-dependency, zero-float Python (`>= 3.9`) verification library paired with `15` mutually transitive Core Axiom Faces arranged on the complete graph $K_6$, `23` domain compendia, `165` typed mathematical objects, `200` reversible cross-domain transitions, `36` structural theorems, and `16` executable counterexample diagnostics.

# Statement of Need

Floating-point heuristics and single-lens abstractions hide representation-boundary defects that only surface when two views are coupled:

1. **Type and Wrap Collisions**: Signed fixed-width negation (`-(-128)` in 8-bit arithmetic), Python's `False == 0` coercion, and ASCII case-bit flips (`ch ^ 0x20` failing on Greek `Π` where bit 5 carries into bit 6) all stem from dropping carry or domain tags.
2. **Local-vs.-Global Failure**: Every pairwise $2 \times 2$ Schur minor can remain strictly positive (`+9/25 > 0`) while the joint $3$-way Schur complement turns negative (`-7/25 < 0`), mirroring Simpson-type aggregation reversals [@Simpson1951] and unpolarized Horn closure hallucinations [@Ganter1999].
3. **Rational vs. Integral Invariants**: Rational Gaussian elimination erases unimodular torsion invariants captured by the integral Smith Normal Form [@Smith1861], while Moore–Penrose $L^2$ pseudoinverses smear sparse graph faults across healthy edges instead of isolating them via cographic min-cut distance [@Stoer1997].

`pure-relations` provides an exact `int`, `fractions.Fraction`, and validated rational-interval engine (`0` floats anywhere in the package AST) so every structural invariant is paired with both a constructive proof witness (`Reason:`) and a minimal failing perturbation (`Failing Twin:`).

# Architecture and Core Capabilities

The core abstraction is `SplitEpimorphism`, modeling exact split sequences

$$0 \longrightarrow \ker(q; s) \stackrel{\iota}{\longrightarrow} K \underset{s}{\stackrel{q}{\rightleftarrows}} I \longrightarrow 0$$

with explicit residual retention $x = s(q(x)) + (x - s(q(x)))$. Across `68` classes, `76` `PUBLIC_API` exports, and `48` CLI modes (`python3 -B -m pure_relations`), the library provides:

- **Relational & Schema Auditing**: `Whole`, functional-dependency and alias-fiber auditing, `SectionedInt` lossless wrapping, and strict separation of `0`, `()`, `False`, and out-of-domain `VOID`.
- **Exact Linear, Integral & Coding Solvers**: Integral Smith Normal Form (`smith_normal_form_Z`), exact rational Simpson `do`-calculus, binary `[7,4,3]`, `[8,4,4]`, and Golay `[24,12,8]` syndrome decoders, and dual IEEE/Castagnoli CRC-32 checks.
- **Validated Interval Completion**: `CertifiedCompletionEngine` blocks uncertified finite truncations whenever the remainder bound straddles the decision threshold (`AMBIGUOUS` vs. `CERTIFIED`).
- **$K_6$ Axiom Topology & Adversarial Verification**: `15` Core Axiom Faces over six structural roles (`V0`–`V5`, `120` directed triangle cross-links) are audited alongside `445/445` internal package checks, `31/31` independent adversarial probes (`verification/probes.py`), and `9/9` release, AST zero-float, link, and clean-room gates (`verification/self_audit_axioms.py`).

# Scope and Limitations

All theorems and checks proven by `pure-relations` are finite and exact; open infinite conjectures referenced in `atlas/OPEN_FRONTIERS.md` are explicitly marked open rather than claimed resolved. The pure-Python stdlib implementation prioritizes exactness and auditability over SIMD or GPU throughput.

# References
