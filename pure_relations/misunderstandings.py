"""Live zero-float diagnostic engine for humanity's misunderstandings around each part and the whole."""

from __future__ import annotations

from fractions import Fraction
from typing import Any

from ._primitives import VOID, AtLeast, det_Q, matmul_Q
from .ascii_sesscii_and_silicon import (
    AsciiSessciiAndBoundaryEngine,
    LingCodeScriptAndDissolutionEngine,
)
from .collatz_and_transport import (
    HFieldAndTransportEngine,
    PureOrderCarryBounceAndWalshEngine,
    ResidualTransportAndObstructionEngine,
)
from .completion_info_and_logic import (
    CertifiedCompletionEngine,
    FunctorialityAndComputabilityEngine,
    InformationAndCausationEngine,
)
from .algebra_and_geometry import HomologyStabilizerAndIdealEngine
from .kernel import (
    Differential,
    Horizonal,
    SectionedInt,
    Spatial,
    Temporal,
    Whole,
)
from .physical_constants import PhysicalConstantIncidenceEngine
from .timing_rhythm_and_differentials import (
    DifferentialSyndromeAndRetimingEngine,
    TemporalRhythmAndChoreographyEngine,
)
from .universal_transitions import UniversalTransitionBridgeEngine


def _fmt_exact(val: Any) -> str:
    if isinstance(val, Fraction):
        return str(val.numerator) if val.denominator == 1 else f"{val.numerator}/{val.denominator}"
    if isinstance(val, dict):
        return "{" + ", ".join(f"{k}: {_fmt_exact(v)}" for k, v in val.items()) + "}"
    if isinstance(val, (tuple, list)):
        return "[" + ", ".join(_fmt_exact(v) for v in val) + "]"
    return str(val)


def _audit_m01() -> dict[str, Any]:
    po = PureOrderCarryBounceAndWalshEngine.pure_order_1to1_vs_carrier_audit(128)
    w_mod = Whole.from_epimorphisms(
        range(12),
        {"m2": lambda x: x % 2, "m3": lambda x: x % 3, "m6": lambda x: x % 6},
    )
    reg_mut = w_mod.epimorphic_regime(["m2", "m3"], "m6")
    reg_trn = w_mod.epimorphic_regime("m2", "m3")
    ok = (
        po["odd_rank_injective"]
        and po["matches_N_sq"]
        and po["carrier_128_s2_classes"] == 8
        and po["carrier_128_s3_classes"] == 5
        and po["carrier_128_joint_classes"] == 27
        and reg_mut["regime"] == "MUTUAL_EQUIVALENCE"
        and reg_trn["regime"] == "TRANSVERSE_COMPLEMENTARITY"
    )
    return {
        "id": "M01",
        "scope": "whole",
        "title": "Single-Parent Foundation Illusion",
        "misunderstanding": "Some chosen base, number system, or parent container (radix-2, radix-10, Z, R) is the fundamental source of mathematical truth from which everything else merely derives.",
        "why_it_feels_true": "Every textbook chooses one container first to define operations, hiding the many-to-one collapse of the chosen representation.",
        "exact_law": "Any of the 15 K_6 Core Axiom Faces reproduces the others transitively; pure-order maps can be 1-to-1 while radix representations collapse exponentially (128 odd numbers collapse to 8 s_2 buckets and 5 s_3 buckets).",
        "live_witness": {
            "odd_count": 128,
            "pure_order_inv_sum": po["inv_sum"],
            "pure_order_1to1": po["odd_rank_injective"],
            "binary_s2_classes": po["carrier_128_s2_classes"],
            "ternary_s3_classes": po["carrier_128_s3_classes"],
            "joint_s2_s3_classes": po["carrier_128_joint_classes"],
            "mutual_regime_m2_m3_m6": reg_mut["regime"],
            "transverse_regime_m2_m3": reg_trn["regime"],
        },
        "whole_connection": "Grounds the Scene in non-privileged K_6 contact symmetry across all six relational poles before choosing any coordinate representation.",
        "core_faces": ["Face I", "Face II", "Face X", "Face XV"],
        "compendium": "relations/collatz_affine_transport_and_carry_order.md",
        "cli_command": "python3 -B -m pure_relations --audit-pure-order 128",
        "all_checks_passed": ok,
    }


def _audit_m02() -> dict[str, Any]:
    s128 = SectionedInt.from_int(-128, 256, section=lambda r: r - 256 if r >= 128 else r)
    neg128, neg_kappa = s128.neg()
    w_par = Whole.from_tuples(["x", "y", "z"], [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)])
    anti = w_par.anti_incidence()
    w_g = Whole.from_epimorphisms(
        [(g, a, b) for g in (0, 1) for a in (0, 1) for b in (0, 1)],
        {"obs1": lambda x: x[1], "obs2": lambda x: x[2], "gauge": lambda x: x[0]},
    )
    mb = w_g.mutual_blocking(["obs1", "obs2"], 0)
    ok = (
        s128.value == -128
        and neg128.value == 128
        and neg_kappa == 1
        and anti["not_count"] == 4
        and mb["all_conserved"]
        and mb["final_U"] == 0
        and mb["H_omega_size"] == 2
    )
    return {
        "id": "M02",
        "scope": "whole",
        "title": "Remainder and Exclusion Are Noise to Discard",
        "misunderstanding": "Remainders, wrap carries, and excluded states are disposable rounding artifacts rather than half of the structure.",
        "why_it_feels_true": "Modular displays wrap into small integers and lossy quotients feel compact until overflow or impossible inverse states hit.",
        "exact_law": "Every lossless view carries (quotient, section, residual), conserving U + E_ex = M along observation chains and preserving self-generated anti-incidence N(Omega).",
        "live_witness": {
            "sectioned_neg128_value": s128.value,
            "negated_exact_value": neg128.value,
            "retained_neg_carry_kappa": neg_kappa,
            "xor_anti_incidence_count": anti["not_count"],
            "mutual_blocking_conserved_U_plus_E": mb["all_conserved"],
            "remaining_alias_final_U": mb["final_U"],
            "gauge_fiber_size": mb["H_omega_size"],
        },
        "whole_connection": "Within one declared Scene, exclusions (residual closure) and section carries (transport) pair directly with observations (relational carrier) to close reconstruction cleanly.",
        "core_faces": ["Face I", "Face IV", "Face VI", "Face VIII"],
        "compendium": "relations/foundational_constructs_and_operators.md",
        "cli_command": "python3 -B -m pure_relations --audit-hfield-transport default",
        "all_checks_passed": ok,
    }


def _audit_m03() -> dict[str, Any]:
    nk3 = Differential.three_way_schur_nkot()
    rto = ResidualTransportAndObstructionEngine.residual_transport_semijoin_and_retraction_wall()
    sb = UniversalTransitionBridgeEngine.spectral_inertia_laguerre_and_boundary_obstruction_audit()
    tb = UniversalTransitionBridgeEngine.relative_offset_and_t_blind_trade_audit()
    ok = (
        nk3["schur_1way"] == Fraction(93, 125)
        and nk3["schur_2way"] == Fraction(9, 25)
        and nk3["schur_3way"] == Fraction(-7, 25)
        and rto["semijoin_pairwise_ok_global_empty"]
        and sb["singular_boundary_cross_coupling_det"] == -9
        and tb["t_blind_minimal_l1_norms_dim4"] == {1: 4, 2: 8, 3: 16}
    )
    return {
        "id": "M03",
        "scope": "whole",
        "title": "Pairwise and Local Checks Guarantee Global Consistency",
        "misunderstanding": "If every 2-way correlation, marginal slice, or diagonal sub-block is positive and consistent, the full joint system must be consistent.",
        "why_it_feels_true": "Testing pairs scales quadratically and suffices on trees, tempting intuition to ignore cyclic joins and dispersed multi-way tensors.",
        "exact_law": "Dispersed interaction sum_{|T|>=2} mu_f(T) can invert every 2-way sign; t-blind integer trades on {0,1}^k obey sharp l1 floor 2^(t+1), and singular boundary cross-coupling into ker(H_k) forces negative inertia despite positive diagonal blocks.",
        "live_witness": {
            "schur_1way": nk3["schur_1way"],
            "schur_2way_all_positive": nk3["schur_2way"],
            "schur_3way_joint_negative": nk3["schur_3way"],
            "semijoin_pairwise_ok_global_empty": rto["semijoin_pairwise_ok_global_empty"],
            "singular_boundary_det_H2": sb["singular_boundary_cross_coupling_det"],
            "t_blind_minimal_l1_norms_dim4": tb["t_blind_minimal_l1_norms_dim4"],
        },
        "whole_connection": "Links Face I joint witnesses and Face III 3-way Schur residuals with Face XI integral refinement.",
        "core_faces": ["Face I", "Face III", "Face IV", "Face XII"],
        "compendium": "relations/universal_transition_connections_and_relative_offsets.md",
        "cli_command": "python3 -B -m pure_relations --audit-universal-transitions default",
        "all_checks_passed": ok,
    }


def _audit_m04() -> dict[str, Any]:
    w_typed = Whole(
        ["oF", "o0", "oT", "o1", "v1"],
        ["val", "tag"],
        [(False, "A"), (0, "B"), (True, "C"), (1, "D"), (VOID, "E")],
    )
    w_src = Whole.from_tuples(("x", "y", "t"), [(0, 1, 0), (1, 1, 1), (0, 2, 1), (1, 2, 0)])
    topo = FunctorialityAndComputabilityEngine.check_topography(w_src, ["x", "y"], "t")
    gauge = UniversalTransitionBridgeEngine.invariant_type_and_gauge_holonomy_audit()
    ok = (
        len(w_typed.fiber("val", False)) == 1
        and len(w_typed.fiber("val", 0)) == 1
        and not w_typed.nt_aliases("val")
        and topo["all_relational_invariants_preserved"]
        and topo["coordinate_chart_artifact_exposed"]
        and gauge["general_k4_gauge_invariant"]
        and gauge["real_edge_freeze_misconfig_broken"]
    )
    return {
        "id": "M04",
        "scope": "whole",
        "title": "Shared Label, Equal Size, or Chart Equals Intrinsic Object",
        "misunderstanding": "Equal counts, identical variable spellings (like T or False vs. 0), or a particular gauge slice define the intrinsic object.",
        "why_it_feels_true": "In dynamically typed code False == 0 and on small examples two isomorphic charts happen to yield similar numbers.",
        "exact_law": "Strict object typing separates False != 0 != () != VOID; chart relabeling shifts coordinate spans as pure artifacts while preserving relational defects and gauge-invariant Q[i] Sachs loop holonomies.",
        "live_witness": {
            "false_fiber_size": len(w_typed.fiber("val", False)),
            "zero_fiber_size": len(w_typed.fiber("val", 0)),
            "void_creates_aliases": bool(w_typed.nt_aliases("val")),
            "relabel_preserves_intrinsic": topo["all_relational_invariants_preserved"],
            "relabel_shifts_chart_span": topo["coordinate_chart_artifact_exposed"],
            "general_k4_sachs_det": gauge["general_k4_all_complex_sachs_det"],
            "general_k4_gauge_invariant": gauge["general_k4_gauge_invariant"],
            "real_edge_freeze_misconfig_broken": gauge["real_edge_freeze_misconfig_broken"],
        },
        "whole_connection": "Joins Face I typed core, Face XV functorial topography, and Face IX/XI complex gauge invariance.",
        "core_faces": ["Face I", "Face IX", "Face XI", "Face XV"],
        "compendium": "relations/universal_transition_connections_and_relative_offsets.md",
        "cli_command": "python3 -B -m pure_relations --audit-category-topo default",
        "all_checks_passed": ok,
    }


def _audit_m05() -> dict[str, Any]:
    gauge = UniversalTransitionBridgeEngine.invariant_type_and_gauge_holonomy_audit()
    w_x = Whole(list(range(-5, 6)), ["x"], [(i,) for i in range(-5, 6)])
    inv_mid = w_x.involution_shift_regime("x", Fraction(3, 2), Fraction(3))
    inv_zero = w_x.involution_shift_regime("x", Fraction(0), Fraction(3))
    ok = (
        gauge["pauli_h2_nontrivial_with_pd_gram"]
        and inv_mid["defect_product"] == Fraction(9, 16)
        and inv_zero["defect_product"] == 0
        and inv_mid["vanishes_iff_c_in_0_q"]
    )
    return {
        "id": "M05",
        "scope": "whole",
        "title": "Every Obstruction Is Total Failure, and Symmetries Center at Midpoints",
        "misunderstanding": "A non-splitting cocycle invalidates inner-product positivity everywhere, and asymmetric dual steps should be reflected around their midpoint c = q/2.",
        "why_it_feels_true": "Visual symmetry prefers midpoints and textbook error flags rarely separate group splitting from positive-definiteness requirements.",
        "exact_law": "Obstructions partition strictly into REPAIRABLE coboundaries, DISPLACEABLE H^2 classes compatible with PD Gram forms (Pauli XZ = -ZX yet G_HS = I_4 > 0), and Sylvester INCOMPATIBLE negative inertia; affine involution defect product c(q-c)/4 vanishes strictly at endpoints {0, q}.",
        "live_witness": {
            "pauli_h2_nontrivial_with_pd_gram": gauge["pauli_h2_nontrivial_with_pd_gram"],
            "affine_midpoint_c3_over_2_defect_prod": inv_mid["defect_product"],
            "affine_endpoint_c0_defect_prod": inv_zero["defect_product"],
            "vanishes_iff_endpoints_0_or_q": inv_mid["vanishes_iff_c_in_0_q"],
        },
        "whole_connection": "Anchors DISCIPLINE Rule 3 and Face IV's three-way invariant separation across Face XII and Face VI.",
        "core_faces": ["Face IV", "Face VI", "Face IX", "Face XII"],
        "compendium": "relations/universal_transition_connections_and_relative_offsets.md",
        "cli_command": "python3 -B -m pure_relations --audit-universal-transitions default",
        "all_checks_passed": ok,
    }


def _audit_m06() -> dict[str, Any]:
    trunc = CertifiedCompletionEngine.archimedean_truncation_audit(
        Fraction(101, 100), Fraction(1, 10), Fraction(1)
    )
    lag = UniversalTransitionBridgeEngine.spectral_inertia_laguerre_and_boundary_obstruction_audit()
    fip = UniversalTransitionBridgeEngine.compact_fip_and_analytic_boundary_guard_audit()
    pm = TemporalRhythmAndChoreographyEngine.phase_moment_rank_and_step_descent_audit()
    ok = (
        trunc["separation_status"] == "AMBIGUOUS"
        and trunc["truncation_misleads"]
        and lag["pk_first_fail_levels_1_to_9"][7] == 8
        and lag["pk_first_fail_levels_1_to_9"][8] == 8
        and fip["compact_fip_passing_witness"]
        and fip["open_interval_fip_failing_twin"]
        and pm["j_final"] == Fraction(1, 256)
    )
    return {
        "id": "M06",
        "scope": "whole",
        "title": "Finite Checks and Truncated Ratios Settle Infinite Limits",
        "misunderstanding": "If partial sums pass a threshold, low-order Laguerre derivatives are positive, or normalized finite ratios equal 1, the infinite limit is guaranteed.",
        "why_it_feels_true": "Computer simulations stop at finite depth N, making hidden remainder bounds, open boundaries, and vanishing denominators invisible.",
        "exact_law": "Universal closure requires a compact target plus closed slices (or bound-free finite quotient D(q; g) = empty); partial sums require |S - theta| > R, Laguerre level m*(k) -> infinity evades finite checks where fixed H_2 catches all P_k, and T_{0,2m} = 1 can hide J_{0,2m} -> 0.",
        "live_witness": {
            "truncation_point_above_1": trunc["naive_truncation_claims_above"],
            "truncation_enclosure_status": trunc["separation_status"],
            "truncation_misleads": trunc["truncation_misleads"],
            "pk_first_fail_levels_1_to_9": lag["pk_first_fail_levels_1_to_9"],
            "compact_fip_ok": fip["compact_fip_passing_witness"],
            "open_0_1_fip_fails": fip["open_interval_fip_failing_twin"],
            "normalized_T_const_while_J8": pm["j_final"],
        },
        "whole_connection": "Connects Face X terminal horizons and Face XIII certified intervals cleanly to OPEN_FRONTIERS.",
        "core_faces": ["Face X", "Face XI", "Face XIII", "Face XV"],
        "compendium": "relations/residual_transport_and_compactification_walls.md",
        "cli_command": "python3 -B -m pure_relations --audit-interval default",
        "all_checks_passed": ok,
    }


def _audit_m07() -> dict[str, Any]:
    w_inf = Whole(
        [0, 1, 2, 3, 4, 5, "OUT"],
        ["m2", "m4"],
        [(0, 0), (1, 1), (0, 2), (1, 3), (0, 0), (1, 1), (VOID, VOID)],
    )
    s8 = w_inf.infranegative_spectrum("m2", "m4", 0, 99)
    w_bnd = Whole([0, 1, "B"], ["x", "y"], [(0, 0), (1, 1), (AtLeast(2), 1)])
    s8_b = w_bnd.infranegative_spectrum("x", "y", 0, 99)
    neg_comp_diffs = {((-(-1 - x)) - (-1 - (-x))) % 16 for x in range(16)}
    ok = (
        s8["attained_zero_forms"] == ("0", "VOID")
        and s8["4_VOID"] == frozenset({"OUT"})
        and s8["6_NIL_is_empty_tuple"]
        and s8_b["one_sided_bounds"] == frozenset({"B"})
        and neg_comp_diffs == {2}
    )
    return {
        "id": "M07",
        "scope": "part",
        "title": "All Zeros, Absences, and Complements Are One Operation",
        "misunderstanding": "Zero (0), missing data (None/NULL), empty set (), out-of-domain absence (VOID), and lower bounds mean the same thing; negation -x and bitwise complement ~x are interchangeable.",
        "why_it_feels_true": "Unvalidated serialization collapses missing fields to 0 or NULL, and two's complement blends ~x and -x.",
        "exact_law": "Eight distinct absence regimes and four zeros {(0,), (), a/0, VOID} remain disjoint; bitwise complement Comp(x) = -1 - x and negation Neg(x) = -x fail to commute by constant +2 modulo 2^w.",
        "live_witness": {
            "attained_zero_forms_with_void": s8["attained_zero_forms"],
            "void_ids": sorted(str(x) for x in s8["4_VOID"]),
            "one_sided_bound_ids": sorted(str(x) for x in s8_b["one_sided_bounds"]),
            "nil_empty_tuple_distinct": s8["6_NIL_is_empty_tuple"],
            "neg_comp_minus_comp_neg_mod16": sorted(neg_comp_diffs),
        },
        "whole_connection": "Grounds Axiom I.2, Axiom I.5, and GLOSSARY Section 1.3.",
        "core_faces": ["Face I", "Face IV", "Face VIII"],
        "compendium": "relations/foundational_constructs_and_operators.md",
        "cli_command": "python3 -B -m pure_relations --audit-terminology default",
        "all_checks_passed": ok,
    }


def _audit_m08() -> dict[str, Any]:
    # 9 occurrences: 4 positive (global share 4/9) split across transverse coarse groupings z1 and z2
    rows_simp = [
        ("z1_0", "z2_0", 1),
        ("z1_0", "z2_1", 1),
        ("z1_0", "z2_2", 0),
        ("z1_1", "z2_0", 0),
        ("z1_1", "z2_1", 1),
        ("z1_1", "z2_2", 0),
        ("z1_2", "z2_0", 1),
        ("z1_2", "z2_1", 0),
        ("z1_2", "z2_2", 0),
    ]
    w_simp = Whole.from_tuples(["z1", "z2", "outcome"], rows_simp)
    reg_t = w_simp.epimorphic_regime("z1", "z2")
    # Circular derivation DAG: g_copy derives from g and must NOT resolve g!
    w_circ = Whole(
        [0, 1, 2, 3],
        ["x", "g_copy", "y", "g"],
        [(0, 0, 0, 0), (0, 1, 1, 1), (1, 0, 0, 0), (1, 1, 1, 1)],
        derivation_graph={"g_copy": ("g",)},
    )
    acq = w_circ.minimal_acquisition(["x"], "g", exclude_derived_from_target=True)
    do_c = InformationAndCausationEngine.structural_causal_do_intervention(
        {(0, 0, 1): 8, (0, 0, 0): 8, (0, 1, 1): 3, (0, 1, 0): 1, (1, 0, 1): 0, (1, 0, 0): 4, (1, 1, 1): 4, (1, 1, 0): 12},
        intervene_x=1,
        target_y=1,
    )
    ok = (
        reg_t["regime"] == "TRANSVERSE_COMPLEMENTARITY"
        and acq["minimal_role_sets"] == (frozenset({"y"}),)
        and do_c["obs_P_y_given_x"] == Fraction(7, 20)
        and do_c["do_P_y_given_do_x"] == Fraction(1, 2)
        and do_c["confounded"]
    )
    return {
        "id": "M08",
        "scope": "part",
        "title": "Data Tables: Groupings, Derived Copies, and P(Y|do(X)) == P(Y|X)",
        "misunderstanding": "Aggregated subgroup proportions reflect global truth, high-correlation derived features add independent evidence, and conditioning P(Y|X) equals causal intervention P(Y|do(X)).",
        "why_it_feels_true": "Unweighted contingency summaries erase backdoor confounders and derivation history unless provenance DAGs are retained.",
        "exact_law": "Transverse coarse groupings reverse subgroup majorities on invariant global support; derivation graphs G_deriv exclude target descendants from resolving witnesses; causal intervention replaces conditional slices with backdoor weights.",
        "live_witness": {
            "transverse_grouping_regime": reg_t["regime"],
            "circ_dag_excludes_derived_copy_picks": [sorted(s) for s in acq["minimal_role_sets"]],
            "obs_P_y_given_x": do_c["obs_P_y_given_x"],
            "do_P_y_given_do_x": do_c["do_P_y_given_do_x"],
            "confounding_gap": do_c["confounding_gap"],
        },
        "whole_connection": "Unifies Face I derivation blocking, mutual availability, and Face XIV intervention calculus.",
        "core_faces": ["Face I", "Face VIII", "Face XIV"],
        "compendium": "relations/foundational_constructs_and_operators.md",
        "cli_command": "python3 -B -m pure_relations --audit-info-causal default",
        "all_checks_passed": ok,
    }


def _audit_m09() -> dict[str, Any]:
    m2 = PhysicalConstantIncidenceEngine.mod2_integral_lift_audit()
    rp2 = HomologyStabilizerAndIdealEngine.simplicial_hodge_and_torsion(
        list(range(6)),
        [
            (0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 1),
            (1, 2, 4), (2, 3, 5), (3, 4, 1), (4, 5, 2), (5, 1, 3),
        ],
    )
    ok = (
        m2["solves_Ex_eq_2y_in_Z"]
        and m2["det_E"] == 2
        and (not m2["y_in_E_Zn_even_lift_possible"])
        and rp2["betti_Q"] == (1, 0, 0)
        and rp2["h1_torsion_Z"] == (2,)
    )
    return {
        "id": "M09",
        "scope": "part",
        "title": "Rational Solvability Over Q Preserves Integer Solutions and Torsion",
        "misunderstanding": "Dividing by det(E) = 2 in Q only rescales coordinates, so mod-2 compatibility or vanishing rational Betti numbers settles integer structure.",
        "why_it_feels_true": "Solving A x = y by Gaussian elimination over Q or floats hides denominator 2 inside decimal approximations.",
        "exact_law": "For E x = 2 y over Z, an even integer lift x in 2*Z^n exists iff y in E*Z^n; rational homology annihilates finite Z/2Z torsion identically until recovered by unimodular SNF over Z.",
        "live_witness": {
            "det_E": m2["det_E"],
            "solves_Ex_eq_2y_in_Z": m2["solves_Ex_eq_2y_in_Z"],
            "even_lift_in_2Z_possible": m2["y_in_E_Zn_even_lift_possible"],
            "rp2_rational_betti_Q": rp2["betti_Q"],
            "rp2_integral_h1_torsion_Z": rp2["h1_torsion_Z"],
        },
        "whole_connection": "Connects Face XI unimodular integer torsion with Face XII algebraic separation and Theorem 1.",
        "core_faces": ["Face II", "Face IV", "Face XI"],
        "compendium": "relations/topology_cup_products_and_discrete_curvature.md",
        "cli_command": "python3 -B -m pure_relations --audit-topology-and-curvature default",
        "all_checks_passed": ok,
    }


def _audit_m10() -> dict[str, Any]:
    l5 = DifferentialSyndromeAndRetimingEngine.five_layer_retiming_hierarchy_and_law4_audit()
    pin = UniversalTransitionBridgeEngine.universal_pin_calculus_and_fano_isolator_audit()
    hd = AsciiSessciiAndBoundaryEngine.horizon_delimiter_framing_audit()
    # Live raw bitwise-AND word fabrication vs complement-paired [7,4,3] check
    bm = Spatial.hamming743_bose_mesner()
    raw_words = [c for c in range(128) if Spatial.hamming743_decode(c)["syndrome"] == 0]
    cw_set = set(raw_words)
    fabricated_distinct = {
        a & b
        for i, a in enumerate(raw_words)
        for b in raw_words[i + 1:]
        if (a & b) not in cw_set
    }
    raw_and_false = len(fabricated_distinct)
    ok = (
        len(raw_words) == 16
        and bm["num_codewords"] == 16
        and raw_and_false == 28
        and l5["syn_only_cw_missed"] == 1920
        and l5["law4_rescued"] == 32640
        and pin["single_zero_pin_conceals_odd_parity"]
        and pin["fano_triple_moment_isolator_256x7_exact"]
        and hd["unframed_collision_witness"]
        and hd["roundtrip_exact"]
    )
    return {
        "id": "M10",
        "scope": "part",
        "title": "Codes, Bits, Pins, and Unframed Byte Streams",
        "misunderstanding": "Zero parity syndrome catches every error, raw bitwise AND closes linear codes, one zero check pin proves p = 0, and raw concatenation separates records without delimiters.",
        "why_it_feels_true": "Most random noise flips parity away from codewords, and small ASCII test strings appear readable without delimiters.",
        "exact_law": "Codeword slips yield syn = 0 (1,920/32,640) and single zero pins conceal p = 1 until paired via dual channels or Fano triples s_a ^ s_b ^ s_c = m; raw AND fabricates 28 false [7,4,3] words removed by complement pairing; unframed strings require FS/GS/RS/US.",
        "live_witness": {
            "raw_and_false_words_on_743": raw_and_false,
            "syn_only_codeword_slips_missed": l5["syn_only_cw_missed"],
            "dual_channel_rescued_of_32640": l5["law4_rescued"],
            "single_zero_pin_conceals_odd_parity": pin["single_zero_pin_conceals_odd_parity"],
            "fano_triple_isolates_moment_256x7": pin["fano_triple_moment_isolator_256x7_exact"],
            "unframed_ab_c_vs_a_bc_collides": hd["unframed_collision_witness"],
        },
        "whole_connection": "Bridges Face II parity codes and Face V/VIII delimiters via Compendia 5, 22, and 23.",
        "core_faces": ["Face II", "Face V", "Face VIII", "Face XII"],
        "compendium": "relations/polytemporal_retiming_plural_jitter_and_differential_upgrades.md",
        "cli_command": "python3 -B -m pure_relations --audit-ascii-sesscii default",
        "all_checks_passed": ok,
    }


def _audit_m11() -> dict[str, Any]:
    tr = TemporalRhythmAndChoreographyEngine.temporal_categories_and_rhythm_audit()
    ep = TemporalRhythmAndChoreographyEngine.four_epochs_and_open_tail_pigeonhole_audit()
    disp = TemporalRhythmAndChoreographyEngine.dispersive_delay_schur_memory_and_lag_cov_audit()
    jit_ok = Temporal.predecessor_jitter_decompose([0, 11, 19, 31, 39, 50], 10, 2)
    jit_drift = Temporal.predecessor_jitter_decompose([0, 12, 24, 36, 48, 60], 10, 2)
    ok = (
        tr["net_spatial_displacement"] == 0
        and tr["path_integrated_extent"] == 8
        and tr["lorentz_proper_separated"]
        and ep["barycenter_shift"] == Fraction(3, 2)
        and disp["dispersive_inversion_exact"]
        and (not jit_ok["secular_drift_detected"])
        and jit_drift["secular_drift_detected"]
    )
    return {
        "id": "M11",
        "scope": "part",
        "title": "Time, Duration, Epochs, Jitter, and Dispersion Are One Scalar Clock",
        "misunderstanding": "Net coordinate change equals elapsed extent, zero coordinate shift means stationary barycenter, bounded jitter and secular drift behave identically, and wave speed has one delay.",
        "why_it_feels_true": "Uniform Newtonian clocks flatten foliation parameter t, proper path arc-length, entropy flow, and dispersive group/phase delays into a single t.",
        "exact_law": "Closed loop 0 -> 3 -> -1 -> 0 has Delta t = 0 yet path extent 8; moving weight shifts barycenter by 3/2 at Delta x = 0; bounded jitter remains in [-2J, +2J] while drift escapes cumulatively; H_omega splits T_g from T_phi.",
        "live_witness": {
            "closed_loop_coboundary_delta_t": tr["net_spatial_displacement"],
            "closed_loop_path_extent": tr["path_integrated_extent"],
            "moving_frame_barycenter_shift_dx0": ep["barycenter_shift"],
            "bounded_jitter_secular_drift": jit_ok["secular_drift_detected"],
            "linear_drift_secular_detected": jit_drift["secular_drift_detected"],
            "dispersive_Tg_Tphi_split_exact": disp["dispersive_inversion_exact"],
        },
        "whole_connection": "Grounds non-Newtonian contact-derived timing in GLOSSARY Section 1.8 and Compendium 21.",
        "core_faces": ["Face I", "Face III", "Face VII", "Face IX"],
        "compendium": "relations/time_timing_rhythm_and_coupled_choreography.md",
        "cli_command": "python3 -B -m pure_relations --audit-timing-rhythm default",
        "all_checks_passed": ok,
    }


def _audit_m12() -> dict[str, Any]:
    tis = Differential.tissot_distortion_tensor([[Fraction(2), 0], [0, Fraction(1, 2)]])
    exc = Horizonal.rest_selectors_excursion_and_phase_minima()
    k4e = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    xt = [Fraction(0), Fraction(5), Fraction(-2), Fraction(11)]
    clean_d = [xt[v] - xt[u] for (u, v) in k4e]
    beta = [Fraction(0), Fraction(100), Fraction(0), Fraction(0)]
    biased_d = [clean_d[i] + (beta[v] - beta[u]) for i, (u, v) in enumerate(k4e)]
    mg_bias = Spatial.cycle_consistent_metric_guard(4, k4e, biased_d, [20] * 6)
    ok = (
        tis["is_equal_area"]
        and (not tis["is_conformal"])
        and tis["conformal_and_equal_area_iff_isometric"]
        and exc["excursion_commutator_exact"]
        and mg_bias["cycle_blind_bias_caught_by_metric"]
        and set(mg_bias["violated_edges"]) == {0, 3, 4}
    )
    return {
        "id": "M12",
        "scope": "part",
        "title": "Curved Preservation, Direct-Block Commutativity, and Zero Cycle Residuals",
        "misunderstanding": "Maps can preserve both angles and areas arbitrarily, commuting projected blocks imply overall commutativity, and zero cycle curl guarantees zero edge drift.",
        "why_it_feels_true": "Small flat patches hide Gaussian curvature, diagonal blocks hide intermediate excursions, and vertex potentials lie identically in ker(curl).",
        "exact_law": "Angle + extent preservation forces M = I_d; off-diagonal excursions P B Q A P - P A Q B P inject order defect even when [PBP, PAP] = 0; vertex bias delta_v lies inside ker(curl) and requires per-edge metric bounds.",
        "live_witness": {
            "tissot_equal_area_only": tis["tradeoff_class"],
            "tissot_anisotropy_ratio": tis["anisotropy_2d"],
            "excursion_commutator_nonzero_on_commuting_P": exc["excursion_commutator_exact"],
            "cycle_curl_zero_yet_edge_bias_caught": mg_bias["cycle_blind_bias_caught_by_metric"],
            "violated_k4_edges": sorted(mg_bias["violated_edges"]),
        },
        "whole_connection": "Connects Face III Gauss–Bonnet/Tissot curvature with Face IV loop-zero bias and excursion commutators.",
        "core_faces": ["Face III", "Face IV", "Face IX", "Face XI"],
        "compendium": "relations/topology_cup_products_and_discrete_curvature.md",
        "cli_command": "python3 -B -m pure_relations --audit-topology-and-curvature default",
        "all_checks_passed": ok,
    }


def _audit_m13() -> dict[str, Any]:
    disp = TemporalRhythmAndChoreographyEngine.dispersive_delay_schur_memory_and_lag_cov_audit()
    hfb = Horizonal.asymmetry_homometric_and_hidden_feedback()
    two_s = UniversalTransitionBridgeEngine.jacobi_two_site_cut_and_bond_flux_bridge_audit()
    ok = (
        disp["schur_E1"] == Fraction(5, 2)
        and disp["schur_E2"] == Fraction(5, 2)
        and disp["schur_static_aliased"]
        and disp["dynamic_kernel_separates"]
        and disp["driven_circulation_recovered"]
        and hfb["hidden_feedback_unique_output_nonunique_state"]
        and two_s["two_site_schur_greens_and_inertia_exact"]
        and two_s["unlinked_twin_breaks_offdiag"]
    )
    return {
        "id": "M13",
        "scope": "part",
        "title": "Eliminating Interior Coordinates Leaves Memoryless Static Equilibrium",
        "misunderstanding": "Taking a Schur complement or observing symmetric covariance C loses nothing essential, and non-unique internal state y prevents unique output o.",
        "why_it_feels_true": "Boundary observables match on single-step static stiffness and equilibrium fluctuation-dissipation sets J = 0.",
        "exact_law": "Distinct interiors K_2 vs K_8 share static Schur E = 5/2 yet carry 4x distinct memory kernels M(0); driven Lyapunov balance retains skew circulation J; hidden feedback gives unique output iff B ker(I - D) = 0; two-site Jacobi cuts retain bridge resolvent g_{M,LR}.",
        "live_witness": {
            "schur_K2_static_E1": disp["schur_E1"],
            "schur_K8_static_E2": disp["schur_E2"],
            "dynamic_memory_separates_K2_K8": disp["dynamic_kernel_separates"],
            "driven_skew_circulation_J_recovered": disp["driven_circulation_recovered"],
            "hidden_state_nonunique_output_unique": hfb["hidden_feedback_unique_output_nonunique_state"],
            "two_site_schur_unlinked_twin_broken": two_s["unlinked_twin_breaks_offdiag"],
        },
        "whole_connection": "Unifies Face IV block elimination, Face III memory/circulation, and Compendium 23 Section 5.",
        "core_faces": ["Face III", "Face IV", "Face VIII", "Face XI"],
        "compendium": "relations/continuum_transfer_and_operational_routing.md",
        "cli_command": "python3 -B -m pure_relations --audit-timing-rhythm default",
        "all_checks_passed": ok,
    }


def _audit_m14() -> dict[str, Any]:
    g = UniversalTransitionBridgeEngine.invariant_type_and_gauge_holonomy_audit()
    sp = UniversalTransitionBridgeEngine.spectral_inertia_laguerre_and_boundary_obstruction_audit()
    ok = (
        g["general_k4_gauge_invariant"]
        and g["real_edge_freeze_misconfig_broken"]
        and g["critical_half_psd_boundary"] == 0
        and g["refuted_1_over_sqrt3_at_4_over_7"] == Fraction(-121, 343)
        and sp["neg_weight_vs_neg_coord_shift_exact"]
        and sp["singular_boundary_cross_coupling_det"] == -9
        and sp["even_twin_l1_ge0_l2_neg151_l3_to_6_ge0"]
    )
    return {
        "id": "M14",
        "scope": "part",
        "title": "Single-Edge Real Slices, Single Laguerre Signs, and Uncoupled Diagonal Blocks",
        "misunderstanding": "Fixing non-tree edges real captures full cycle holonomy, C_3 positivity breaks at 1/sqrt(3), L_1 >= 0 guarantees real-rootedness, and PSD diagonal blocks guarantee H_N >= 0.",
        "why_it_feels_true": "Trees admit gauges flattening one spanning tree, and uncoupled minor checks pass cleanly when cross-coupling is ignored.",
        "exact_law": "Only general Q[i] Sachs cycle-cover determinants preserve multi-loop vertex gauge invariance; equal-magnitude C_n specializes strictly to r_* = 1/2 (-121/343 < 0 at r = 4/7); nonreal pairs escape L_1 (F(x) fails L_2 = -151 while L_3..L_6 >= 0); cross-coupling touching ker(H_k) forces det H_2 = -9.",
        "live_witness": {
            "general_k4_all_complex_sachs_det": g["general_k4_all_complex_sachs_det"],
            "real_edge_freeze_misconfig_broken": g["real_edge_freeze_misconfig_broken"],
            "chebyshev_c3_half_psd_boundary": g["critical_half_psd_boundary"],
            "refuted_1_over_sqrt3_at_4_over_7": g["refuted_1_over_sqrt3_at_4_over_7"],
            "singular_boundary_cross_coupling_det": sp["singular_boundary_cross_coupling_det"],
            "even_twin_l1_pass_l2_neg151": sp["even_twin_l1_ge0_l2_neg151_l3_to_6_ge0"],
        },
        "whole_connection": "Anchor for Theorems 34 and 35 in THEOREM_ATLAS and Refuted Models #11-#12.",
        "core_faces": ["Face III", "Face IV", "Face IX", "Face XII"],
        "compendium": "relations/universal_transition_connections_and_relative_offsets.md",
        "cli_command": "python3 -B -m pure_relations --audit-universal-transitions default",
        "all_checks_passed": ok,
    }


def _audit_m15() -> dict[str, Any]:
    mc = TemporalRhythmAndChoreographyEngine.multi_clock_cocycle_and_cwr_obstruction_audit()
    mt = UniversalTransitionBridgeEngine.multiplicative_tile_indicator_and_off_idempotents_audit()
    hn = UniversalTransitionBridgeEngine.honda_height_h_padic_valuation_audit()
    ok = (
        mc["two_part_resolves_subnanosecond"]
        and mc["ieee64_grid_collapses_1ns"]
        and mt["mixed_tile_indicator_in_0_1_exact"]
        and mt["collision_cancellation_witness_7_neg1"]
        and mt["off_aware_3powk_idempotent_partition_exact"]
        and mt["naive_off_collapse_failing_twin"]
        and hn["exact_valuation_equality_zero_loss"]
        and hn["deformed_denominator_failing_twin_v2_c16"] == 9
    )
    return {
        "id": "M15",
        "scope": "part",
        "title": "IEEE Floats, Linear Character Masks, and Formal-Group Lower Bounds Suffice",
        "misunderstanding": "Standard 64-bit floats resolve physical steps cleanly, linear (1 +- chi)/2 filters handle 0-ramified characters, smallest prime tiles avoid cancellation, and Honda slopes only satisfy weak O(log a) bounds.",
        "why_it_feels_true": "Doubles carry 53 bits and linear characters work on unramified units away from prime divisors.",
        "exact_law": "Two-part exact rationals resolve sub-nanosecond offsets collapsed by 53-bit significands; 3-state characters require quadratic idempotents (c^2 +- c)/2 and 1 - c^2; mixed-tile cancellation at 3, 5 reveals eta_S(7) = -1; height-h Honda exponentials satisfy exact equality v_p(c_{1+mq}) = m(p^h-p)/(p-1).",
        "live_witness": {
            "ieee64_collapses_1ns_vs_twopart": mc["ieee64_grid_collapses_1ns"],
            "subnanosecond_step_days": mc["subnanosecond_step_days"],
            "mixed_tile_collision_exposes_neg1_at_7": mt["collision_cancellation_witness_7_neg1"],
            "off_aware_3powk_idempotents_exact": mt["off_aware_3powk_idempotent_partition_exact"],
            "honda_slopes_per_m": hn["valuation_slopes_per_m"],
            "deformed_j2_twin_v2_c16": hn["deformed_denominator_failing_twin_v2_c16"],
        },
        "whole_connection": "Links Face XIII interval completion with Face II/XIV multiplicative tiles and Honda p-adic ultrametrics.",
        "core_faces": ["Face II", "Face IV", "Face XI", "Face XIII"],
        "compendium": "relations/universal_transition_connections_and_relative_offsets.md",
        "cli_command": "python3 -B -m pure_relations --audit-universal-transitions default",
        "all_checks_passed": ok,
    }


def _audit_m16() -> dict[str, Any]:
    eq = PhysicalConstantIncidenceEngine.dimensional_equipoise_kernel()
    gk = LingCodeScriptAndDissolutionEngine.greek_latin_case_seam_audit()
    tc = HFieldAndTransportEngine.transport_contract_audit()
    ok = (
        eq["equipoise_rank"] == 3
        and eq["open_extension_rank_with_Rgas"] == 4
        and eq["affine_rechart_invariant"]
        and eq["bare_kerD_breaks_under_shift"]
        and gk["latin_uniform_0x20"]
        and gk["post_seam_greek"] == 9
        and tc["valid_contract_ok"]
        and tc["missing_lift_rejected"]
        and tc["missing_boundary_rejected"]
    )
    return {
        "id": "M16",
        "scope": "part",
        "title": "Physical Units, Scientific Case, and Cross-Field Analogies Transfer Without Contracts",
        "misunderstanding": "Dimensional kernels omit scale balance sum lambda_k = 0, case toggling is uniformly ch ^ 0x20, and structural analogies transfer theorems automatically without lift or boundary fields.",
        "why_it_feels_true": "Basic SI groups work under fixed powers, ASCII Latin uppercase/lowercase flips uniformly by bit 5, and analogies feel self-evident.",
        "exact_law": "Affine-invariant equipoise I(S) = ker(D) cap ker(1^T) stays open under new constants (rank 3 -> 4 with R_gas); across Greek Pi..Omega arithmetic difference stays 32 while bitwise XOR u ^ l jumps from 0x20 to 0x60; cross-domain analogies become valid transports strictly when an 8-field contract passes.",
        "live_witness": {
            "si_equipoise_rank": eq["equipoise_rank"],
            "open_extension_rank_with_Rgas": eq["open_extension_rank_with_Rgas"],
            "bare_kerD_breaks_under_shift": eq["bare_kerD_breaks_under_shift"],
            "greek_post_seam_0x60_count": gk["post_seam_greek"],
            "contract_missing_lift_rejected": tc["missing_lift_rejected"],
            "contract_missing_boundary_rejected": tc["missing_boundary_rejected"],
        },
        "whole_connection": "Enforces Object-Before-Name in SYMBOL_CONVENTIONS, Compendium 9, and DISCIPLINE Rule 9.",
        "core_faces": ["Face I", "Face VII", "Face XII", "Face XIV"],
        "compendium": "relations/physical_constants_and_dimensional_incidence.md",
        "cli_command": "python3 -B -m pure_relations --audit-physical-constants default",
        "all_checks_passed": ok,
    }


_AUDIT_MAP = {
    "M01": _audit_m01,
    "M02": _audit_m02,
    "M03": _audit_m03,
    "M04": _audit_m04,
    "M05": _audit_m05,
    "M06": _audit_m06,
    "M07": _audit_m07,
    "M08": _audit_m08,
    "M09": _audit_m09,
    "M10": _audit_m10,
    "M11": _audit_m11,
    "M12": _audit_m12,
    "M13": _audit_m13,
    "M14": _audit_m14,
    "M15": _audit_m15,
    "M16": _audit_m16,
}


def _reject_non_str(val: Any, name: str) -> str:
    if isinstance(val, (float, complex)) or not isinstance(val, str):
        raise TypeError(f"{name} must be an exact str, got {type(val).__name__}")
    return val.strip()


class MisunderstandingDiagnosticEngine:
    """Zero-float live engine diagnosing humanity's 16 root misunderstandings across parts and whole."""

    @staticmethod
    def list_ids() -> tuple[str, ...]:
        """Return ordered tuple of all 16 declared misunderstanding diagnostic identifiers."""
        return tuple(_AUDIT_MAP.keys())

    @staticmethod
    def audit_misunderstanding(mid: str) -> dict[str, Any]:
        """Run exact zero-float verification for a single misunderstanding ID ('M01'..'M16')."""
        key = _reject_non_str(mid, "mid").upper()
        if key not in _AUDIT_MAP:
            raise ValueError(f"Unknown misunderstanding ID {mid!r}; expected one of {_AUDIT_MAP.keys()}")
        return _AUDIT_MAP[key]()

    @staticmethod
    def audit_all_misunderstandings(scope: str = "all") -> dict[str, Any]:
        """Run misunderstanding audits for 'all'/'default', 'whole' (M01..M06), 'parts' (M07..M16), or one ID."""
        raw = _reject_non_str(scope, "scope")
        low = raw.lower()
        if low in ("default", "all", ""):
            selected = tuple(_AUDIT_MAP.keys())
            norm_scope = "all"
        elif low == "whole":
            selected = tuple(f"M{i:02d}" for i in range(1, 7))
            norm_scope = "whole"
        elif low in ("part", "parts"):
            selected = tuple(f"M{i:02d}" for i in range(7, 17))
            norm_scope = "parts"
        else:
            up = raw.upper()
            if up not in _AUDIT_MAP:
                raise ValueError(
                    f"Invalid misunderstanding scope/ID {scope!r}; use 'all', 'whole', 'parts', or 'M01'..'M16'"
                )
            selected = (up,)
            norm_scope = up

        diagnostics = {mid: _AUDIT_MAP[mid]() for mid in selected}
        passed_count = sum(1 for v in diagnostics.values() if bool(v.get("all_checks_passed", False)))
        return {
            "scope": norm_scope,
            "total_count": len(diagnostics),
            "passed_count": passed_count,
            "all_checks_passed": passed_count == len(diagnostics),
            "diagnostics": diagnostics,
        }

    @staticmethod
    def format_human_report(selector: str = "all") -> str:
        """Render clean, plain-language + exact-rational diagnostic cards for human inspection."""
        res = MisunderstandingDiagnosticEngine.audit_all_misunderstandings(selector)
        lines = [
            "AXIOMS / pure_relations — Live Misunderstanding-to-Truth Explorer",
            f"Scope: {res['scope']} | Verified passing: {res['passed_count']}/{res['total_count']} (exact Z/Q, 0 float ops)",
            "=" * 78,
        ]
        for mid, entry in res["diagnostics"].items():
            status = "PASS" if entry["all_checks_passed"] else "FAIL"
            lines.extend(
                [
                    f"[{mid}] {entry['title']} ({entry['scope'].upper()} | {status})",
                    f"  Common assumption : {entry['misunderstanding']}",
                    f"  Why it feels true : {entry['why_it_feels_true']}",
                    f"  Exact law         : {entry['exact_law']}",
                    f"  Live witness      : {_fmt_exact(entry['live_witness'])}",
                    f"  Whole connection  : {entry['whole_connection']}",
                    f"  Core faces        : {', '.join(entry['core_faces'])} | {entry['compendium']}",
                    f"  Run standalone    : {entry['cli_command']}",
                    "-" * 78,
                ]
            )
        return "\n".join(lines)
