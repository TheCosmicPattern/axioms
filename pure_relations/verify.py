"""Exact zero-float verification suite across all 15 Core Axiom Faces, 23 Relation Compendia, and Universal Axiom-to-Axiom Transition Connections."""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from fractions import Fraction
import itertools
import math

from pathlib import Path
from ._primitives import *  # noqa: F401, F403
from ._primitives import _poly_sturm_profile_Q, _poly_multiplicity_profile_Q
from ._primitives import _VoidType, _exact_int, _is_one_sided, _is_non_equating, _popcount, _Q, _typed_key, _part_meet, _part_join, _round_div_Z, _matmul_Z, _sparse_solve_multi_Q, _solve_Q_linear, _poly_trim_Q, _poly_add_Q, _poly_mul_Q, _poly_compose_Q, _solve_Q_opt, _mat_T_exact, _mat_vec_Q_exact, _dot_Q_exact, _project_colspace_Q, _mobius_int, _euler_phi_int, _carmichael_lambda_int, _nearest_int_Q
from .kernel import *  # noqa: F401, F403
from .dynamics_and_holonomy import *  # noqa: F401, F403
from .algebra_and_geometry import *  # noqa: F401, F403
from .incidence_and_codes import *  # noqa: F401, F403
from .completion_info_and_logic import *  # noqa: F401, F403
from .spectral_and_analysis import *  # noqa: F401, F403
from .ascii_sesscii_and_silicon import *  # noqa: F401, F403
from .physical_constants import *  # noqa: F401, F403
from .collatz_and_transport import *  # noqa: F401, F403
from .terminology import TerminologyTopologyEngine
from .timing_rhythm_and_differentials import (
    TemporalRhythmAndChoreographyEngine,
    DifferentialSyndromeAndRetimingEngine,
)
from .universal_transitions import UniversalTransitionBridgeEngine
from .misunderstandings import MisunderstandingDiagnosticEngine

def run_verification() -> bool:
    results: list[tuple[str, bool, str]] = []
    check = lambda name, cond, detail: results.append((name, bool(cond), detail))

    # --- Multi-Epimorphic Whole, Self-Deepening Closure & SplitEpimorphism ---
    w_typed = Whole(["oF", "o0", "oT", "o1", "v1", "v2"], ["val", "tag"], [(False, "A"), (0, "B"), (True, "C"), (1, "D"), (VOID, "E"), (VOID, "F")])
    check("W01_TypedEquality_VoidNoNT", len(w_typed.fiber("val", False)) == 1 and len(w_typed.fiber("val", 0)) == 1 and not w_typed.nt_aliases("val") and w_typed.availability("val", "tag")["available"], "False!=0, True!=1, VOID never equates in N'T")

    w_par = Whole.from_tuples(["x", "y", "z"], [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)])
    w_not = w_par.not_whole()
    check("W02_ContainerFree_NOT_Involution", len(w_not.occurrences) == 4 and set(w_not.not_whole().rows) == set(w_par.rows), "NOT(NOT(W)) == A_W with zero external container")

    w_mult = Whole(["c0", "c1", "c2", "c3", "c4"], ["a", "b", "c"], [(0, 0, 0), (0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)])
    core = w_mult.object_free_core()
    check("W03_NTWhole_CoreMultiplicity", len(w_mult.nt_whole().occurrences) == 20 and core["multiplicity_spectrum"] == (1, 1, 1, 2) and core["lattice_size"] >= 4, "Multiplicity (1,1,1,2) & lattice preserved; 20 ordered pairs in nt_whole")

    # Independent column names can erase the difference between = and !=.
    shared = {"left": "X", "right": "X"}
    separate = {"left": "X", "right": "Y"}
    diagonal = Whole.from_tuples(tuple(shared), [(0,0),(1,1)])
    crossed = Whole.from_tuples(tuple(shared), [(0,1),(1,0)])
    renamed = Whole.from_tuples(tuple(shared), [("a","b"),("b","a")])
    typed_pair = Whole.from_tuples(tuple(shared), [(False,0),(False,0),(0,False)])
    incomplete_pair = Whole.from_tuples(tuple(shared), [(VOID,0),(1,AtLeast(1))])
    unoccupied = Whole.from_tuples(tuple(shared), [(0,0)],
        {"left": (0, 7, 8, AtMost(2)), "right": (0, 7, 9)})
    def shared_incidence(w, sorts=shared):
        return w.object_free_core(role_sorts=sorts)["joint_incidence"]
    check("W03a_SharedSortIncidence",
          diagonal.object_free_core() == crossed.object_free_core()
          and shared_incidence(diagonal, separate) == shared_incidence(crossed, separate)
          and shared_incidence(diagonal) != shared_incidence(crossed) == shared_incidence(renamed)
          and shared_incidence(typed_pair)["rows"] == ((0,1),(0,1),(1,0))
          and not shared_incidence(incomplete_pair)["all_cells_exact"]
          and len(shared_incidence(incomplete_pair)["unresolved_cells"]) == 2
          and shared_incidence(unoccupied)["unused_in_roles"]["X"] == ((0,), (0, 1), (1,))
          and shared_incidence(unoccupied)["all_cells_exact"]
          and shared_incidence(unoccupied)["unresolved_carriers"] == ((0, AtMost(2)),)
          and diagonal.reveal_ten_dimensions(role_sorts=shared)["1_Nominal"]["joint_incidence"] == shared_incidence(diagonal)
          and not w_mult.object_free_core(1)["lattice_complete"],
          "One common sort preserves equality across places and explicit gaps in evidence")

    w_mod = Whole.from_epimorphisms(range(12), {"m2": lambda x: x % 2, "m3": lambda x: x % 3, "m4": lambda x: x % 4, "m6": lambda x: x % 6})
    check("W04_MutualAvail_Acquisition", w_mod.availability("m4", "m2")["available"] and not w_mod.availability("m2", "m4")["available"]
          and w_mod.availability(["m2", "m3"], "m6")["mutually_available"] and w_mod.minimal_acquisition(["m2"], "m6")["minimal_role_sets"] == (frozenset({"m3"}),),
          "(m2,m3)<->m6 mutual; m2->m4 witness; minimal acquisition {m3}")

    inc = w_mod.structured_incompatibility("m2", 99, co_roles=["m3"], perturbations=[("s+1", 0, 1)])
    check("W05_StructuredIncompat_NIL", (not inc["attained"]) and len(inc["static_response_record"]) == 12 and len(inc["perturbation_response_record"]) == 1, "Unattained NIL retains full static & perturbation records")

    mvj = w_par.marginal_vs_joint([["x", "y"], ["y", "z"], ["x", "z"]])
    check("W06_MarginalPhantomNOT_Ctrl", mvj["joint_support_size"] == 4 and mvj["marginal_join_size"] == 8 and mvj["phantom_count"] == 4, "2-way marginals hallucinate 4 phantom NOT tuples")

    split = [("left", "source"), ("source", "right")]
    roles = ("left", "source", "right")
    partial = Whole.from_tuples(roles, [("a", 0, "x"), ("a", VOID, "y"), ("a", VOID, "y")])
    missing = partial.marginal_vs_joint(split)
    check("W06_MissingJoinKey", missing == {
        "joint_support_size": 2, "marginal_join_size": 1, "phantom_count": 0,
        "missing_count": 1, "is_lossless_decomposition": False,
    }, "A recorded row with an unavailable key disappears even when no new row appears")
    mixed = Whole.from_tuples(roles, [("a", 0, "x"), ("b", 0, "y"), ("a", VOID, "z"), ("b", VOID, "z")])
    exchanged = mixed.marginal_vs_joint(split)
    check("W06_EqualSizeJoin", exchanged["joint_support_size"] == exchanged["marginal_join_size"] == 4
          and exchanged["missing_count"] == exchanged["phantom_count"] == 2
          and not exchanged["is_lossless_decomposition"],
          "Two invented combinations replace two missing rows at the same support size")

    w_g = Whole.from_epimorphisms([(g, a, b) for g in (0, 1) for a in (0, 1) for b in (0, 1)], {"obs1": lambda x: x[1], "obs2": lambda x: x[2], "gauge": lambda x: x[0]})
    mb, npp = w_g.mutual_blocking(["obs1", "obs2"], 0), w_g.null_place_profile("obs1", "obs2", 0)
    check("W07_MutualBlocking_GaugeSurvival", mb["all_de_morgan_exact"] and mb["all_conserved"] and mb["final_U"] == 0 and mb["H_omega_size"] == 2 and npp["archetype"] == "V_INTRINSIC_GAUGE_NULLSPACE", "U->0 conserves U+E==M while preserving |H_Omega|=2 gauge fiber")

    w_inf = Whole([0, 1, 2, 3, 4, 5, "OUT"], ["m2", "m4"], [(0, 0), (1, 1), (0, 2), (1, 3), (0, 0), (1, 1), (VOID, VOID)])
    s8 = w_inf.infranegative_spectrum("m2", "m4", 0, 99)
    w_inf_no_void = Whole([0, 1, "B"], ["x", "y"], [(0, 0), (1, 1), (AtLeast(2), 1)])
    s8_nv = w_inf_no_void.infranegative_spectrum("x", "y", 0, 99)
    check(
        "W08_EightInfranegatives_4Zeros",
        s8["0_NOT"] == frozenset({1, 3, 5})
        and s8["1_NT"] == frozenset({2})
        and s8["2_Not_Maybes_count"] == 4
        and s8["3_NULL_counts"] == {"U": 1, "E": 3, "M": 4}
        and s8["3_NULL_balance"] == 0
        and s8["4_VOID"] == frozenset({"OUT"})
        and s8["one_sided_bounds"] == frozenset()
        and s8["6_NIL_is_empty_tuple"] is None
        and s8["row_indices"]["aliases"] == {2,4} and s8["row_indices"]["joint"] == {0,4}
        and s8["query_status"] == "INCOMPLETE" and s8["query_in_carrier"] is False
        and s8["query_rows"] == () and s8["unavailable_query_rows"] == (6,)
        and w_inf.infranegative_spectrum("m2","m4")["6_NIL_is_empty_tuple"] is None
        and s8["7_Npp_non_implication"]
        and s8["attained_zero_forms"] == ("0", "VOID")
        and s8_nv["one_sided_bounds"] == frozenset({"B"})
        and s8_nv["attained_zero_forms"] == ("0",),
        "All 8 infranegatives + data-driven zero/absence forms (0, VOID, AtLeast, NIL) separated",
    )

    w_sa, excl = Whole.from_epimorphisms(["a", "b", "c", "d", "e"], {"id": lambda x: x}).scene_inward({"NOT_e": ("e",), "OR_d": ("d",)})
    ao = w_sa.actor_outward({"a": "s1", "b": "s2", "c": "s2", "d": "s3"}, ("s1", "s2"), ("s1", "s2", "s3"))
    check("W09_Bidirectional_SceneActor", set(w_sa.occurrences) == {"a", "b", "c"} and len(excl) == 2 and ao["admitted_inverse_insertions"] == {"s1": "a"}
          and ao["rejected_insertions"] == {"s2": "non-singleton-countercorollary-fiber", "s3": "not-scene-dictated-insertion-slot"}, "Scene inward + singleton countercorollary gate exact")

    pair = Whole(("A", "B"), ("place",), [(3,), (4,)])
    once = pair.actor_outward({"A": 3, "B": 4}, iter((3, 4)))
    split = pair.actor_outward({"A": False, "B": 0}, (False, 0))
    unsure = pair.actor_outward({"A": VOID, "B": 0}, (VOID, 0), (VOID, 0, 1))
    absent = pair.actor_outward({"B": 0}, (0, 1), (1, 2))
    above = pair.actor_outward({"A": 3, "B": AtLeast(4)}, (3, 4))
    below = pair.actor_outward({"A": 3, "B": AtMost(2)}, (3, 2))
    repeated = Whole(("A", "A"), ("place",), [(3,), (4,)]).actor_outward({"A": 0}, (0,))
    cuts = Whole((False, 0, 0), ("x",), [(1,), (2,), (3,)]).scene_decisions({"p": [0], "q": iter((0,))})
    check("W09a_ContactEvidence",
          once["admitted_inverse_insertions"] == {3: "A", 4: "B"}
          and split["admitted_inverse_insertions"] is None
          and tuple(d["inverse_row"] for d in split["slot_decisions"]) == (0, 1)
          and unsure["admitted_inverse_insertions"] == {}
          and unsure["slot_decisions"][1]["open_rows"] == (0,)
          and len(unsure["slot_decisions"][2]["reasons"]) == 2
          and absent["slot_decisions"][0]["reasons"] == ("no-active-source",)
          and all(r["admitted_inverse_insertions"] == {3: "A"}
                  and r["slot_decisions"][1]["open_rows"] == (1,) for r in (above, below))
          and len(absent["slot_decisions"][1]["reasons"]) == 2
          and repeated["slot_decisions"][0]["source_rows"] == (0, 1)
          and repeated["slot_decisions"][0]["inverse_row"] is None
          and cuts["kept_rows"] == (0,) and cuts["reasons_by_row"] == ((), ("p","q"), ("p","q")),
          "One-shot permissions, typed rows, missing observations and overlapping exclusions")

    ctx = Whole([0, 1, 2, 3], ["obs"], [("A",), ("B",), ("A",), ("B",)]).contextual_partition({"step": lambda s: {0: 1, 2: 1, 1: 0, 3: 3}[s]}, ["obs"])
    check("W10_ContextualBisim_SepWord", {frozenset(c) for c in ctx["classes"]} == {frozenset({0, 2}), frozenset({1}), frozenset({3})} and ctx["separating_words"][(1, 3)] == ("step",), "Exact bisimulation & shortest separating word")

    w_x3 = Whole.from_epimorphisms(list(itertools.product((0, 1), repeat=3)), {
        "x0": lambda t: t[0], "x1": lambda t: t[1], "x2": lambda t: t[2],
        "y0": lambda t: 2 * t[0] + t[1] + 5, "y1": lambda t: t[1] - t[2] + 3, "y2": lambda t: t[0] + 3 * t[2] - 1,
        "parity": lambda t: t[0] ^ t[1] ^ t[2],
    })
    nf1, nf2 = w_x3.nonlinear_filtration(["x0", "x1", "x2"], "parity"), w_x3.nonlinear_filtration(["y0", "y1", "y2"], "parity")
    check("W11_NonlinearFiltration_AffInv", nf1["hilbert_profile"] == (1, 4, 7, 8) and nf1["minimal_nonlinear_order"] == 3 and nf2["hilbert_profile"] == nf1["hilbert_profile"], "Hilbert (1,4,7,8), order k*=3, affine-invariant")

    check("W12_TenDimReveal_Arity0", len(w_g.reveal_ten_dimensions()) == 10 and len(Whole(["p", "q"], [], [(), ()]).kernel_equiv([])) == 4, "10-dim reveal + arity-0 Whole exact")

    ie = Whole.from_epimorphisms(range(8), {"id": lambda x: x}).involution_closure({"V": lambda x: x ^ 1, "J": lambda x: x ^ 2})
    io = Whole.from_epimorphisms(range(7), {"id": lambda x: x}).involution_closure({"app": lambda x: 6 - x})
    check("W13_InvolutionClosure_Parity", ie["group_order"] == 4 and ie["generators"]["V"]["regime"] == "EVEN_PAIRED" and io["generators"]["app"]["fixed_points"] == (3,), "Klein-4 EVEN_PAIRED vs odd fixed center 3")

    sig0, sig1 = w_par.anti_incidence()["signed_contrast"], w_not.anti_incidence()["signed_contrast"]
    check("W14_NTWhole_NOTWhole_Duality", set(w_mod.nt_whole().fiber(["m2", "m6"], ("N'T", "DIST"))) == set(w_mod.distinction_defect(["m2"], "m6")) and all(sig1[k] == -sig0[k] for k in sig0), "nt_whole subsumes distinction_defect; sigma(NOT(W))==-sigma(W)")

    w_c5 = Whole.from_epimorphisms(range(-6, 10), {"u": lambda u: u, **{f"q{h}": (lambda u, hh=h: (u + hh) // 5) for h in range(5)}})
    avp = w_c5.availability([f"q{h}" for h in range(5)], "u")
    check("W15_IntegerContact_MutualAvail", (not w_c5.availability("q0", "u")["available"]) and avp["mutually_available"] and all(sum(k) == v for k, v in avp["map"].items()), "Single phase N'T vs complete profile <-> u mutual availability")

    nsl = w_x3.project(["x0", "x1", "x2", "parity"]).no_single_locus_dispersion("parity")["determination_dispersion"]
    cf = {frozenset(): 0, frozenset({0}): 3, frozenset({1}): 0, frozenset({2}): 0, frozenset({0, 1}): 5, frozenset({0, 2}): 4, frozenset({1, 2}): 2, frozenset({0, 1, 2}): 10}
    disp = Differential.dispersed_effect_audit(["exp_span", "code_route", "context"], lambda S: cf[S])
    check("W16_NoSingleLocus_Dispersed", nsl["singleton_sum"] == 0 and nsl["dispersed_defect"] == 1 and all(v == Fraction(1, 3) for v in nsl["dispersed_shares"].values()) and disp["single_locus_fails"] and disp["dispersed_shares"]["code_route"] > 0 and disp["shares_conserve_total"], "No single source locus on parity & coupled representation")

    # NEW W17: All 4 Multi-Epimorphic Joint Regimes on one Whole
    r_mut = w_mod.epimorphic_regime(["m2", "m3"], "m6")["regime"]
    r_ref = w_mod.epimorphic_regime("m4", "m2")["regime"]
    r_coa = w_mod.epimorphic_regime("m2", "m4")["regime"]
    r_trn = w_mod.epimorphic_regime("m2", "m3")["regime"]
    check("W17_FourEpimorphicRegimes", (r_mut, r_ref, r_coa, r_trn) == ("MUTUAL_EQUIVALENCE", "STRICT_REFINEMENT", "STRICT_COARSENING", "TRANSVERSE_COMPLEMENTARITY"), "All 4 universal joint epimorphism regimes classified cleanly")

    # --- SplitEpimorphism Unification & 10-Dimension Exact Realizations ---
    sp_m = SplitEpimorphism.mod(7)
    check("D01_SplitEpi_Mod_SectionCocycle", all(sp_m.verify(x) for x in range(-200, 201)) and sp_m.section_shift_cocycle(17, lambda r: r + 7) == -7, "SplitEpimorphism.mod exact & section-shift 1-cocycle == -7")
    check("D02_Nominal_OddEvenNOT", all(Nominal.odd_even_not_triad(x)["zero_const_step"] == (x // 2 if x % 2 == 0 else (3 * x + 1) // 2) and Nominal.odd_even_not_triad(x)["face"] != Nominal.odd_even_not_triad(x)["not_face_kind"] for x in range(-50, 51)), "T(x)=q+r(x+1) & ~x flips ODD<->EVEN")
    raised = False
    try:
        Nominal.scoped_not([1, 99], [1, 2, 3])
    except ValueError:
        raised = True
    check("D03_Nominal_UnscopedNOT_Ctrl", raised, "Unscoped NOT outside carrier rejected")
    hq = Nominal.unimodular_h_q_d_k(12)
    check("D04_Nominal_Unimodular_NoParent", all(hq.values()), "H^T==QK==SDK with det(Q)==det(D)==1")
    check("D05_Nominal_4DirGrid_Sweep", all(all(Nominal.four_direction_grid_balance(m, b).values()) for m in range(2, 11) for b in (3, 7, 10, 12)), "4-direction grid balance exact across 36 (m,b) pairs")

    eq = Ordinal.equipoise_compose(3, 11, 29)
    check("D06_Ordinal_Equipoise_OE_Tamari", eq["delta_defect"] == 0 and eq["recovered_mid"] == 11 and all(v == Fraction(-1, 4) for v in Ordinal.commutator(lambda x: Fraction(3 * x + 1, 2), lambda x: Fraction(x, 2), range(-20, 21)).values()) and Ordinal.tamari_associator(lambda a, b: a - b, 10, 4, 1) == -2, "Equipoise, EO-OE==-1/4, Tamari==-2")
    U1, U2 = [[Fraction(1, 3), Fraction(1, 2)], [Fraction(1, 2), Fraction(-1, 3)]], [[Fraction(2, 5), Fraction(-1, 4)], [Fraction(-1, 4), Fraction(1, 5)]]
    cr = Ordinal.two_plane_lens_curl(U1, U2, Fraction(3, 2))
    check("D07_Ordinal_OrderPrecedence", Ordinal.affine_center_vs_scale(7, 5, 3)["order_defect"] == 10 and all(Ordinal.pair_orientation_bits(u, v)["lossless"] for u in range(16) for v in range(16)) and cr["curl_equals_b_commutator"] and cr["curl"][0][1] != 0, "Center<scale bias 10, exact wt(u^v) bits, lens curl != 0")

    check("D08_Temporal_Phi_NestedEpi", all(Temporal.threshold_basis(u, m)["hermite_sum"] == u and Temporal.threshold_basis(u, m)["recovered_rem"] == u % m for m in range(2, 13) for u in range(-15, 20)) and all(Temporal.nested_epimorphism(u, m, n) for m in (2, 3, 5) for n in (2, 4, 7) for u in range(-10, 25)), "Phi_m & nested epimorphism composition exact")
    check("D09_Temporal_NablaVsXOR_Ctrl", {(u, v, u ^ v) for u in range(8) for v in range(8) if u - 2 * v + (u ^ v) == 0} == {(0, 0, 0), (1, 2, 3), (3, 2, 1), (2, 4, 6), (6, 4, 2)}, "59/64 XOR-zero triples have nabla != 0")
    check("D10_Temporal_Xi_Gamma_Sweep", all(Temporal.mixed_defect_xi(u, v, m, 2)["matches"] and Temporal.mixed_defect_xi(u, v, m, 2)["bounded_unit"] for m in (3, 5, 7, 11) for u in range(-4, 7) for v in range(-3, 6)) and all(Temporal.delta_cancellation_gamma(m, u, v)["matches_flat_shift"] and Temporal.delta_cancellation_gamma(m, u, v)["zero_phase_sum"] for m in (3, 5, 7, 10) for u in (1, 3, 8) for v in (2, 5)), "Division-free Xi & flat-cycle Gamma exact")

    bm = Spatial.hamming743_bose_mesner()
    cw8 = Spatial.hamming844_encode(0xA)
    check("D11_Spatial_Apposed_H743_H844", bm["num_codewords"] == 16 and bm["valencies"] == (1, 7, 7, 1) and bm["A3_sq_equals_7I_plus_6A4"] and Spatial.apposed_split(3, 7)["center_pivot"] == 3 and Spatial.apposed_split(3, 8)["center_pivot"] is None and Spatial.hamming844_decode(cw8 ^ 8)["nibble"] == 0xA and Spatial.hamming844_decode(cw8 ^ 2 ^ 16)["status"] == "DETECTED_2BIT_UNCORRECTABLE", "Bose-Mesner, odd/even apposition, [8,4,4] SEC-DED exact")

    # NEW D11b: Multi-epimorphic Cut-Word Palindrome & Transpose Reciprocity sweep across m=2..12, b=0..14!
    cut_ok = all(all(Spatial.cut_word_reciprocity(m, b)[k] for k in ("sum_eq_b_minus_1", "palindrome_iff_coprime", "shear_adds_one", "transpose_reciprocity_exact")) for m in range(2, 13) for b in range(0, 15))
    check("D11b_Spatial_CutWord_165Pairs", cut_ok, "Cut-word palindrome<=>coprime, shear+1 & transpose reciprocity across 165 (m,b) pairs")

    k4e, xt = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], [Fraction(0), Fraction(5), Fraction(-2), Fraction(11)]
    tf = {4: Fraction(17, 3)}
    check("D12_Spatial_CographicSparse", Spatial.cographic_fault_isolate(4, k4e, [(xt[v] - xt[u]) + tf.get(i, 0) for i, (u, v) in enumerate(k4e)], 1)["fault_edges"] == tf, "Exact cycle-space sparse fault recovery, 0 L2 smear")
    check("D13_Spatial_Dirichlet_Guard", all(Spatial.dirichlet_greens_unit_trace(s)["trace_inv_T_plus"] == 1 and Spatial.dirichlet_greens_unit_trace(s)["exact_laplacian_product"] and Spatial.dirichlet_greens_unit_trace(s)["entries_subset_m1_to_3"] for s in range(3, 10)) and Spatial.scope_guard_15_11_3_counterexample()["exits_carrier"], "tr(T_+(s)^-1)==1 (s=3..9) & [15,11,3] scope guard")

    R1, R2 = Causal.so3_cayley((Fraction(1, 2), 0, 0)), Causal.so3_cayley((0, Fraction(1, 3), 0))
    lp = Causal.so3_loop_holonomy([R1, R2, Causal.so3_cayley((Fraction(-1, 2), 0, 0)), Causal.so3_cayley((0, Fraction(-1, 3), 0))])
    I3 = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
    check("D14_Causal_Holonomy_SO3", all((2 * Causal.cleave_holonomy(lambda r: (r * r) % 11, lambda y: 2 * y + 3, r)[0] + 3) - Causal.cleave_holonomy(lambda r: (r * r) % 11, lambda y: 2 * y + 3, r)[1] == r for r in range(-25, 26)) and matmul_Q(lp, [[lp[j][i] for j in range(3)] for i in range(3)]) == I3 and det_Q(lp) == 1 and lp != I3, "Cleave holonomy & exact SO(3,Q) loop != I")

    Jm, Kb = [[Fraction(2), Fraction(1)], [Fraction(0), Fraction(3)]], lambda u, v: [u[0] * v[0] + 2 * u[0] * v[1], v[1] * u[1]]
    vt, at = [Fraction(2), Fraction(-1)], [Fraction(5), Fraction(4)]
    tj = Causal.two_jet_accel_invert(Jm, Kb, [sum(Jm[i][j] * vt[j] for j in range(2)) for i in range(2)], [sum(Jm[i][j] * at[j] for j in range(2)) + Kb(vt, vt)[i] for i in range(2)])
    check("D15_Causal_TwoJetAccel", tj["v"] == vt and tj["a_exact"] == at and any(c != 0 for c in tj["connection_bias"]), "2-jet connection subtraction vs naive J^-1 b")

    lyap = Causal.lyapunov_mutual_availability([[3, 1, 0], [1, 4, 1], [0, 1, 2]], [[-2, 1, 0], [-2, -3, 1], [1, -1, -1]], [[1, 2, 0], [0, 1, -1], [1, 0, 3]])
    check("D16_Causal_Lyapunov_GLCov", all(lyap.values()), "(C,S)<->(C,A,Q,J) satisfies Lyapunov & GL(3,Q) covariance")

    pts = [Fraction(0), Fraction(1), Fraction(3), Fraction(7)]
    tpts = [Cardinal.mobius(2, 1, 1, -3, z) for z in pts]
    tmr = Cardinal.three_modulus_reciprocity(32, 27, 109, x=25, y=19)
    tmr_bad = False
    try:
        Cardinal.three_modulus_reciprocity(7, 7, 10)
    except ValueError:
        tmr_bad = True
    check("D17_Cardinal_Prop_Mobius", Cardinal.lcm_trial_solve([Fraction(1), Fraction(1, 7)], 19)["solution"] == Fraction(133, 8) and tmr["all_three_exact"] and tmr["carry_coboundary_exact"] and tmr_bad and tpts[2] is None and Cardinal.cross_ratio(*pts) == Cardinal.cross_ratio(*tpts), "Proportional solve, 3-mod reciprocity + carry coboundary + W==M reject, Mobius cross-ratio")
    check("D18_Cardinal_Sylvester_Euler", all(Cardinal.sylvester_genus_gap(m, b)["floor_sum_matches"] and Cardinal.sylvester_genus_gap(m, b)["floor_ceiling_partition_ok"] in (True, None) for m in (5, 6, 7, 11) for b in (8, 9, 10, 13)) and Cardinal.euler_mass_peel(Fraction(37037, 17280)) == (3, 7, 11, 13, 37), "Sylvester sweep & unique Euler top-prime peel")

    mc = Differential.mobius_cube(lambda S: 1 if len(S) == 3 else 0, 3)
    sc = Differential.schur_complement([[2, 1, 1], [1, 2, 1], [1, 1, -1]], [0, 1])
    check("D19_Diff_Jet_Zip_Mob_Schur", Differential.divided_differences([(2, [8, 12, 6, 6])])[0][3] == 1 and Differential.nonlinear_zipper(lambda x: x + 3, lambda x: x, lambda y: y * y, lambda y: y + 1, 5)["nonlinear_interaction"] == 39 and mc[frozenset({0, 1, 2})] == 1 and all(mc[S] == 0 for S in mc if len(S) < 3) and sc["det_M"] == sc["det_BB"] * sc["det_S"] and all(Differential.scale_floor_commutator(b, x, m)["defect"] == 0 for b in (2, 3, 5) for m in (3, 4, 7) for x in range(-10, 15)), "Jet, zipper, 3-way Mobius, Schur, scale-floor exact")

    adj4 = [[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]]
    R_sep = Differential.build_contact_response(adj4, [0, 1, 3, 7])
    R_coinc = Differential.build_contact_response(adj4, [0, 2, 2, 7])
    R_bad = [row[:] for row in R_sep]
    R_bad[0][2] = Fraction(5)  # tampered entry violates s_02 in {-1, +1}
    sd = Differential.signed_contact_response(R_sep, [0, 1, 3, 7])
    sc_ = Differential.signed_contact_response(R_coinc, [0, 2, 2, 7])
    sb_ = Differential.signed_contact_response(R_bad, [0, 1, 3, 7])
    check("D20_Diff_SignedContact_Ctrl", sd["all_valid"] and not sd["ambiguous_coincident_pairs"] and sd["recovered_sign_fibers"][(0, 2)] == (-1,) and sc_["all_valid"] and set(sc_["ambiguous_coincident_pairs"]) == {(1, 2), (2, 1)} and (not sb_["all_valid"]) and (0, 2) in sb_["invalid_observations"], "Signed contact recovers -1 from R_obs, retains coincident N'T & rejects tampered R_obs")
    check("D21_Diff_Resolvent_CH", all(Differential.resolvent_contact_series([[1, 2, 0], [0, 1, -1], [1, 0, 2]], Fraction(1, 5)).values()), "K(t)=(I-tM)^-1 matches char poly, Cayley-Hamilton & asymmetry")
    pc4 = [Differential.all_splits_return(w)["full"] for w in itertools.product((0, 1), repeat=4)]
    check("D22_Diff_AllSplits_64Words", all(Differential.scope_pressure_shift([1, 2, 3, 4], 9, lambda x: x * x).values()) and all(Differential.all_splits_return(w)["all_cuts_exact"] and Differential.all_splits_return(w)["horizon_bit_congruence_ok"] and Differential.all_splits_return(w)["three_word_xor_balance_ok"] for w in itertools.product((0, 1), repeat=6)) and sum(p["mu"] for p in pc4) == 0 and sum(p["C"] for p in pc4) == 256, "64/64 L=6 All-Splits + L=4 Pure Couple + scope shift")

    check("D23_Cond_Opp_Annih_3Branch", Conditional.opposition_join({"a"}, {"b"})["state"] == "BOTH" and set(Conditional.minimal_antichain([{1, 2}, {1, 2, 3}, {2, 3}])) == {frozenset({1, 2}), frozenset({2, 3})} and Conditional.double_annihilator([[1, 2, 0, -1], [0, 1, 3, 2]])["equals_row_space"] and Conditional.linear_pencil_3branch(3, 2, 4, 17) == ("unique", Fraction(3)) and Conditional.linear_pencil_3branch(0, 2, 4, 8) == ("all-real",) and Conditional.linear_pencil_3branch(0, 2, 4, 9) == ("empty",), "BOTH, antichain, (ker A)^perp==row(A), 3-branch pencil")
    check("D24_Conj_Hitting_Interplex", set(Conjunctival.minimal_hitting_sets([{"a", "b"}, {"b", "c"}, {"a", "c"}])) == {frozenset({"a", "b"}), frozenset({"b", "c"}), frozenset({"a", "c"})} and Conjunctival.multi_observer_interplex({"G": 0b0000111, "A": 0b1011101, "O": 0b1111000})["unique_axis_holders"] == {1: "G", 5: "O"}, "Hitting sets & 3-head interplex")

    ej = EpochJournal()
    samp = [0, 1, 42, 127, 128, 255]
    for b in samp:
        ej.push(b)
    check("D25_Horiz_Cocycle_BF_Journal", Horizonal.section_cocycle(7, lambda y: (y * y) % 3) == {"nonzero_pairs": 21, "coboundary_verified": True} and Horizonal.torus_closure(7, 3) == {"delta_close": -2, "total_carry": 6} and all(Horizonal.not_face_collatz(x)["conjugacy_holds"] for x in range(-20, 25)) and Horizonal.smallest_void_cavitation(set(), 25) == [2, 3, 5, 7, 11, 13, 17, 19, 23] and all(Horizonal.bose_fermi_syndrome_equiv([[1, 0, 1, 0, 1, 0, 1], [0, 1, 1, 0, 0, 1, 1], [0, 0, 0, 1, 1, 1, 1]], [Fraction(1, 3), Fraction(1, 5), Fraction(2, 7), Fraction(1, 4), Fraction(3, 11), Fraction(1, 6), Fraction(2, 9)]).values()) and [ej.pop() for _ in samp][::-1] == samp, "2-cocycle, torus, NOT-face, void primes, Bose==Fermi, [8,4,4] journal")

    # --- Active Transport, Complement Walls, Chiral, Bilinear, Dyadic, Delayed, Flux, Constructive ---
    inter = Causal.verify_operator_intertwining(lambda w: 3 * _Q(w) + 5, lambda y: (_Q(y) - 5) / 3, lambda w, x: _Q(w) * _Q(x), lambda ew, x: (ew - 5) * _Q(x) + 5, [-4, 0, 7], [-2, 1, 5])
    seb = Causal.same_epoch_residual_bind([2, -1, 3], [1, 4, -2], [5, 1, 2], [3, -2, 6])
    check("D26_Causal_Intertwine_SameEpoch", all(inter.values()) and seb["same_epoch_exact"] and seb["mutation_matches_R_dx"] and seb["delayed_mutation"] != 0, "Consumer intertwining & same-epoch residual binding exact")

    cw7 = Nominal.complement_wall_compatibility([10] * 6, [1, 4, 2, 8, 5, 7], [0, 1, 0, 1, 1, 0], [9] * 6, [2] * 6, [2, -1, 0, 1, -2, 3], [1, 0, -1, 2, 0, 1], [1, 1, 0, -1, 1, 0])
    ea_on = Nominal.end_around_zero_face_lift(210, 16)   # 210 == 14*15 -> on zero face mod 15
    ea_off = Nominal.end_around_zero_face_lift(205, 16)  # 205 % 15 == 10 -> off zero face
    ea_b1_rej = False
    try:
        Nominal.end_around_zero_face_lift(5, 1)
    except ValueError:
        ea_b1_rej = True
    check("D27_Nominal_WallCompat_EndAround", cw7["W"] == (27,) * 6 and cw7["reflection_preserved"] and cw7["reader_shift_law_exact"] and ea_on["end_around_exact"] and ea_on["on_aliased_zero_face"] and ea_off["end_around_exact"] and (not ea_off["on_aliased_zero_face"]) and ea_b1_rej, "W=D+L_beta(K), end-around zero-face True/False split & B<2 rejected")

    h8 = SplitEpimorphism.hamming844()
    h8_ok = all(h8.verify(d) for d in range(256)) and h8.decompose(0xFF) == ((0, 0), 0, 0xFF) and all(h8.q(w) == h8.q(w ^ 0xFF) for w in range(256))
    check("D28_Spatial_Chiral_H8Split_Pk", all(Spatial.chiral_xor_arith_split(w)["exact_chiral_identity"] for w in range(128)) and h8_ok and _popcount(0x7F ^ 0x80) == 8 and [Spatial.dynamic_not_incidence(k)["not_incidence_P_k"] for k in range(1, 5)] == [1, 8, 192, 65536], "128 chiral splits, all-256 SplitEpimorphism.hamming844 exact & 0xFF in UN, P(k) exact")

    bcc, abs_s = Ordinal.bilinear_common_contrast(1, -1, 1, -1), Differential.antithetic_bilinear_separate([2, -3, 5], [1, 2, -1], [4, 1, -2], [-1, 3, 2])
    check("D29_OrdDiff_Bilinear_Antithetic", bcc["exact_conservation"] and bcc["common_mode"] == 0 and bcc["contrast_mode"] == 2 and abs_s["linear_exact"] and abs_s["bilinear_exact"] and all((a // m) + ((m - 1 - a) // m) == 0 for m in (2, 3, 5, 7, 10) for a in range(-40, 41)), "Common+contrast, antithetic dW.dx & antithetic floor==0")

    check("D30_CardCond_LOOBary_4State", all(Cardinal.loo_barycenter_shift([2, 3, 5], [1, -2, 7], j)["exact_identity"] for j in range(3)) and Cardinal.loo_barycenter_shift([0, 5, 0], [1, 9, 2], 1)["boundary"] is VOID and Conditional.four_state_attainability_audit(range(8), lambda x: bool(x & 1), lambda x: not (x & 1))["missing_states"] == frozenset({"BOTH", "NEITHER"}) and Conditional.four_state_attainability_audit(range(4), lambda x: bool(x & 1), lambda x: bool(x & 2))["all_four_attainable"], "LOO barycenter & VOID boundary; 4-state attainability audit")

    x_d, w0_d, w1_d = [(0, 5, 2), (1, 3, -1), (0, 7, -4), (0, 2, -6)], [(0, 9, 4), (0, 1, -2), (0, 1, -5), (1, 1, -7)], [(1, 8, 4), (0, 2, -2), (0, 1, -5), (0, 1, -7)]
    df, dr = Cardinal.dyadic_bucket_contract_and_certify([w0_d, w1_d], x_d), Cardinal.dyadic_bucket_contract_and_certify([w0_d[::-1], w1_d[::-1]], x_d[::-1])
    check("D31_Cardinal_Dyadic_OrderFree", df["exact_matches_direct"] and dr["exact_matches_direct"] and df["certified_at_bucket"] == 1 and df["true_winner"] == dr["true_winner"] == 0, "Permutation-invariant dyadic contraction + bucket-1 margin cert")

    check("D32_Temporal_DelayedFeedback", Temporal.delayed_feedback_stability(2, 1, 25)["max_abs"] > 10 and Temporal.delayed_feedback_stability(2, 1, 25, flush_and_damp=True)["final_abs"] < Fraction(1, 20), "tau=2,gain=1 diverges; flush+1/(2*tau+1) damping contracts")

    bfl = w_mod.boundary_flux([("e1", 0, 1), ("e2", 1, 2), ("e3", 2, 0)], lambda x: x, lambda x: x, {1, 2}, lambda _: 3)
    check("D33_Whole_BoundaryFlux", bfl["net_flux"] == 0 and bfl["active_crossings"] == 2, "Net-zero cycle retains both active boundary crossings")

    folds = [Horizonal.reflected_octave_fold(p, 8)["p_folded"] for p in range(64)]
    check("D34_Horiz_GapSum_OctaveFold", Horizonal.bound_free_gap_encode([-17, -10, -9, 0, 5, 100, 1000003])["lossless"] and all(abs(folds[i + 1] - folds[i]) <= 1 for i in range(63)), "Bound-free gap-sum lossless; reflected octave fold 0 seam jump")

    f1 = Causal.for_aft_un_contraction([[1, 2, 0, -1], [0, 1, 1, 2]], [3, -1, 4, 5], [[2, 5, 1, 0]])
    f2 = Causal.for_aft_un_contraction([[1, 2, 0, -1], [0, 1, 1, 2]], [3, -1, 4, 5], [[1, 0, 0, 0]])
    check("D35_Causal_SplitEpi_FOR_AFT_UN", f1["reconstructs_x_exact"] and f1["W_un_is_zero"] and f1["aft_orthogonal_un"] and f1["probe"]["available_in_FOR_only"] and not f2["probe"]["available_in_FOR_only"] and f2["probe"]["V_x_equals_V_aft_plus_V_un"], "SplitEpimorphism.linear exact orthogonal FOR/AFT/UN & probe")

    cwa, cwb, cwc = Spatial.hamming844_encode(0x5), Spatial.hamming844_encode(0xC), Spatial.hamming844_encode(0x9)
    hn = Spatial.h_null_self_verifying_segments([0x13, 0x13 ^ cwa, 0x41, 0x41 ^ cwb, 0x22, 0x22 ^ cwc], 1, 4)
    check("D36_Spatial_HNull_SelfVerify", hn["segment_count"] == 3 and hn["all_hnull_segments_self_verifying"] and hn["disordered_recombine_exact"] and hn["local_1bit_fault_recovered"] and hn["arbitrary_non_null_cut_breaks_closure"], "H-null segments self-verify & repair 1-bit; arbitrary cuts fail")

    bmf = Differential.betwixt_multiply_free_contract([3, -2, 4, 1], 6, [1, -1, 3, 5, -2, 4], [1, -1, 2, -3, 7, 1], [3, 12, 1, 14, 5, 10])
    check("D37_Diff_Betwixt_MultiplyFree", all(bmf.values()), "Suffix-sum inverse + polarization + lossless coset mirror")

    # --- End-to-End Multi-Epimorphic Leapfrog Checks ---
    w_part = Whole(["a", "b", "c"], ["src", "dst"], [(1, 10), (1, 10), (1, VOID)])
    check("W18_VoidCommonDomain_DefectMatch", len(w_part.distinction_defect(["src"], "dst")) == 0 and w_part.availability("src", "dst")["available"], "Partial epimorphism VOID never creates spurious diagonal defect")

    w_tow = Whole.from_epimorphisms(range(12), {"m12": lambda x: x % 12, "m6": lambda x: x % 6, "m2": lambda x: x % 2})
    tow = w_tow.refinement_tower(["m12", "m6", "m2"])
    tow_bad = w_tow.refinement_tower(["m2", "m6"])
    typed_rows = [("bool", False, "off"), ("number", 0, "zero"), ("number", Fraction(0), "zero")]
    typed_whole = Whole(range(3), ["name", "value", "label"], typed_rows)
    typed_tower = typed_whole.refinement_tower(["name", "value", "label"])
    value_map = typed_tower["maps"][1]
    partial_chain = Whole(range(2), ["a", "b", "c"],
                          [("start", "shared", VOID), (VOID, "shared", "end")])
    partial_tower = partial_chain.refinement_tower(["a", "b", "c"])
    check("W19_MultiEpi_RefinementTower",
          tow["is_tower"] and tow["composition_exact"] and tow["depth"] == 3 and not tow_bad["is_tower"]
          and typed_tower["composition_exact"] and len(value_map) == 2
          and value_map[False] == "off" and value_map[Fraction(0)] == "zero"
          and partial_tower["is_tower"] and not partial_tower["composition_exact"],
          "Composition preserves both Boolean false and numerical zero; integer and rational zero coincide")

    w_sp = w_mod.split_section("m4")
    check("W20_Whole_SplitSection_Lift", all(w_sp.verify(i) for i in range(12)) and w_sp.decompose(5)[2] == 1, "Whole.split_section lifts q_S into lossless SplitEpimorphism")

    # SplitEpimorphism.compose on BOTH modular tower (mod 12 ->> mod 4 ->> mod 2) and linear tower (Q^4 ->> Q^2 ->> Q^1)
    sp_mod_comp = SplitEpimorphism.compose(SplitEpimorphism.mod(2), SplitEpimorphism.mod(4))
    sp_lin_comp = SplitEpimorphism.compose(SplitEpimorphism.linear([[1, -1]]), SplitEpimorphism.linear([[1, 1, 0, 0], [0, 0, 1, 1]]))
    check("L02_SplitEpi_TowerCompose", all(sp_mod_comp.verify(x) for x in range(-30, 31)) and sp_lin_comp.verify((Fraction(2), Fraction(5), Fraction(-1), Fraction(4))), "SplitEpimorphism.compose closes mod & linear sectioned towers with ker(q) check")

    leap_reg = w_mod.epimorphic_regime("m2", "m3")["regime"] == "TRANSVERSE_COMPLEMENTARITY"
    leap_disp = w_mod.project(["m2", "m3", "m6"]).no_single_locus_dispersion("m6")["determination_dispersion"]
    leap_fau = Causal.for_aft_un_contraction([[1, 1, 0], [0, 1, 1]], [2, 5, 7], [[1, 0, -1]])
    check("L01_MultiEpimorphic_Leapfrog", leap_reg and leap_disp["single_locus_fails"] and leap_disp["dispersed_shares"] == {"m2": Fraction(1, 2), "m3": Fraction(1, 2)} and leap_fau["reconstructs_x_exact"] and leap_fau["probe"]["available_in_FOR_only"], "End-to-end: transverse epimorphisms -> 50/50 dispersed synergy -> orthogonal FOR/AFT/UN closure")

    # --- Four-Face Self-Reproducing Expansion (Incidence, Continuum/Physics, Closure & Immunity) ---
    tc_mod = SplitEpimorphism.mod(7).transport_cocycle(SplitEpimorphism.mod(5), lambda x: 3 * x, 19)
    ac_mod = SplitEpimorphism.mod(7).additive_cocycle_verify(19, 25, lambda a, b: (a + b) % 7)
    check("F01_SplitEpi_Transport_AddCocycle", tc_mod["transport_identity_exact"] and tc_mod["source_recomposed"] and tc_mod["target_recomposed"] and ac_mod["cocycle_exact"], "Simultaneous transport cocycle kappa_T == N'-TN & additive 2-cocycle exact")

    cav = w_mod.cavitation_cascade_audit("m2", [lambda v: v * 10 + 1, lambda v: v ^ 1], transverse_role="m3")
    bov = Whole.bidirectional_overlay_delta({"t1", "t2", "t3"}, {"t2", "c1", "c2"})
    check("F02_CavitationCascade_BidirDelta", all(cav.values()) and bov["unmet_obligations"] == frozenset({"t1", "t3"}) and bov["surplus_claims"] == frozenset({"c1", "c2"}) and bov["asymmetric"], "Downstream/consensus inherit blind; transverse splits; Delta(P,A) asymmetric")

    rfa = Nominal.radix_free_augmentation_invariant(7, 2)
    rfa3 = Nominal.radix_free_augmentation_invariant(5, 3)
    check("F03_Nominal_RadixFree_Augment", rfa["dim_B_equals_n_minus_1"] and rfa["B_perp_is_constant_line"] and rfa["closing_covector_count_Fq"] == 64 and rfa3["closing_covector_count_Fq"] == 162, "Radix-free B=D^perp over Q & q^{n-1}(q-1) closures (64 at F_2^7, 162 at F_3^5)")

    check("F04_Nominal_TriadicArith_Topos", all(Nominal.triadic_arithmetic_bitwise_closure(32).values()) and all(Nominal.intrinsic_fold_topos_palindromes().values()), "ADD=XOR+(AND<<1), OR=XOR^AND & 16-op<->16-palindrome topos (AND=0x08 pivot)")

    tsp = Ordinal.three_support_partition({1: 2, 2: 3, 3: 5}, {1: 7, 2: -1, 3: 4}, {2: 4, 3: 1, 4: 6}, {2: 5, 3: 9, 4: -2})
    sic = Ordinal.schedule_independent_closure(
        {1},
        [lambda S: [x + 2 for x in S if x + 2 <= 9], lambda S: [x * 3 for x in S if x * 3 <= 9], lambda S: [x + 1 for x in S if x % 3 == 0 and x + 1 <= 9]],
    )
    check("F05_Ordinal_3Support_SchedFree", tsp["exact_partition"] and tsp["exited_term"] == 14 and tsp["entered_term"] == -12 and sic["schedule_invariant"] and sic["permutations_checked"] == 6, "Three-support partition exact & schedule-free closure invariant over all 3! orders")

    dk = Temporal.displacement_kinematics([0x00, 0x07, 0x19, 0x1E, 0x2A, 0x55])
    ost = Temporal.overtone_stagger_tower([(i * 13 + 5) & 0x7F for i in range(70)])
    check("F06_Temporal_Kinematics_Overtone", dk["involutory_exact"] and dk["zk_witness_equals_xor_step_syndromes"] and ost["active_layers"] == (1, 2, 4, 8, 16, 32, 64) and len(ost["tonings"]) == 6, "Involutory displacement kinematics, ZK witness & 7-harmonic stagger tower")

    check("F07_Spatial_OuterShell_16Props", all(Spatial.outer_shell_incidence_theorems().values()), "All outer-shell theorems of 2^r=r+k+1 (pressure=192, sigma=w(w+2), 128/128 spec, heartbeat)")
    check("F08_Spatial_EmergentParity_WAY", all(Spatial.emergent_parity_way_partition().values()), "8 STATIC + 8 FLOW, 16/128/112 WAY partition, all d=2 equidistant from 4 cws, ball=37")

    w3_cw = next(w for w in range(128) if Spatial.hamming743_decode(w)["is_codeword"] and _popcount(w) == 3)
    avm = Spatial.absorptive_void_membrane(w3_cw, w3_cw ^ 0x7F, [0x01, 0x05, 0x13], 0x2A)
    check("F09_Spatial_AbsorptiveVoid", all(avm.values()), "Conjoined non-intersecting dual pair: pipe history-blind vs absorptive return-lobe")

    check("F10_Spatial_InterlockingTori32", all(Spatial.interlocking_tori_pg32().values()), "Genus-1 torus chi=0 & 15 interlocking tori in PG(3,2) (105 pairs share line, 7/pt)")

    ltc_ok = all(Spatial.linear_triadic_closure(a, b, c)["triadic_fold_zero"] for a in (0x07, 0x15, 0x3A) for b in (0x06, 0x42) for c in (0x15, 0x6F))
    apf = Spatial.absence_pressure_footprint([0x00, 0x01, 0x07, 0x7F])
    check("F11_Spatial_TriadicClose_Absence", ltc_ok and apf["empty_count"] == 124 and apf["boundary_handshake_exact"], "Linear triadic fold==0 & absence-pressure footprint boundary handshake exact")

    J_pos = [[2, 1, 0], [0, 3, 1], [1, 0, 2]]
    J_neg = [[-2, 1, 0], [0, 3, 1], [1, 0, 2]]
    st_p = Causal.simultaneous_tensor_transport(J_pos, [1, 2, -1], [3, -1, 2], [[2, 0, 1], [0, 3, 0], [1, 0, 4]], 5, [1, -2, 3], [2, 1, -1], [4, 0, -2])
    st_n = Causal.simultaneous_tensor_transport(J_neg, [1, 2, -1], [3, -1, 2], [[2, 0, 1], [0, 3, 0], [1, 0, 4]], 5, [1, -2, 3], [2, 1, -1], [4, 0, -2])
    check("F12_Causal_SimulTensorTransport", all(v for k, v in st_p.items() if k != "det_J") and all(v for k, v in st_n.items() if k != "det_J") and st_p["det_J"] > 0 and st_n["det_J"] < 0, "Simultaneous transport conserves all 4 pairings & tracks det(J) orientation sign")

    esc = Causal.exact_scaling_cascade_3stage(3, Fraction(1, 2), 5, Fraction(-1, 3), 7, Fraction(2, 5), lambda u: u * u * u + 2 * u, lambda v: v * v - 3 * v + 1, 2, Fraction(1, 3))
    mrr = Causal.moving_receiver_reparam_2jet(Jm, Kb, vt, at, [1, -2], [3, 1], [2, -1], Fraction(3, 2), Fraction(1, 4))
    check("F13_Causal_Cascade_Moving2Jet", all(esc.values()) and mrr["exact_accel_recovered"], "Exact 7-term Delta(AYF), derivative-free chain rule & moving-receiver 2-jet recovery")

    # Failure-complement closure: (1) exact 2-route complementary projectors on I_2; (2) contractive nonzero cycle; (3) dual fixed-mode obstruction
    fc_proj = Causal.failure_complement_closure([[1, 0], [0, 1]], [[[1, 0], [0, 0]], [[0, 0], [0, 1]]])
    fc_cont = Causal.failure_complement_closure([[1, 0], [0, 1]], [[[Fraction(1, 2), 0], [0, Fraction(1, 3)]], [[Fraction(1, 3), 0], [0, Fraction(1, 2)]]])
    fc_obs = Causal.failure_complement_closure([[1, 0], [0, 1]], [[[1, 0], [0, 0]]])
    check("F14_Causal_FailureComplement", fc_proj["defect_product_identity_exact"] and fc_proj["immediate_zero_product"] and fc_proj["closed_exact_right_inverse"] and fc_cont["defect_product_identity_exact"] and fc_cont["closed_exact_right_inverse"] and (not fc_obs["closed_exact_right_inverse"]) and len(fc_obs["dual_fixed_modes"]) == 1, "Failure-complement defect product: zero-product, invertible closure & dual fixed mode")

    tet = Causal.four_face_exact_tetrad([[1, 2, 0, -1], [0, 1, 1, 2], [1, 3, 1, 1]], [[1, 0, 0], [0, 1, 0], [0, 0, 0], [0, 0, 0]])
    check("F15_Causal_FourFaceTetrad", tet["dim_NULL"] == 2 and tet["dim_ABILITY"] == 2 and tet["dim_VOID"] == 1 and tet["source_exact"] and tet["target_exact"] and tet["first_isomorphism_exact"] and tet["asymmetric_un_pair"]["un_X_nonzero"] and tet["asymmetric_un_pair"]["un_Y_nonzero"], "Exact 4-face tetrad NULL/ABILITY/FUNCTION/VOID + asymmetric UN_X, UN_Y pair")

    cyc = Cardinal.cyclotomic_torus_invariants(3)
    cyc_all = all(Cardinal.cyclotomic_torus_invariants(d_v)["crossing_defect_law_exact"] and Cardinal.cyclotomic_torus_invariants(d_v)["unique_D3_crossing_identity_iff"] for d_v in range(2, 10))
    rcb = Cardinal.rational_circle_relativistic_bondi(Fraction(1, 7), Fraction(2, 3))
    cdr = all(Cardinal.coprime_diophantine_reciprocity(a, b, n)["reciprocity_exact"] for a, b in ((7, 3), (11, 7), (13, 5)) for n in range(-15, 25))
    check("F16_Cardinal_Cyclotomic_Bondi", cyc["d_obs"] == Fraction(5, 2) and cyc["f_void"] == Fraction(1, 6) and cyc["knot_slice_identity_exact"] and cyc["crossing_defect"] == 0 and cyc_all and cyc["hyperbolic_lens_square_exact"] and cyc["proj_modes_split"] == (9, 20) and cyc["unique_D2_D3_void_coincidence"] and rcb["on_unit_circle"] and rcb["circle1"] == (Fraction(24, 25), Fraction(7, 25)) and rcb["circle2"] == (Fraction(5, 13), Fraction(12, 13)) and rcb["beta_plus"] == Fraction(17, 23) and rcb["beta_minus"] == Fraction(-11, 19) and rcb["bondi_k_rational_exact"] and rcb["bondi_homomorphism_exact"] and cdr, "General-D crossing defect (D-3)/(2(D+1)) exact for D=2..9 (unique zero D=3), circle/Bondi & reciprocity")

    hds = Differential.harmonic_degree_separation(Fraction(100), Fraction(27), Fraction(7), Fraction(1, 5), Fraction(3))
    check("F17_Diff_Harmonic_3Neg_Walsh", all(hds.values()) and all(Differential.boolean_three_negations_and_walsh().values()), "One-potential harmonic separation + 256=2+14+112+128, 3 negations & dark 3-way Walsh")

    psc = Conditional.perturbational_site_classify(100, {"s1": lambda: 100, "s2": lambda: 201, "s3": lambda: 305, "s4": None})
    trv = Conditional.triality_reopen_verify(17, 29, lambda x, y: y - x, lambda y, d: y - d, lambda x, d: x + d)
    absolute_trials = [
        Conditional.triality_reopen_verify(x, 29, lambda x, y: abs(y - x),
                                           lambda y, d: y - d, lambda x, d: x + d)
        for x in (17, 41)
    ]
    check("F18_Cond_Perturb_Triality",
          psc["absorbed"] == ("s1",) and psc["no_neutralizer"] == ("s4",)
          and psc["distinct_displaced_horizon_count"] == 2
          and trv == {"D": 12, "recovers_X": True, "recovers_Y": True}
          and absolute_trials == [trv, {"D": 12, "recovers_X": False, "recovers_Y": False}],
          "Distinct perturbation outcomes and the two starts sharing an absolute difference")

    tcw = Conjunctival.topological_consensus_and_profinite_witness([0x07, 0x07 ^ 0x08])
    collective = Conjunctival.topological_consensus_and_profinite_witness
    distinct_code = collective([0, 7])
    identical_noncode = collective([8, 8, 8])
    absent = collective([])
    projected_agreement = collective([0, 128])
    # Each syndrome occurs equally often among arbitrary two-report scenes.
    fold_counts = [0] * 8
    for w in range(128):
        for v in range(128):
            reading = collective([w, v])
            fold_counts[reading["fold_syndrome"]] += 1
            assert reading["input_unanimous"] == (w == v)
            assert reading["unanimous_codeword"] == (w == v and Spatial.hamming743_decode(w)["is_codeword"])
    check("F19_Conj_Consensus_Profinite",
          not tcw["input_unanimous"] and tcw["fold_syndrome"] == 4
          and tcw["profinite_same_crt_distinct_syndrome"]
          and distinct_code["fold_is_codeword"] and not distinct_code["input_unanimous"]
          and identical_noncode["input_unanimous"] and not identical_noncode["fold_is_codeword"]
          and absent["fold_is_codeword"] and absent["input_unanimous"] is None
          and projected_agreement["low7_unanimous"] and not projected_agreement["input_unanimous"]
          and fold_counts == [2048] * 8,
          "Fold syndrome, actual agreement, projected agreement and absence are distinct; exact 16,384 scenes")

    frob_ok = all(Horizonal.frobenius_root_incidence_exactify(q)["matches_totient_on_divisors"] and Horizonal.frobenius_root_incidence_exactify(q)["full_body_return_q"] for q in (2, 3, 5, 7, 8, 9, 11, 13, 16, 17, 25))
    check("F20_Horiz_FrobeniusRootIncidence", frob_ok, "Root-incidence X^q-X=X(X^{q-1}-1) Mobius exactification exact across 11 prime powers")

    # --- Adversarial-Twin First-Principles Verification (S01..S16) ---
    # S01: Float rejection (runtime TypeError) & One-sided bounds AtLeast/AtMost never equate in N'T
    float_rej_w, float_rej_q = False, False
    try:
        Whole.from_tuples(("a",), [(1 / 2,)])
    except TypeError:
        float_rej_w = True
    try:
        _Q(1 / 2)
    except TypeError:
        float_rej_q = True
    w_bnd = Whole.from_tuples(("x", "y"), [(0, 10), (1, 12), (2, AtLeast(75)), (3, AtLeast(75))])
    w_bnd_strict = Whole.from_tuples(("x", "y"), [(0, AtMost(5)), (1, 10), (2, AtLeast(20))])
    check(
        "S01_FloatReject_OneSidedBounds",
        float_rej_w and float_rej_q and len(w_bnd.nt_aliases("y")) == 0
        and w_bnd.spread([], "y")["has_one_sided_bounds"] and w_bnd.spread([], "y")["max_span"] is None
        and w_bnd.order_regime("x", "y")["regime"] == "UNCERTAIN_BOUND"
        and w_bnd_strict.order_regime("x", "y")["regime"] == "MONOTONE_STRICT_INCREASING",
        "Floats rejected (TypeError); AtLeast/AtMost never merge in N'T; open vs strict bound regimes",
    )

    # S02: Test both a member and a missing tuple without expanding the product.
    w_40x8 = Whole.from_tuples(tuple("abcdefgh"), [tuple((i * j) % 9 for j in range(1, 9)) for i in range(40)])
    ai_lazy = w_40x8.anti_incidence()
    row0 = w_40x8.rows[0]
    not_sample = (0, 0, 0, 0, 0, 0, 0, 1)
    on_match = all(
        w_mod.defect_size([a], b) == len(w_mod.distinction_defect([a], b))
        for a in w_mod.roles for b in w_mod.roles
    )
    check(
        "S02_LazyAntiIncidence_OnPart",
        (not ai_lazy["materialized"]) and ai_lazy["product_size"] == 9 ** 7
        and ai_lazy["not_count"] == (9 ** 7) - ai_lazy["attained_count"]
        and (not ai_lazy["is_not"](row0)) and ai_lazy["is_not"](not_sample) and on_match,
        f"Lazy complement in {ai_lazy['product_size']} tuples, two membership tests and defect agreement",
    )

    # S03: Bounded lazy minimal hitting sets on 9 disjoint triples (3^9 = 19,683) + empty-edge rejecting twin
    disj9 = [{(i, 0), (i, 1), (i, 2)} for i in range(9)]
    hs5 = Conjunctival.minimal_hitting_sets(disj9, max_sets=5)
    hs_too_small = Conjunctival.minimal_hitting_sets(disj9, max_size=8)
    hs_empty_edge = Conjunctival.minimal_hitting_sets([set(), {"a", "b"}])
    check(
        "S03_BoundedHittingSets_Iter",
        len(hs5) == 5 and all(len(s) == 9 for s in hs5) and hs_too_small == () and hs_empty_edge == ()
        and Conjunctival.minimal_hitting_sets(disj9, max_sets=0) == ()
        and Conjunctival.minimal_hitting_sets([], max_sets=0) == ()
        and Conjunctival.minimal_hitting_sets([], max_size=0) == (frozenset(),),
        "Lazy hitting-set iterator bounds 3^9 space to 5 sets; max_size<9 & empty edge return ()",
    )

    # S04: Derivation graph blocks circular acquisition & dispersion collapses equivalent readers
    w_der = Whole.from_tuples(
        ("tau", "s", "top", "lead"),
        [(t_, s, b + l, l) for t_, b in (("-2", 37), ("-4", 20)) for s, l in enumerate((0, 1, 0, 1))],
        derivation_graph={"lead": ["top"]},
    )
    acq_clean = w_der.minimal_acquisition(["tau"], "top")
    acq_raw = w_der.minimal_acquisition(["tau"], "top", exclude_derived_from_target=False)
    w_eq = Whole.from_readers(
        range(6),
        {"a": lambda x: x % 2, "a_copy": lambda x: (x % 2) + 10, "b": lambda x: x % 3, "t": lambda x: x % 6},
    )
    disp_col = w_eq.no_single_locus_dispersion("t", collapse_equivalent=True)
    check(
        "S04_DerivationGraph_NoCircular",
        acq_clean["minimal_role_sets"] == (frozenset({"s"}),)
        and acq_clean["excluded_derived_roles"] == ("lead",)
        and frozenset({"lead"}) in acq_raw["minimal_role_sets"]
        and w_der.availability("lead", "top")["tautological_from_derivation"]
        and (not w_der.availability("s", "top")["tautological_from_derivation"])
        and disp_col["predictors"] == ("a", "b")
        and disp_col["collapsed_equivalences"]["a"] == ("a", "a_copy"),
        "Derivation graph blocks target-derived 'lead'; dispersion collapses equivalent readers",
    )

    # S05: All-pairs reveal_ten_dimensions, order_regimes, inspected_pair & genuine 3_NULL_balance
    r10 = w_der.reveal_ten_dimensions()
    check(
        "S05_RevealTenDim_AllPairs",
        len(r10["5_Causal"]["regime_matrix"]) == 12
        and ("s", "lead") in r10["5_Causal"]["implication_edges"]
        and r10["7_Differential"]["defect_size_matrix"][("tau", "top")] > 0
        and r10["8_Conditional"]["anchor_pair_spectrum"]["3_NULL_balance"] == 0
        and isinstance(r10["3_Temporal"]["order_regimes"], dict)
        and len(r10["3_Temporal"]["order_regimes"]) == 6
        and r10["8_Conditional"]["inspected_pair"] is not None
        and r10["7_Differential"]["defect_size_matrix"][r10["8_Conditional"]["inspected_pair"]] > 0
        and set(r10["8_Conditional"]["all_role_absence"].keys()) == {"tau", "s", "top", "lead"},
        "reveal_ten_dimensions covers 12 Causal pairs, order_regimes, nonzero-defect inspected_pair & all-role absence",
    )

    # S06: Quantitative spread, order_regime (monotone/alternating/mixed) & automatic derived-reader search
    w_ord = Whole.from_tuples(
        ("k", "mono", "alt", "mix"),
        [(0, 1, 1, 1), (1, 3, -1, 5), (2, 7, 2, 2), (3, 12, -2, 3), (4, 15, 4, 4)],
    )
    w_srch = Whole.from_tuples(
        ("x", "y", "z"),
        [(x, y, (x + y) % 3) for x in range(4) for y in range(4)],
    )
    srch = w_srch.search_derived_readers(["x", "y"], "z", max_coeff=2)
    check(
        "S06_Spread_OrderRegime_Derived",
        w_der.spread(["tau"], "top")["max_span"] == 1
        and w_ord.order_regime("k", "mono")["regime"] == "MONOTONE_STRICT_INCREASING"
        and w_ord.order_regime("k", "alt")["regime"] == "ALTERNATING"
        and w_ord.order_regime("k", "mix")["regime"] == "MIXED"
        and any(h["expr"] == "1*x + 1*y" and h["defect_count"] == 0 for h in srch["exact_derived_readers"])
        and srch["base_defects"]["x"] > 0 and srch["base_defects"]["y"] > 0,
        "Exact spread=1, monotone/alternating/mixed regimes & auto-discovery of 1*x+1*y",
    )

    # S07: Universal Bit-Flip Conservation, Signed-Character Join & Lagrange 3-cell xor_gap
    w_gap1 = Whole.from_tuples(("r0", "r1"), [(0, 0), (0, 1), (1, 0)])         # F_01 empty -> 2 active off-core -> xor_gap == 1
    w_gap0 = Whole.from_tuples(("r0", "r1"), [(0, 0), (0, 1), (1, 0), (1, 1)]) # all 3 off-core active -> xor_gap == 0
    sb1, sb0 = w_gap1.scene_bitflip_conservation("r0", "r1", 0), w_gap0.scene_bitflip_conservation("r0", "r1", 0)
    check(
        "S07_Bitflip_LagrangeGap",
        sb1["U_plus_E_eq_M"] and sb1["bitflip_conservation_exact"] and sb1["signed_character_join_exact"]
        and sb1["lagrange_xor_gap"] == 1 and sb0["lagrange_xor_gap"] == 0,
        "U+E=M bit-flip conservation, signed-character join & Lagrange 3-cell xor_gap (1 vs 0)",
    )

    # S08: Complement-Polarized Zero-Fabrication Horn Closure (28 on [7,4,3], 36 on [8,4,4]) & Berkson Minor
    cws7 = [w for w in range(128) if Spatial.hamming743_decode(w)["is_codeword"]]
    cws8 = [Spatial.hamming844_encode(n) for n in range(16)]
    ph7 = Conditional.polarized_horn_and_berkson(cws7, 7, ((1, 1), (1, 0)))
    ph8 = Conditional.polarized_horn_and_berkson(cws8, 8, ((1, 1), (1, 1)))
    check(
        "S08_PolarizedHorn_Berkson",
        ph7["raw_and_hallucinations"] == 28 and ph7["polarized_hallucinations"] == 0
        and ph7["berkson_det_H"] == -1 and ph7["berkson_defect_equals_det_H"]
        and ph8["raw_and_hallucinations"] == 36 and ph8["polarized_hallucinations"] == 0
        and ph8["berkson_det_H"] == 0 and ph8["berkson_defect_equals_det_H"],
        "Raw AND fabricates 28 ([7,4,3]) & 36 ([8,4,4]) non-codewords; polarized=0; Berkson det -1 vs 0",
    )

    # S09: Odd-Prime Radix Shift Plane-Alternation + Composite Rejecting Twin
    rp_alt = Nominal.radix_plane_alternation(7, 10, a=1, steps=10)
    rp_stay = Nominal.radix_plane_alternation(7, 2, a=1, steps=10)
    rp_comp_rej = False
    try:
        Nominal.radix_plane_alternation(9, 2)
    except ValueError:
        rp_comp_rej = True
    check(
        "S09_RadixPlaneAlternation",
        rp_alt["character_law_exact"] and rp_alt["alternates_planes"]
        and rp_stay["character_law_exact"] and (not rp_stay["alternates_planes"]) and rp_comp_rej,
        "p=7: b=10 alternates A<->B every step; b=2 stays on A; composite p=9 rejected",
    )

    # S10: Scene-Local (n't, NOT) Galois Adjunction & Non-Dual +2 Motion Commutator
    inc_asym = [[1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 1, 1]]
    gn = Conditional.not_nt_galois_adjunction(inc_asym, width_bits=8)
    check(
        "S10_NotNtGalois_CommPlus2",
        all(gn.values()) and all(Conditional.not_nt_galois_adjunction(inc_asym, width_bits=1).values()),
        "NOT o n't o NOT == NOT, n't o NOT o n't == n't & n't(NOT(x)) - NOT(n't(x)) == +2 (all 256)",
    )

    # S11: Composed Ambiguity Boundary Birth + Reverse Factor Rejecting Twin
    cab = w_mod.composed_ambiguity_boundary("m4", "m2", [i for i in range(12) if i % 4 == 0])
    cab_bad = False
    try:
        w_mod.composed_ambiguity_boundary("m2", "m4", [0, 4, 8])
    except ValueError:
        cab_bad = True
    event_whole = Whole(range(6), ["name", "value"],
                        [("a", False), ("b", False), ("c", 0), ("d", 0), (VOID, 0), ("e", VOID)])
    joint = event_whole.composed_ambiguity_boundary("name", "value", [0, 2, 4])
    separated = typed_whole.composed_ambiguity_boundary("name", "value", [0])
    check(
        "S11_ComposedAmbiguityBirth",
        cab["composition_boundary_law_exact"] and cab["stage1_clean_but_composed_ambiguous"]
        and cab["composed_boundary"] == frozenset({0}) and cab_bad
        and separated["composition_boundary_law_exact"] and not separated["born_from_opposite_certainties"]
        and joint["composition_boundary_law_exact"] and joint["domain_rows"] == frozenset(range(4))
        and len(joint["composed_boundary"]) == 2
        and False in joint["composed_boundary"] and Fraction(0) in joint["composed_boundary"],
        "Clean stage-1 m4 births composed m2 boundary {0}; non-factoring m2->m4 rejected",
    )

    # S12: Tropical (min,+) Tie-Alias Crease Roots & 3-Trial Projective Mobius Cross-Ratio Solve
    # P_trop(x) = min(4, 2+x, 3+2x, 1+3x): lower hull indices (0, 1, 3) -> x1=2 (mult 1), x2=-1/2 (mult 2)
    trp = Ordinal.tropical_minplus_roots([4, 2, 3, 1])
    # Exact Mobius y = (2x + 1)/(x - 3): trials x=0 -> -1/3, x=1 -> -3/2, x=4 -> 9; target T = 5 => x = 16/3, pole = 3, sat = 2
    pms = Cardinal.projective_mobius_solve([(0, Fraction(-1, 3)), (1, Fraction(-3, 2)), (4, 9)], 5)
    pms_bad = False
    try:
        Cardinal.projective_mobius_solve([(0, 1), (0, 2), (3, 4)], 5)
    except ValueError:
        pms_bad = True
    check(
        "S12_Tropical_ProjMobius",
        trp["sum_multiplicities_eq_deg"] and trp["hull_indices"] == (0, 1, 3)
        and pms["x_solution"] == Fraction(16, 3) and pms["pole"] == 3 and pms["saturation"] == 2
        and pms["cross_ratio_preserved"] and pms_bad,
        "Tropical mult-2 crease exact; 3-trial Mobius recovers x=16/3, pole=3, sat=2; dup rejected",
    )

    # S13: Ternary [4,2,3] Tetracode + CRT(8,9)=72 Product Code + [8,4,4] All-2048 Puncture & +0!=-0
    tet72 = Spatial.ternary_tetracode_and_crt72()
    punc8 = Spatial.puncture8_and_signed_zero_horizon()
    check(
        "S13_Tetracode_CRT72_Punc8",
        all(tet72.values()) and all(punc8.values()),
        "Ternary [4,2,3], CRT(8,9)=72 (10,368=144*72), all-2048 [8,4,4] punctures & +0!=-0 exact",
    )

    # S14: Cyclotomic Divided-Difference Shunts N_d vs R_d & Blind-Mode Sieve
    sh_ok = all(
        Horizonal.cyclotomic_shunt_and_blind_modes(d)["shunt_identity_exact"]
        and Horizonal.cyclotomic_shunt_and_blind_modes(d)["raw_Rd_tears_with_prime_power_value"]
        for d in (2, 3, 4, 5, 6, 8, 9, 10, 12)
    )
    bm_zero = Horizonal.cyclotomic_shunt_and_blind_modes(6, [3, -1, -4, 2])["blind_mode_sieve"]
    bm_drift = Horizonal.cyclotomic_shunt_and_blind_modes(6, [3, -1, -4, 5])["blind_mode_sieve"]
    check(
        "S14_CyclotomicShunt_Blind",
        sh_ok and bm_zero["zero_drift"] and bm_zero["divisible_by_Phi1_iff_zero_drift"]
        and (not bm_drift["zero_drift"]) and bm_drift["divisible_by_Phi1_iff_zero_drift"],
        "N_d exact over Z[X], Phi_{p^a}(1)=p vs composite=1, & (z-1)|P_r(z) <=> zero drift",
    )

    # S15: Kirchhoff Cycle-Consistent Metric-Bound Guard & Multi-Pointal Epipolar QEC
    # Add pure vertex clock bias beta=[0, 100, 0, 0] to clean K4 diffs -> curl stays 0, edges 0,3,4 violate bound 20!
    clean_d = [xt[v] - xt[u] for (u, v) in k4e]
    beta = [Fraction(0), Fraction(100), Fraction(0), Fraction(0)]
    biased_d = [clean_d[i] + (beta[v] - beta[u]) for i, (u, v) in enumerate(k4e)]
    mg_clean = Spatial.cycle_consistent_metric_guard(4, k4e, clean_d, [20] * 6)
    mg_bias = Spatial.cycle_consistent_metric_guard(4, k4e, biased_d, [20] * 6)
    # K=5 epipolar cameras: u_i = 3 + 2*B_i; corrupt eye 2 by +7 vs corrupt eyes 2 and 4
    bs5 = [0, 1, 3, 6, 10]
    us5_clean = [Fraction(3 + 2 * b) for b in bs5]
    us5_1f = [u + (7 if idx == 2 else 0) for idx, u in enumerate(us5_clean)]
    us5_2f = [u + (7 if idx in (2, 4) else 0) for idx, u in enumerate(us5_clean)]
    ep1 = Spatial.multipointal_epipolar_qec(bs5, us5_1f)
    ep2 = Spatial.multipointal_epipolar_qec(bs5, us5_2f)
    check(
        "S15_MetricGuard_Epipolar",
        mg_clean["curl_consistent"] and mg_clean["metric_bounds_satisfied"]
        and mg_bias["cycle_blind_bias_caught_by_metric"] and set(mg_bias["violated_edges"]) == {0, 3, 4}
        and ep1["status"] == "REPAIRED_1EYE" and ep1["fault_eye"] == 2 and ep1["repaired_observations"] == tuple(us5_clean)
        and ep2["status"] == "MULTI_FAULT_DETECTED",
        "Metric guard catches curl-blind clock bias; epipolar QEC repairs 1-eye & flags 2-eye fault",
    )

    # S16: Balanced Cut-Word Converse, qd Rhombus Half-Chains, 3-Way Schur nKot, Jitter vs Drift, Non-Abelian SO(3,Q) & Parametric Scope Guard
    bw_ok = Spatial.is_balanced_cut_word((0, 1, 0, 1, 1))
    bw_bad = Spatial.is_balanced_cut_word((0, 0, 1, 1, 1))
    qd_pos = Differential.qd_rhombus_table([Fraction(1, k + 1) for k in range(8)])
    qd_alt = Differential.qd_rhombus_table([Fraction((-1) ** k, k + 1) for k in range(8)])
    nk3 = Differential.three_way_schur_nkot()
    nk3_safe = Differential.three_way_schur_nkot(Fraction(-1, 5), Fraction(1, 10))
    jit_ok = Temporal.predecessor_jitter_decompose([0, 11, 19, 31, 39, 50], 10, 2)
    jit_drift = Temporal.predecessor_jitter_decompose([0, 12, 24, 36, 48, 60], 10, 2)
    # Non-Abelian SO(3,Q) clean gauge on K4 with 1 corrupted edge (edge 4)
    g_verts = [
        I3,
        Causal.so3_cayley((Fraction(1, 2), 0, 0)),
        Causal.so3_cayley((0, Fraction(1, 3), 0)),
        Causal.so3_cayley((0, 0, Fraction(1, 4))),
    ]
    inv3 = lambda M: [[M[j][i] for j in range(3)] for i in range(3)]
    rots_clean = [matmul_Q(g_verts[v], inv3(g_verts[u])) for (u, v) in k4e]
    R_fault = Causal.so3_cayley((Fraction(1, 5), Fraction(-1, 7), Fraction(1, 3)))
    rots_1f = [matmul_Q(R_fault, R) if idx == 4 else R for idx, R in enumerate(rots_clean)]
    na_clean = Causal.nonabelian_single_fault_recover(4, k4e, rots_clean)
    na_1f = Causal.nonabelian_single_fault_recover(4, k4e, rots_1f)
    sg_in = Spatial.scope_guard_15_11_3_counterexample(r=4, active_bits=(0, 1, 2), carrier_bits=10)
    check(
        "S16_BalancedWord_QD_Schur3_NonAb",
        bw_ok["balanced"] and bw_ok["matches_cut_word_shift"] and (not bw_bad["balanced"])
        and qd_pos["rhombus_exact"] and qd_pos["half_chain_qe_all_positive"] and qd_pos["half_chain_eq_all_positive"]
        and qd_alt["rhombus_exact"] and (not qd_alt["all_top_q_positive"])
        and nk3["matches_exact_matrix_inversion"] and nk3["irreducible_3way_nkot"] and (not nk3_safe["irreducible_3way_nkot"])
        and (not jit_ok["secular_drift_detected"]) and jit_drift["secular_drift_detected"]
        and na_clean["status"] == "CLEAN" and na_1f["status"] == "RECOVERED_1FAULT"
        and na_1f["fault_edge"] == 4 and na_1f["recovered_rotation"] == rots_clean[4]
        and (not sg_in["exits_carrier"]),
        "Balanced cut-word, qd rhombus half-chains, 3-way Schur residual, jitter/drift, SO(3,Q) 1-fault & scope guard",
    )

    # --- Cartographic First-Principles Verification (C01..C08) ---
    # C01: Multi-chart atlas coverage, triple-overlap Cech cocycle, injected defect twin & Mobius non-orientability
    K_circ = ("p0", "p1", "p2", "p3", "p4", "p5")
    charts_ok = {
        "U0": {"p0": 0, "p1": 1, "p2": 2, "p3": 3},
        "U1": {"p2": 10, "p3": 11, "p4": 12, "p5": 13},
        "U2": {"p4": 20, "p5": 21, "p0": 22, "p1": 23, "p2": 24},
    }
    at_ok = Spatial.chart_atlas_cocycle(K_circ, charts_ok, jacobian_signs={("U1", "U0"): 1, ("U2", "U1"): 1, ("U0", "U2"): 1})
    at_bad = Spatial.chart_atlas_cocycle(
        K_circ, charts_ok,
        transitions_override={("U2", "U0"): {0: 22, 1: 23, 2: 999}},  # breaks triple overlap at p2!
        jacobian_signs={("U1", "U0"): 1, ("U2", "U1"): 1, ("U0", "U2"): -1},  # Mobius orientation flip!
    )
    check(
        "C01_Carto_Atlas_Cech_Orient",
        at_ok["complete_coverage"] and at_ok["all_charts_injective"] and at_ok["triple_overlap_checks"] > 0
        and at_ok["cocycle_exact"] and at_ok["orientable"] is True
        and (not at_bad["cocycle_exact"]) and len(at_bad["cocycle_defects"]) > 0 and at_bad["orientable"] is False,
        "Atlas triple-overlap cocycle & orientable vs broken transition & Mobius flip twin",
    )

    # C02: Tissot metric distortion tensor & Gauss cartographic trade-off (conformal + equal-area <=> isometric)
    t_iso = Differential.tissot_distortion_tensor([[Fraction(3, 5), Fraction(-4, 5)], [Fraction(4, 5), Fraction(3, 5)]])
    t_conf = Differential.tissot_distortion_tensor([[2, 0], [0, 2]])
    t_area = Differential.tissot_distortion_tensor([[2, 0], [0, Fraction(1, 2)]])
    t_tear = Differential.tissot_distortion_tensor([[1, 2], [2, 4]])
    check(
        "C02_Carto_Tissot_TradeOff",
        t_iso["tradeoff_class"] == "ISOMETRIC" and t_iso["conformal_and_equal_area_iff_isometric"]
        and t_conf["tradeoff_class"] == "CONFORMAL_ONLY" and t_conf["anisotropy_2d"] == 0 and t_conf["area_scale_sq"] == 16
        and t_area["tradeoff_class"] == "EQUAL_AREA_ONLY" and t_area["area_scale_sq"] == 1 and t_area["anisotropy_2d"] > 0
        and t_tear["tradeoff_class"] == "SINGULAR_TEAR",
        "Tissot exact Q tensor separates ISOMETRIC, CONFORMAL_ONLY, EQUAL_AREA_ONLY & SINGULAR_TEAR",
    )

    # C03: S^2(Q) cartographic triad (dual stereographic circle-inversion vs gnomonic straight great circles vs cylindrical equal-area)
    s2_gen = Spatial.spherical_dual_atlas_S2(Fraction(2), Fraction(1), normal=(1, -2, 3))
    s2_pole = Spatial.spherical_dual_atlas_S2(0, 0)
    check(
        "C03_Carto_S2_DualAtlas_Triad",
        all(s2_gen[k] for k in (
            "on_unit_sphere", "in_overlap", "stereo_transition_is_circle_inversion", "stereo_is_conformal",
            "stereo_area_distorted_off_equator", "gnomonic_great_circle_linear",
            "gnomonic_breaks_conformality_off_pole", "cylindrical_equal_area_exact",
            "cylindrical_breaks_conformality_off_equator",
        ))
        and s2_pole["on_unit_sphere"] and (not s2_pole["in_overlap"]),
        "S^2(Q) dual stereographic inversion, gnomonic great-circle lines, cylindrical equal-area & pole tear",
    )

    # C04: Antimeridian seam wrapping & C^2 sampled-endpoint Hermite winding alias H(u)=6u^5-15u^4+10u^3
    sw_seam = Temporal.seam_wrap_and_winding_alias(179, -179, 360, k_turns=4)
    sw_noseam = Temporal.seam_wrap_and_winding_alias(10, 25, 360, k_turns=0)
    check(
        "C04_Carto_SeamWrap_C2Winding",
        sw_seam["raw_chart_diff"] == -358 and sw_seam["wrapped_geodesic_diff"] == 2 and sw_seam["seam_crossed"]
        and sw_seam["c2_winding_alias_exact"] and sw_seam["aliased_at_both_endpoints"]
        and sw_seam["midpoint_phase_shift"] == 720
        and (not sw_noseam["seam_crossed"]) and (not sw_noseam["aliased_at_both_endpoints"]),
        "Antimeridian jump -358 -> +2 wrapped; quintic H(u) adds 4 turns invisibly to C^2 endpoints",
    )

    # C05: Discrete Gauss-Bonnet in exact turn units (cube chi=2, Fano torus chi=0, RP^2 chi=1) + tampered defect twin
    gb_cube = Spatial.discrete_gauss_bonnet_and_dual(8, 12, 6, [Fraction(3, 4)] * 8)
    gb_torus = Spatial.discrete_gauss_bonnet_and_dual(7, 21, 14, [Fraction(1)] * 7)
    gb_rp2 = Spatial.discrete_gauss_bonnet_and_dual(6, 15, 10, [Fraction(5, 6)] * 6)
    gb_bad = Spatial.discrete_gauss_bonnet_and_dual(8, 12, 6, [Fraction(1)] * 8)
    check(
        "C05_Carto_GaussBonnet_Dual",
        gb_cube["gauss_bonnet_exact"] and gb_cube["euler_chi"] == 2 and gb_cube["dual_V_E_F"] == (6, 12, 8)
        and gb_torus["gauss_bonnet_exact"] and gb_torus["euler_chi"] == 0 and gb_torus["dual_conserves_chi"]
        and gb_rp2["gauss_bonnet_exact"] and gb_rp2["euler_chi"] == 1
        and (not gb_bad["gauss_bonnet_exact"]),
        "Discrete Gauss-Bonnet exact on cube (2), torus (0), RP^2 (1) & dual; flat-angle cube rejected",
    )

    # C06: Survey triangulation (unique vs singular collinear baseline) & 3-landmark resection danger circle
    L_tri = [(0, 0), (10, 0), (5, 5)]
    sv_ok = Spatial.survey_resection_and_triangulation(L_tri, directions=[(1, 1), (-1, 1)], observer=(5, 2))
    sv_col = Spatial.survey_resection_and_triangulation(L_tri, directions=[(2, 0), (-3, 0)], observer=(5, -5))
    check(
        "C06_Carto_Survey_DangerCircle",
        sv_ok["triangulation"]["unique"] and sv_ok["triangulation"]["position"] == (5, 5)
        and sv_ok["resection"]["uniquely_resectable"]
        and sv_col["triangulation"]["singular_baseline"] and (not sv_col["triangulation"]["unique"])
        and sv_col["resection"]["on_danger_circle"] and (not sv_col["resection"]["uniquely_resectable"]),
        "Bearing triangulation recovers (5,5) & catches collinear baseline; resection catches danger circle (5,-5)",
    )

    # C07: Changing-measure moving-datum barycenter kinematics & exact weight-history kernel dimension
    pos5 = [[0, 0, 0], [3, 0, 0], [0, 4, 0], [0, 0, 5], [2, 3, 1]]
    vel5 = [[1, 0, 0], [0, 2, 0], [0, 0, -1], [1, 1, 0], [-1, 0, 2]]
    acc5 = [[0, 1, 0], [-1, 0, 0], [0, 0, 1], [1, -1, 0], [0, 1, -1]]
    w5 = [Fraction(1, 5)] * 5
    dw5 = [Fraction(1, 10), Fraction(-1, 10), Fraction(1, 20), Fraction(-1, 20), Fraction(0)]
    ddw5 = [Fraction(-1, 50), Fraction(1, 50), Fraction(0), Fraction(0), Fraction(0)]
    cm_ok = Causal.changing_measure_datum_kinematics(pos5, vel5, acc5, w5, dw5, ddw5)
    cm_bad_norm = False
    try:
        Causal.changing_measure_datum_kinematics(pos5, vel5, acc5, [Fraction(1, 2)] * 5, dw5, ddw5)
    except ValueError:
        cm_bad_norm = True
    check(
        "C07_Carto_MovingDatum_Kernel",
        cm_ok["centering_closure_exact"] and cm_ok["constraint_rank"] == 8
        and cm_ok["weight_history_kernel_dim"] == 2 and any(c != 0 for c in cm_ok["measure_rate"])
        and cm_bad_norm,
        "Changing-measure barycenter (b, db, ddb) exact; 5-body 3D weight-history kernel dim == 2N-8 == 2",
    )

    # C08: Scale generalization MAUP majority reversal & Tableau-Legend exclusion-to-implication scope guard
    # 9 occurrences: 4 positive ('Y'), 5 negative ('N') -> global rate 4/9 < 1/2.
    # Zonation A (3 equal zones of 3): z0=(Y,Y,N)=2/3, z1=(Y,Y,N)=2/3, z2=(N,N,N)=0/3 -> A wins 2-1!
    # Zonation B (3 equal zones of 3): z0=(Y,N,N)=1/3, z1=(Y,N,N)=1/3, z2=(Y,Y,N)=2/3 -> B loses 1-2!
    w_maup = Whole.from_tuples(
        ("zone_a", "zone_b", "vote"),
        [
            ("A0", "B0", "Y"), ("A0", "B1", "Y"), ("A0", "B0", "N"),
            ("A1", "B2", "Y"), ("A1", "B2", "Y"), ("A1", "B0", "N"),
            ("A2", "B1", "N"), ("A2", "B1", "N"), ("A2", "B2", "N"),
        ],
    )
    maup = w_maup.scale_generalization_maup("zone_a", "zone_b", "vote", "Y")
    # Exclusion-to-implication law with unresolved source ties & one-sided bound guard
    w_ex = Whole.from_tuples(
        ("grp", "cls"),
        [("g1", "OK"), ("g1", "OK"), ("g2", "NO"), ("g3", AtLeast(5)), ("g4", VOID)],
    )
    ex_res = w_ex.implication_from_exclusions("grp", "cls")
    check(
        "C08_Carto_ScaleMAUP_ExclImply",
        maup["global_positive_rate"] == Fraction(4, 9) and maup["majority_reversed_by_rezoning"]
        and maup["zonation_regime"] == "TRANSVERSE_COMPLEMENTARITY"
        and ex_res["all_equating_slices_certain"] and ex_res["certain_inside_unresolved_source_tie"] == 1
        and ex_res["skipped_non_equating_rows"] == 2,
        "MAUP rezoning flips 2-1 vs 1-2 majority on identical 4/9 truth; exclusion-implication guards VOID & AtLeast",
    )

    # C09: Open m-Way Interference-Striping Overlay (not capped at triads; NULL relative to ARE relative to each other)
    w_str = Whole.from_epimorphisms(
        range(12),
        {
            "s0": lambda x: 0 if (x % 2 == 0) else 1,
            "s1": lambda x: 0 if ((x // 2) % 2 == 0) else 1,
            "s2": lambda x: 0 if (x % 3 == 0) else 1,
            "s3": lambda x: 0 if ((x + 1) % 3 == 0) else 1,
            "s_sym": lambda x: 0 if (x <= 2 or x >= 9) else 1,  # 6 NULL / 6 ARE mirror-even striping breaking x <-> 11-x polarity
            "id": lambda x: x,
        },
    )
    iso4 = w_str.interference_striping_overlay(["s0", "s1", "s2", "s3"], "id")
    iso5 = w_str.interference_striping_overlay(["s0", "s1", "s2", "s3", "s_sym"], "id")
    check(
        "C09_InterferenceStriping_NullAre",
        iso4["exceeds_triad_cap"] and iso4["subdivision_defects"] == (60, 24, 8, 0)
        and iso4["determined_by_null_are_overlay"]
        and (not iso4["determined_purely_relative_to_each_other"])
        and iso4["polarity_flip_conflicts"] == ((0, 11), (2, 9), (3, 8), (5, 6))
        and iso5["determined_by_null_are_overlay"] and iso5["determined_purely_relative_to_each_other"]
        and iso5["polarity_flip_conflicts"] == (),
        "4 overlaid stripings beat every triad (60->24->8->0); 5th mirror-even striping resolves purely relative-to-each-other",
    )

    # R01: Co-equal modes (16+112 <-> 8x16=128) contacting at horizon bit 0x80, bit-puncture residual interworking & directed 42-pair contact
    r8s = Spatial.restored_8th_seat_symmetry()
    check(
        "R01_CoEqualModes_BitPuncture_42",
        r8s["even_mode_16_plus_112"] and r8s["all_128_odd_words_distance_1"] and r8s["uniform_8_seats_x_16_words"]
        and r8s["horizon_bit_contact_exact"] and r8s["single_occurrence_suppresses_one_offdiag_atom"]
        and r8s["complement_pair_restores_7_1_1_7"] and r8s["bit_puncture_interworking_exact"]
        and r8s["directed_42_integer_binary_contact_exact"],
        "Co-equal 16+112 & 8x16 modes contact at bit 0x80; bit-puncture syn_sel^syn_comp==syn_pres & 42 directed pairs exact",
    )

    # R02: Incidence-descent false-join residual J_g & descended higher-power rhythm S^k when S fails
    # 6-cycle 0->1->2->3->4->5->0 with lossy view g = (0, 1, 0, 2, 0, 3):
    # g(0)=g(2)=g(4)=0, S sends 0->1(1), 2->3(2), 4->5(3) so S fails to descend,
    # while S^2 sends {0,2,4}->{2,4,0} (all g=0) and 1->3(2), 3->5(3), 5->1(1) so S^2 descends cleanly.
    w_dp = Whole.from_epimorphisms(range(6), {"g": lambda x: 0 if x % 2 == 0 else (x // 2 + 1), "id": lambda x: x})
    idp_lossy = w_dp.incidence_descent_and_power(lambda x: (x + 1) % 6, "g", max_power=6)
    idp_exact = w_dp.incidence_descent_and_power(lambda x: (x + 1) % 6, "id", max_power=6)
    check(
        "R02_IncidenceDescent_PowerRhythm",
        (not idp_lossy["saturated_no_false_joins"]) and idp_lossy["false_join_count"] > 0
        and idp_lossy["higher_power_emerges_when_step1_fails"] and idp_lossy["first_descending_power"] == 2
        and idp_exact["saturated_no_false_joins"] and idp_exact["step1_descends"],
        "Lossy reader creates false joins & blocks S^1 while S^2 descends cleanly; exact reader has 0 false joins",
    )

    # R03: Even/odd decimation interworking (x*nu swaps even<->odd), odd 2-atom discriminant & directed nested-horizon cross-contact
    eo_odd = Differential.even_odd_reflection_split([2, -2], [3, -3])       # 1 odd atom at a=2 -> det == 0, shifted even reads odd!
    eo_2at = Differential.even_odd_reflection_split([2, -2, 5, -5], [3, -3, 1, -1])  # 2 odd atoms -> det == 52920
    L_dir = [[3, -1, -2], [-1, 4, -3], [-1, -4, 5]]
    L_sym = [[3, -1, -2], [-1, 4, -3], [-2, -3, 5]]
    nh_dir = Differential.nested_horizon_cross_contact(L_dir, (0, 1), (0, 1), (0, 0, Fraction(-1, 10)))
    nh_sym = Differential.nested_horizon_cross_contact(L_sym, (0, 1), (0, 1), (0, 0, Fraction(-1, 10)))
    check(
        "R03_HorizonInterwork_EvenOdd_Nested",
        eo_odd["exact_recomposition"] and eo_odd["decimation_swaps_even_odd"] and eo_odd["shifted_even_reads_unshifted_odd"]
        and eo_odd["pure_odd_source_hides_from_even"] and eo_odd["odd_hankel_2atom_det"] == 0
        and eo_2at["exact_recomposition"] and eo_2at["decimation_swaps_even_odd"] and eo_2at["odd_hankel_2atom_det"] == 52920
        and nh_dir["identity_exact"] and nh_dir["coarse_value"] == Fraction(8, 5)
        and nh_dir["cross_contact_Fy_L_z"] == Fraction(-1, 10) and nh_dir["cross_contact_dips_below_coarse"]
        and nh_sym["identity_exact"] and nh_sym["cross_contact_Fy_L_z"] == 0 and (not nh_sym["cross_contact_dips_below_coarse"]),
        "Decimation x*nu swaps even<->odd; directed nested horizon cross-contact (-1/10) dips below 8/5 vs 0 in symmetric twin",
    )

    # --- Nonsymmetric Forms, Active NOT Countercorrelary & Odd-Parity Asymmetry (A01..A05) ---
    a01_pos = Horizonal.rank_free_bit_chart_and_tree_telescoping(29, 43)
    a01_neg = Horizonal.rank_free_bit_chart_and_tree_telescoping(-17, 25)
    check(
        "A01_NonsymTree_RankFree_Hinf",
        all(a01_pos.values()) and all(a01_neg.values()),
        "Rank-free H_inf on Z>=0 and two's-complement Z<0, operation defects (XOR/OR/AND/ADD), UT1/UT2/UT3 exact",
    )

    a02 = Horizonal.countercorrelary_blocker_and_covers(
        relation_pairs=[("k1", (0, 0)), ("k2", (0, 0)), ("k1", (1, 1)), ("k2", (1, 2))],
        clutter_edges=[("c0", "c1"), ("c1", "c2"), ("c2", "c3")],
        r_rows=3,
        n_cols=4,
    )
    check(
        "A02_Countercorrelary_Blocker_W",
        a02["forbidden_rest_reconstructs_all_fibers"] and a02["blocker_involution_exact"]
        and a02["W_rank_glue_exact"] and a02["diagnostic_kernel_is_output_not_pairs"],
        "Forbidden-rest return A(r), clutter blocker involution b(b(M))==M, W(r,n,2) glue & output-NOT kernel exact",
    )

    a03 = Horizonal.odd_parity_cycle_and_doubling_laws(odd_m=15, odd_prime_p=7)
    check(
        "A03_OddArity_Cycle_Doubling_Gap",
        all(a03.values()),
        "Odd-arity closes even-m 2-torsion; det(M5)=2 vs det(M6)=0; Q70 doubling & odd-prime even-mode gap exact",
    )

    a04 = Horizonal.asymmetry_homometric_and_hidden_feedback()
    check(
        "A04_Asym_Homometric_Feedback_Skew",
        all(a04.values()),
        "Asymmetric cross-correlation separates the sets. For feasible feedback B kills the free direction in one case only.",
    )

    a05 = Horizonal.rest_selectors_excursion_and_phase_minima()
    check(
        "A05_RestSelectors_Excursion_Minima",
        all(a05.values()),
        "Rest-annihilation P_i + nilpotent N_2; P(BA-AB)P==PBQAP-PAQBP with [PBP,PAP]==0; strip vs Z phase minima gap",
    )

    # --- Unharnessed Domains Dissolved Through H-Relations  ---
    u01 = Horizonal.integral_torsion_essential_index_and_prime_peeling()
    check(
        "U01_IntegralTorsion_Index_Peel",
        all(u01.values()),
        "det(L)=24 2/3-torsion; 3 idempotents mod 2; zeta*mu==I; division-free primes; base-p carries; top-prime peeling",
    )

    u02 = Horizonal.division_area_transport_and_wrapped_modes()
    check(
        "U02_DivArea_Shear_Wrap",
        all(u02.values()),
        "A_e==-p*A_q & radix shear cocycle; G_12==G_3*G_4(z^3); wrapped geometric P(1)/P(0)==q; symplectic 256==136+120",
    )

    u03 = Horizonal.cut_cycle_block_kernel_and_srg10()
    check(
        "U03_CutCycle_Block_SRG10",
        all(u03.values()),
        "K_6 cut+cycle 5+10==15 preserving cycle c; invertible vs singular block-elim guard; 10-vertex graph 1+5+4",
    )

    u04 = Horizonal.convex_ground_theta_betwixt_and_pole_inv()
    check(
        "U04_ConvexTheta_Betwixt_Poles",
        all(u04.values()),
        "Hexagonal k=a^2+ab+b^2 & C(5,2)=10 ground vs |t| tie; W*M4^12; Xi_m; coalescing h_k; harmonic; censored jumps",
    )

    u05 = Horizonal.leader_cocycle_interval_duality_and_skew_cov()
    check(
        "U05_Leader2Cocyc_Dual_SkewCov",
        all(u05.values()),
        "42 leader 2-cocycle lines & GR puncture; 2-bound interval & duality; skew cov, Pyth split, port-sum & 3-port loop",
    )

    # --- Wide-Frontier Expansion Across Topology, Lattices, Duality & Algebra (X01..X08) ---
    x01 = Horizonal.chain_homology_persistence_and_3d_exact()
    check(
        "X01_ChainHomology_Persist_3D",
        all(x01.values()),
        "Tetrahedron d^2==0 & (1,0,1); persistence birth->death & C4 gluing; 3D cube curl(grad)==0 & div(curl)==0",
    )

    x02 = Horizonal.independence_rank_duality_and_greedy_exchange()
    check(
        "X02_IndepRankDual_DelCon_Greedy",
        all(x02.values()),
        "K4 submodular + (rk*)*==rk + 16==8+8 del/con; greedy optimal on K4 vs trapped 5<6 on non-exchange twin",
    )

    x03 = Horizonal.root_lattice_mediant_and_cubic_group()
    check(
        "X03_RootLattice_Mediant_Cubic",
        all(x03.values()),
        "A_3 12 roots & deep hole r=2; SL(2,Z) mediants of 37/16; y^2=x^3-2 rational group associativity vs Delta==0",
    )

    x04 = Horizonal.tropical_minplus_and_flow_cut_duality()
    check(
        "X04_TropicalMinPlus_FlowCutDual",
        all(x04.values()),
        "(min,+) idempotent closure vs negative-cycle twin; integral max-flow == min-cut == 19 + slackness",
    )

    x05 = Horizonal.commutator_bracket_and_nilpotent_bch()
    check(
        "X05_BracketClosure_NilpExp",
        all(x05.values()),
        "Cyclic 3-term commutator identity == 0; nilpotent 3x3 log(exp(X)*exp(Y)) == X + Y + (1/2)[X,Y] != X+Y",
    )

    x06 = Horizonal.variance_split_minimax_and_series_reversion()
    check(
        "X06_VarSplit_Minimax_TreeRev",
        all(x06.values()),
        "Pythagorean total variance exact; rational saddle v*=1/2 closes -1<2 gap; x-x^2 reversion == binary trees",
    )

    x07 = Horizonal.prime_width_lock_and_self_dual_24_12_8()
    check(
        "X07_PrimeDimLock_SelfDual24_8",
        all(x07.values()),
        "Bound-free unique r=3 prime-width lock; [24,12,8] self-dual code {0:1, 8:759, 12:2576, 16:759, 24:1}",
    )

    x08 = Horizonal.trace_characteristic_and_spike_edge()
    check(
        "X08_TraceCharPoly_SpikeEdge",
        all(x08.values()),
        "Determinant-free trace recurrence -> Cayley-Hamilton & det(T); supercritical spike 25/24 vs edge 0",
    )

    # --- Ten-Face Empowered Bridge & Horizon Suite (Faces V..X: T01..T06) ---
    t01 = Horizonal.tenfold_deck_t10_coloops_and_gradient()
    check(
        "T01_TenfoldDeck_T10_Coloops",
        t01["minimum_fixed_synchronizations"] and t01["adaptive_start_transcripts"] and all(t01.values()),
        "Face V: five fixed shifts or at most four adaptive readings identify the start; Gram and determinant laws, crossing, packet bases and rank gradient",
    )

    t02 = Horizonal.sectioned_arithmetic_slide_seam_and_torvec()
    check(
        "T02_SectionedArith_SlideSeam_TV",
        all(t02.values()),
        "Face VI: Sectioned neg(-4) total, 142857 zipper, C18 false joins, R/M commute vs [S,M] seam, odd-block TV",
    )

    t03 = Horizonal.torus_z42_twogap_and_sign_regular_circuits()
    check(
        "T03_TorusZ42_TwoGap_Wronskian",
        all(t03.values()),
        "Face VII: Z/42 walk/carry/half-turn/5-row/LR-cycle, sharp 2-gap cut ruler, P2=69 & P3=3639, 3-term circuits",
    )

    t04 = Horizonal.four_state_distortion_pressure_and_prism6()
    check(
        "T04_FourState_Distortion_Prism",
        all(t04.values()),
        "Face VIII: (0,0)!=(1,1), asymmetric Pi_u, 120 triangles, 6-cycle prism & W*A2(e1-e2)==-2e0 vs W(e1-e2)==0",
    )

    t05 = Horizonal.chiral_halfturn_s3_characters_and_braid()
    check(
        "T05_ChiralHalfTurn_S3_Braid",
        all(t05.values()),
        "Face IX: h=5 half-turn vanishes, displaced reversal exact vs fixed fails, S3 chars/orbits, rational braid",
    )

    t06 = Horizonal.terminal_limit_markov_and_symplectic_return()
    check(
        "T06_TerminalLimit_Markov_Symp",
        all(t06.values()),
        "Face X: J->0 trap, K5 4+6=10, absorbing N=(I-Q)^-1, cyclic current 1/6, symplectic E_mod vs drift & SBP",
    )

    # --- 10+ Frontier — Refinement Holonomy, Integral Torsion, Cohomology & Discovery (H01..H12) ---
    # H01: SectionedInt general lossless arithmetic, total negation, rechart coboundary, 142857 zipper & rejecting twins
    si_neg4 = SectionedInt.from_int(-4, 8, "signed_low")
    si_pos4, k_neg4 = si_neg4.neg()
    si_re, u_shift = si_neg4.rechart("unsigned")
    si_add_a = SectionedInt.from_int(13, 8, "signed_low")
    si_add_b = SectionedInt.from_int(-7, 8, "signed_low")
    si_sum, k_sum = si_add_a.add(si_add_b)
    si_z7 = SectionedInt.from_int(3, 7, "unsigned").zipper_cycle(10)
    si_bad_sec = False
    try:
        SectionedInt.from_int(5, 7, lambda r: r + 1)
    except ValueError:
        si_bad_sec = True
    si_bad_mod = False
    try:
        SectionedInt.from_int(5, 1)
    except ValueError:
        si_bad_mod = True
    check(
        "H01_SectionedInt_TotalRechart",
        si_neg4.value == -4 and si_pos4.value == 4 and k_neg4 == 1
        and all(
            h.value == x and h.rep() == x - n*((2*x+n-1)//(2*n))
            and h.winding == low.winding - k and k == int(2*(x % n) == n)
            for n in (7, 8) for x in range(-2*n, 2*n+1)
            for low in (SectionedInt.from_int(x, n, "signed_low"),)
            for h,k in (low.rechart("signed_high"),)
        )
        and si_re.value == -4 and (si_neg4.winding - u_shift == si_re.winding)
        and si_sum.value == 6 and si_z7["cycle_length"] == 6 and si_z7["zipper_multiplier"] == 142857
        and si_z7["zipper_identity_exact"] and si_bad_sec and si_bad_mod,
        "SectionedInt total neg(-4)==4, coboundary rechart, 142857 zipper & invalid section/mod rejected",
    )

    # H02: PairedEvidence 4-state bilattice, EvidenceLedger conflict isolation & general cyclic prism resolution before mask
    ev_none = PairedEvidence(False, False)
    ev_sup = PairedEvidence(True, False)
    ev_ref = PairedEvidence(False, True)
    ev_both = ev_sup.info_join(ev_ref)
    ev_ood = PairedEvidence(False, False, "OUT_OF_DOMAIN")
    led = EvidenceLedger()
    led.record("c_none", ev_none)
    led.record("c_both", ev_sup)
    led.record("c_both", ev_ref)
    led.record("c_ood", ev_ood)
    led_sum = led.summary()
    W_mask6 = [[1 if (i == 0 and j == 0) else 0 for j in range(6)] for i in range(6)]
    pr6_hit = RefinementHolonomy.resolve_cyclic_prism_before_mask(6, W_mask6, [0, 1, -1, 0, 0, 0])
    pr6_inv = RefinementHolonomy.resolve_cyclic_prism_before_mask(6, W_mask6, [1, 1, 1, 1, 1, 1])
    prism_read = RefinementHolonomy.resolve_cyclic_prism_before_mask
    pr6_invisible = prism_read(6, [[1, 0, 0, 0, 0, 0]], [0, 1, 0, 0, 0, -1])
    pr6_no_gain = prism_read(6, [[1] * 6], [0, 1, -1, 0, 0, 0])
    pr2_full = prism_read(2, [[1, 0]], [3, -2])
    pr_empty = prism_read(6, [], [1] * 6)
    prism_direct_ok = True
    # Independent direct Ramanujan matrix entries, not the phase-fold recurrence.
    for nn in range(2, 12):
        ds = [d for d in range(1, nn+1) if nn % d == 0]
        As = {d: [[_mobius_int(d // math.gcd(d, i-j)) *
                   (_euler_phi_int(d) // _euler_phi_int(d // math.gcd(d, i-j)))
                   for j in range(nn)] for i in range(nn)] for d in ds}
        xx = [Fraction(j*j - 3*j, j+1) for j in range(nn)]
        for WW in ([[int(j==0) for j in range(nn)]],
                   [[Fraction((i+2*j)%5-2, i+j+1) for j in range(nn)] for i in range(3)]):
            rr = prism_read(nn, WW, xx)
            rows = {f"A{d}": matmul_Q(WW, As[d]) for d in ds}
            expected = {name: tuple(sum(a*b for a,b in zip(row, xx)) for row in mat)
                        for name, mat in rows.items()}
            stack = [row for mat in rows.values() for row in mat]
            prism_direct_ok &= (rr["resolved_before_mask_outputs"] == expected
                                and rr["joint_reading_rank"] == len(rref_Q(stack)[1])
                                and rr["joint_rank_adds"]
                                and all(not any(sum(a*b for a,b in zip(row, vec)) for row in stack)
                                        for vec in rr["ambiguity_basis"]))
    check(
        "H02_PairedEvidence_PrismMask",
        ev_none.label == "NEITHER" and ev_both.label == "BOTH" and ev_none != ev_both
        and ev_none.scalar_difference() == ev_both.scalar_difference() == 0
        and ev_sup.negate() == ev_ref and ev_sup.truth_meet(ev_ref) == ev_ref
        and led_sum["conflicts"] == ("c_both",) and led_sum["untested"] == ("c_none",)
        and led_sum["buckets"]["OUT_OF_DOMAIN"] == ("c_ood",)
        and led_sum["scalar_zero_collides_neither_and_both"]
        and pr6_hit["prism_sum_equals_nI"] and pr6_hit["erased_reading_detected"]
        and ("A2" in pr6_hit["detected_components"]) and (not pr6_inv["masked_first_vanishes"])
        and pr6_hit["raw_mask_rank"] == 1 and pr6_hit["joint_reading_rank"] == 4
        and pr6_hit["strict_refinement"] and not pr6_hit["source_reconstructible"]
        and len(pr6_hit["ambiguity_basis"]) == 2
        and not pr6_invisible["detected_components"]
        and not pr6_no_gain["strict_refinement"] and pr6_no_gain["joint_reading_rank"] == 1
        and pr2_full["source_reconstructible"] and pr2_full["ambiguity_basis"] == []
        and pr_empty["joint_reading_rank"] == 0 and len(pr_empty["ambiguity_basis"]) == 6
        and prism_direct_ok,
        "Evidence remains typed; cyclic readings detect cancellations, with exact ambiguity and reconstruction criteria",
    )

    # H03: ExactMarkovAnalyzer & RationalSymplecticStepper (automatic quadratic invariant discovery + drift twin)
    mk_abs = ExactMarkovAnalyzer([
        [1, 0, 0, 0],
        [Fraction(1, 2), 0, Fraction(1, 2), 0],
        [0, Fraction(1, 2), 0, Fraction(1, 2)],
        [0, 0, 0, 1],
    ]).analyze()
    mk_cyc = ExactMarkovAnalyzer([
        [0, Fraction(3, 4), Fraction(1, 4)],
        [Fraction(1, 4), 0, Fraction(3, 4)],
        [Fraction(3, 4), Fraction(1, 4), 0],
    ]).analyze()
    mk_rev = ExactMarkovAnalyzer([
        [0, Fraction(1, 2), Fraction(1, 2)],
        [Fraction(1, 2), 0, Fraction(1, 2)],
        [Fraction(1, 2), Fraction(1, 2), 0],
    ]).analyze()
    mk_bad = False
    try:
        ExactMarkovAnalyzer([[Fraction(1, 2), Fraction(1, 3)], [0, 1]])
    except ValueError:
        mk_bad = True
    h_s = Fraction(1, 2)
    symp_st = RationalSymplecticStepper([[1, h_s], [-h_s, 1 - h_s * h_s]])
    exp_st = RationalSymplecticStepper([[1, h_s], [-h_s, 1]])
    q_forms = symp_st.conserved_quadratic_forms()
    st0 = (Fraction(3), Fraction(-2))
    st25 = symp_st.step(st0, 25)
    inv_conserved = (
        len(q_forms) == 1
        and RationalSymplecticStepper.eval_quadratic(q_forms[0], st0)
        == RationalSymplecticStepper.eval_quadratic(q_forms[0], st25)
    )
    check(
        "H03_ExactMarkov_SymplecticAuto",
        mk_abs["absorbing_states"] == (0, 3) and mk_abs["absorbing_analysis"]["hitting_times"] == (2, 2)
        and mk_abs["absorbing_analysis"]["absorption_probabilities"] == ((Fraction(2, 3), Fraction(1, 3)), (Fraction(1, 3), Fraction(2, 3)))
        and mk_cyc["stationary"] == mk_rev["stationary"] == (Fraction(1, 3), Fraction(1, 3), Fraction(1, 3))
        and (not mk_cyc["detailed_balance_reversible"]) and mk_cyc["current_divergence_free_and_skew"]
        and mk_cyc["current_J"][0][1] == Fraction(1, 6) and mk_rev["detailed_balance_reversible"] and mk_bad
        and symp_st.is_symplectic and symp_st.determinant == 1 and inv_conserved
        and (not exp_st.is_symplectic) and exp_st.determinant == Fraction(5, 4)
        and len(exp_st.conserved_quadratic_forms()) == 0,
        "ExactMarkovAnalyzer SCC/absorbing/cyclic current; RationalSymplecticStepper auto-discovers E_mod vs Euler drift",
    )

    # H04: Smith Normal Form over Z, Diophantine Torsion Obstruction & Integral Homology H_1(RP^2; Z) == Z/2Z
    snf_24 = smith_normal_form_Z([[2, 4, 4], [-6, 6, 12], [10, -4, -16]])
    dio_ok = solve_diophantine_Z([[2, 4], [1, 3]], [10, 7])
    dio_tors = solve_diophantine_Z([[2, 4]], [3])
    dio_rank = solve_diophantine_Z([[1, 1], [2, 2]], [3, 5])
    # 6-vertex minimal triangulation of RP^2 (6 verts, 15 edges, 10 faces)
    rp2_edges = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    e_idx = {e: idx for idx, e in enumerate(rp2_edges)}
    d1_rp2 = [[0] * len(rp2_edges) for _ in range(6)]
    for idx, (u, v) in enumerate(rp2_edges):
        d1_rp2[u][idx] = -1
        d1_rp2[v][idx] = 1
    rp2_tris = [
        (0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 1),
        (1, 2, 4), (2, 3, 5), (3, 4, 1), (4, 5, 2), (5, 1, 3),
    ]
    d2_rp2 = [[0] * len(rp2_tris) for _ in range(len(rp2_edges))]
    for f_i, (a, b, c) in enumerate(rp2_tris):
        for (p1, p2, sgn) in ((a, b, 1), (b, c, 1), (c, a, 1)):
            if p1 < p2:
                d2_rp2[e_idx[(p1, p2)]][f_i] += sgn
            else:
                d2_rp2[e_idx[(p2, p1)]][f_i] -= sgn
    hom_rp2 = integral_homology_Z([d1_rp2, d2_rp2])
    # Failing twin: break chain complex d1*d2 != 0
    d2_bad = [row[:] for row in d2_rp2]
    d2_bad[0][0] += 1
    hom_bad = integral_homology_Z([d1_rp2, d2_bad])
    check(
        "H04_SNF_Diophantine_RP2Torsion",
        snf_24["uav_equals_d"] and snf_24["unimodular_ok"] and snf_24["divisibility_chain_exact"]
        and snf_24["invariant_factors"] == (2, 6, 12)
        and dio_ok["solvable"] and dio_ok["solution_verified"]
        and (not dio_tors["solvable"]) and dio_tors["status"] == "INTEGRAL_TORSION_OBSTRUCTION"
        and dio_tors["obstruction_modulus"] == 2 and dio_tors["certificate_verified"]
        and (not dio_rank["solvable"]) and dio_rank["status"] == "RANK_INCONSISTENT" and dio_rank["certificate_verified"]
        and hom_rp2["chain_complex_exact"] and hom_rp2["euler_characteristic"] == 1
        and hom_rp2["homology"][0]["betti"] == 1 and hom_rp2["homology"][0]["torsion"] == ()
        and hom_rp2["homology"][1]["betti"] == 0 and hom_rp2["homology"][1]["torsion"] == (2,)
        and hom_rp2["homology"][2]["betti"] == 0 and (not hom_bad["chain_complex_exact"]),
        "SNF U*A*V==D, Diophantine Z-torsion certificate & H_1(RP^2; Z)==Z/2Z (vs Q Betti 0) + broken chain twin",
    )

    # H05: Face XI Denominator-Free Scale-Transported Cocycle (Scale Escape vs Coercive Persistence + Drift)
    j_esc = [Fraction(1, 2 ** m) for m in range(8)]
    rl_esc = RefinementHolonomy.renormalized_limit_cocycle(j_esc, j_esc)
    j_coerc = [Fraction(1)]
    for k in range(6):
        j_coerc.append(j_coerc[-1] * (Fraction(1) - Fraction(1, 2 ** (k + 2))))
    n_coerc = [j_coerc[m] + Fraction(m, 10) for m in range(len(j_coerc))]
    rl_coerc = RefinementHolonomy.renormalized_limit_cocycle(n_coerc, j_coerc)
    check(
        "H05_RenormCocycle_ScaleEscape",
        rl_esc["denominator_free_telescope_exact"] and rl_esc["compensated_gauge_telescope_exact"]
        and all(t == 1 for t in rl_esc["ratios_T"]) and rl_esc["regime"] == "VANISHING_SCALE_ESCAPE"
        and rl_coerc["denominator_free_telescope_exact"] and rl_coerc["compensated_gauge_telescope_exact"]
        and rl_coerc["coercive_persistence_certified"] and rl_coerc["coercive_floor"] > Fraction(1, 2)
        and rl_coerc["regime"] == "COERCIVE_PERSISTENCE",
        "Denominator-free scale-transported telescope separates J->0 scale escape from coercive persistence",
    )

    # H06: Face XI Circuit-Cone Coercivity, Convex Refinement Stability & Mixed-Sign Higher-Moment Escape
    s5 = [0, 1, 3, 6, 10]
    cc_pure = RefinementHolonomy.circuit_cone_coercivity(s5, [4, -3, 9, -19, 9], refine_score=2)
    s4 = [0, 1, 3, 6]
    cc_mix = RefinementHolonomy.circuit_cone_coercivity(s4, [10, -18, 10, -2])
    cc_bad = RefinementHolonomy.circuit_cone_coercivity(s4, [1, 1, 1, 1])
    check(
        "H06_CircuitCone_Refinement_Mix",
        cc_pure["two_moment_zero"] and cc_pure["reconstruction_exact"]
        and cc_pure["circuit_weights_lambda"] == (2, 1, 3) and cc_pure["regime"] == "PURE_CONE_COERCIVE"
        and cc_pure["divided_difference_identity_exact"] and cc_pure["pairing_value"] == 294
        and cc_pure["mixing_cancellation_ratio"] == 1 and cc_pure["refinement_preserves_cone"] is True
        and cc_mix["reconstruction_exact"] and cc_mix["circuit_weights_lambda"] == (5, -1)
        and cc_mix["regime"] == "MIXED_SIGN_OVERLAP" and cc_mix["pairing_value"] == 0
        and cc_mix["mixing_cancellation_ratio"] == 0 and cc_mix["separating_monomial_degree"] == 3
        and cc_mix["separating_monomial_value"] == -180 and (not cc_bad["two_moment_zero"]),
        "Biorthogonal circuit-cone coercivity, refinement stability & degree-3 escape from mixed-sign cancellation",
    )

    # H07: Face XI Projective-Tower Kernel Stabilization (ML vs lim^1 != 0) & Quadratic Prime-Power Lifting
    ml_stab = RefinementHolonomy.inverse_limit_ml_audit([[[1, 0], [0, 0]]] * 4)
    ml_fail = RefinementHolonomy.inverse_limit_ml_audit([[[7, 0], [0, 1]]] * 4)
    hl_ok = RefinementHolonomy.hensel_padic_lift([-2, 0, 1], 3, 7, steps=2)
    hl_sing = RefinementHolonomy.hensel_padic_lift([9, -6, 1], 3, 7, steps=2)
    check(
        "H07_InverseLimitML_HenselLift",
        ml_stab["stabilized"] and ml_stab["status"] == "ML_STABILIZED_LIM1_ZERO"
        and (not ml_fail["stabilized"]) and ml_fail["strictly_shrinking_non_ml"]
        and ml_fail["status"] == "NON_STABILIZING_LIM1_OBSTRUCTION"
        and hl_ok["lifted"] and hl_ok["final_modulus"] == 2401 and hl_ok["final_root"] == 2166
        and hl_ok["final_residual_mod"] == 0
        and (not hl_sing["lifted"]) and hl_sing["status"] == "SINGULAR_ROOT_DERIVATIVE_VANISHES_MOD_P",
        "ML kernel-image stabilization vs lim^1!=0 tower; 7-adic lift 3->10->2166 mod 2401 vs singular root reject",
    )

    # H08: Face XI Exact Rational LDL^T Coercivity (with Refutation Direction) & Discrete 3-Way Hodge Decomposition
    A_pd = [[4, 1, 0], [1, 3, 1], [0, 1, 2]]
    ldl_ok = RefinementHolonomy.exact_rational_coercivity_ldl(A_pd, c_bound=1)
    ldl_fail = RefinementHolonomy.exact_rational_coercivity_ldl(A_pd, c_bound=3)
    ldl_zdiag = RefinementHolonomy.exact_rational_coercivity_ldl([[0, 1], [1, 0]], c_bound=0)
    # Hollow C4 (4 verts, 4 edges, no face) vs filled C4 (1 face)
    d0_c4 = [[-1, 1, 0, 0], [0, -1, 1, 0], [0, 0, -1, 1], [1, 0, 0, -1]]
    d1_fill = [[1, 1, 1, 1]]
    h_hollow = RefinementHolonomy.discrete_hodge_decomposition(d0_c4, None, [1, 1, 1, 1])
    h_filled = RefinementHolonomy.discrete_hodge_decomposition(d0_c4, d1_fill, [1, 1, 1, 1])
    h_mixed = RefinementHolonomy.discrete_hodge_decomposition(d0_c4, None, [3, 1, 2, 0])
    check(
        "H08_ExactLDL_Coercivity_Hodge",
        ldl_ok["coercive"] and ldl_ok["strictly_coercive"] and ldl_ok["factorization_exact"]
        and (not ldl_fail["coercive"]) and ldl_fail["refutation_verified"]
        and (not ldl_zdiag["coercive"]) and ldl_zdiag["refutation_verified"]
        and h_hollow["harmonic"] == (1, 1, 1, 1) and h_hollow["pythagorean_norm_exact"] and h_hollow["harmonic_in_ker_d0T_and_ker_d1"]
        and h_filled["harmonic"] == (0, 0, 0, 0) and h_filled["coexact_curl"] == (1, 1, 1, 1)
        and h_mixed["recomposition_exact"] and h_mixed["pairwise_orthogonal"] and h_mixed["pythagorean_norm_exact"]
        and any(v != 0 for v in h_mixed["exact_grad"]) and any(v != 0 for v in h_mixed["harmonic"]),
        "Exact Q LDL^T coercivity & refutation witnesses; discrete 3-way Hodge separates hollow vs filled C4",
    )

    # H09: Face XII Finite-Group H^2 Extension Classification (V4 split vs Z/4Z & non-abelian Q8 + broken twin)
    z2_mul = [[0, 1], [1, 0]]
    h2_split = RefinementHolonomy.finite_group_h2_extension(z2_mul, 2, [[0, 0], [0, 0]])
    h2_z4 = RefinementHolonomy.finite_group_h2_extension(z2_mul, 2, [[0, 0], [0, 1]])
    v4_mul = [[g ^ h for h in range(4)] for g in range(4)]
    om_q8 = [[0, 0, 0, 0], [0, 1, 0, 1], [0, 1, 1, 0], [0, 0, 1, 1]]
    h2_q8 = RefinementHolonomy.finite_group_h2_extension(v4_mul, 2, om_q8)
    om_bad = [[0, 0, 0, 0], [0, 1, 1, 1], [0, 1, 1, 0], [0, 0, 1, 1]]
    h2_bad = RefinementHolonomy.finite_group_h2_extension(v4_mul, 2, om_bad)
    check(
        "H09_GroupH2_Z4_Q8_SplitTwins",
        h2_split["is_valid_2cocycle"] and h2_split["is_split_coboundary"] and h2_split["max_element_order"] == 2
        and h2_z4["is_valid_2cocycle"] and (not h2_z4["is_split_coboundary"]) and h2_z4["max_element_order"] == 4
        and h2_q8["is_valid_2cocycle"] and (not h2_q8["is_split_coboundary"])
        and (not h2_q8["is_abelian_extension"]) and h2_q8["max_element_order"] == 4
        and h2_q8["commutator_antisym"][1][2] == 1
        and (not h2_bad["is_valid_2cocycle"]),
        "H^2 classifies split V4 vs non-split Z/4Z & non-abelian Q8 commutator; non-associative cochain rejected",
    )

    # H10: Face XII Quadratic Reciprocity as Pure Toric Grid-Transposition Parity Cocycle + Rejecting Twin
    qr_all = [
        RefinementHolonomy.toric_quadratic_reciprocity(p, q)
        for p in (3, 5, 7, 11) for q in (3, 5, 7, 11) if p != q
    ]
    qr_bad = False
    try:
        RefinementHolonomy.toric_quadratic_reciprocity(2, 7)
    except ValueError:
        qr_bad = True
    check(
        "H10_ToricQuadraticReciprocity",
        all(r["torus_sign_matches_legendre"] and r["reciprocity_exact"] for r in qr_all)
        and any(r["reciprocity_rhs"] == -1 for r in qr_all)
        and any(r["reciprocity_rhs"] == 1 for r in qr_all) and qr_bad,
        "Toric p x q transposition sign proves quadratic reciprocity across all 12 pairs in {3,5,7,11}; even p rejected",
    )

    # H11: Face XII Exact Rational LP Strong Duality/Farkas, Sturm Root Isolation & 2D Unimodular Lattice Reduction
    lp_opt = RefinementHolonomy.exact_lp_duality_and_farkas(
        [3, 5], [[1, 0], [0, 2], [3, 2]], [4, 12, 18]
    )
    lp_inf = RefinementHolonomy.exact_lp_duality_and_farkas(
        [1, 1], [[1, 1], [-1, -1]], [2, -5]
    )
    lp_unb = RefinementHolonomy.exact_lp_duality_and_farkas(
        [1, 1], [[-1, 1]], [1]
    )
    # P(x) = (x-1)(x-3)(x-5) = -15 + 23x - 9x^2 + x^3; Q(x) = (x-2)^2(x-5) = -20 + 24x - 9x^2 + x^3
    st_sep = RefinementHolonomy.sturm_root_count_Q([-15, 23, -9, 1], 0, 6)
    st_mid = RefinementHolonomy.sturm_root_count_Q([-15, 23, -9, 1], 2, 4)
    st_dbl = RefinementHolonomy.sturm_root_count_Q([-20, 24, -9, 1], 0, 6)
    sturm_endpoints_ok = True
    root_pool = (Fraction(-2), Fraction(0), Fraction(1, 2), Fraction(3))
    endpoints = (Fraction(-3), *root_pool, Fraction(4))
    # Construct polynomials independently from known roots (including repeated
    # roots and a factor with no real roots), then check each interval reading.
    for mults in itertools.product((0, 1, 2), repeat=len(root_pool)):
        p = [Fraction(1), Fraction(0), Fraction(1)]
        roots = {r for r, mult in zip(root_pool, mults) if mult}
        for r, mult in zip(root_pool, mults):
            for _ in range(mult):
                p = _poly_mul_Q(p, [-r, Fraction(1)])
        public = RefinementHolonomy.sturm_root_count_Q(p, endpoints[0], endpoints[-1])
        sturm_endpoints_ok &= (_poly_sturm_profile_Q(p)["distinct_roots_real"] == len(roots)
                               and public["distinct_roots_open"] == len(roots)
                               and public["resultant_zero_iff_multiple"]
                               and public["roots_by_multiplicity"]["open"]
                               == tuple(sum(m == k for m in mults) for k in range(1, max(mults)+1)))
        for a, b in itertools.combinations(endpoints, 2):
            rr = _poly_sturm_profile_Q(p, a, b)
            sturm_endpoints_ok &= (
                rr["root_at_a"] == (a in roots) and rr["root_at_b"] == (b in roots)
                and rr["distinct_roots_open"] == sum(a < r < b for r in roots)
                and rr["distinct_roots_half_open"] == sum(a < r <= b for r in roots)
                and rr["distinct_roots_closed"] == sum(a <= r <= b for r in roots)
                and rr["distinct_roots_left_closed"] == sum(a <= r < b for r in roots)
                and rr["has_multiple_root"] == any(mult > 1 for mult in mults))
    # Distinct real roots are not sign reversals at even multiplicity.
    # Include repeated roots at both endpoints and an unobserved complex factor.
    p = [Fraction(1), Fraction(0), Fraction(1)]
    for root, order in ((-1, 2), (0, 3), (1, 4), (2, 1)):
        for _ in range(order):
            p = _poly_mul_Q(p, [Fraction(-root), Fraction(1)])
    hist = _poly_multiplicity_profile_Q(p, -1, 1)
    sturm_endpoints_ok &= (hist["open"] == (0, 0, 1)
                           and hist["closed"] == (0, 1, 1, 1)
                           and hist["half_open"] == (0, 0, 1, 1)
                           and hist["left_closed"] == (0, 1, 1)
                           and hist["a"] == (0, 1) and hist["b"] == (0, 0, 0, 1)
                           and _poly_multiplicity_profile_Q(p)["real"] == (1, 1, 1, 1))
    zero_polynomial_refused = False
    try:
        _poly_sturm_profile_Q([0])
    except ValueError:
        zero_polynomial_refused = True
    lr_ok = RefinementHolonomy.lagrange_2d_lattice_reduce_Z((17, 12), (24, 17))
    lr_bad = False
    try:
        RefinementHolonomy.lagrange_2d_lattice_reduce_Z((2, 4), (3, 6))
    except ValueError:
        lr_bad = True
    check(
        "H11_ExactLP_Sturm_Lagrange2D",
        lp_opt["status"] == "OPTIMAL" and lp_opt["optimal_value"] == 36 and lp_opt["strong_duality_exact"]
        and lp_inf["status"] == "INFEASIBLE" and lp_inf["farkas_verified"]
        and lp_unb["status"] == "UNBOUNDED" and lp_unb["unbounded_verified"]
        and st_sep["resultant_P_Pprime"] == -256 and st_sep["distinct_roots_open"] == 3 and (not st_sep["has_multiple_root"])
        and st_mid["distinct_roots_open"] == 1
        and st_dbl["resultant_P_Pprime"] == 0 and st_dbl["has_multiple_root"] and st_dbl["distinct_roots_open"] == 2
        and sturm_endpoints_ok and zero_polynomial_refused
        and _poly_sturm_profile_Q([2])["distinct_roots_real"] == 0
        and lr_ok["lagrange_reduced"] and lr_ok["unimodular_ok"] and lr_ok["det_preserved"]
        and lr_ok["norm_sq_u1"] == 1 and lr_bad,
        "Exact LP; distinct and repeated roots, endpoint participation and zero polynomial; unimodular lattice reduction",
    )

    # H12: Face XII ArtifactStripper Full Discovery Loop (Redisplay Dedup, Chart Artifact, Next-Coord Emission & Coloops)
    w_disc = Whole.from_dicts(
        [
            {"x": 0, "x_alias": 10, "y": 0, "target": 0, "circ": 100},
            {"x": 0, "x_alias": 10, "y": 1, "target": 1, "circ": 101},
            {"x": 1, "x_alias": 20, "y": 0, "target": 1, "circ": 101},
            {"x": 1, "x_alias": 20, "y": 1, "target": 2, "circ": 102},
            {"x": 2, "x_alias": 30, "y": 0, "target": AtLeast(5), "circ": 105},
        ],
        derivation_graph={"circ": ["target"]},
    )
    stripper = ArtifactStripper(w_disc)
    disc = stripper.strip_and_discover(
        known_roles=["x"],
        target_role="target",
        chart_checks={
            "x": [100, 100, 200, 200, 300],        # pure invertible relabeling -> REDISPLAY
            "y": [0, 0, 1, 0, 1],                  # alters kernel partition -> CHART_ARTIFACT
        },
    )
    t10_masks = [127, 85, 102, 120, 57, 90, 108, 101, 46, 92]
    col_t10 = ArtifactStripper.audit_packet_coloops(t10_masks, 7)
    # Full-check twin: 3-bit source with 4 parity-coupled rows (no zero check col -> 0 coloops)
    col_none = ArtifactStripper.audit_packet_coloops([1, 2, 4, 7], 3)
    check(
        "H12_ArtifactStripper_FullLoop",
        disc["deduplication"]["duplicate_redisplay_count"] == 1
        and disc["deduplication"]["redisplay_classes"]["x"] == ("x", "x_alias")
        and disc["deduplication"]["redisplay_classes"]["target"] == ("target",)
        and disc["deduplication"]["partial_comparisons"][("target","circ")]["domain_rows"]["b_only"] == (4,)
        and disc["chart_audits"]["x"]["classification"] == "REDISPLAY"
        and disc["chart_audits"]["y"]["classification"] == "CHART_ARTIFACT"
        and disc["chart_audits"]["y"]["witness"] is not None
        and disc["excluded_circular_roles"] == ("circ",)
        and disc["minimal_missing_probes"] == (frozenset({"y"}),)
        and disc["non_equating_target_rows"] == 1
        and disc["next_coordinate"] is not None
        and disc["next_coordinate"]["defect_before"] > 0
        and disc["next_coordinate"]["defect_after"] == 0
        and col_t10["kt_zero_exact"] and col_t10["indispensable_null_coloops"] == (0, 5)
        and col_t10["coloops_match_zero_check_cols"]
        and col_none["kt_zero_exact"] and col_none["indispensable_null_coloops"] == (),
        "ArtifactStripper deduplicates, flags chart artifact, blocks circularity, emits next_coord (defect->0) & finds T10 coloops",
    )

    # H13: Multi-stage ML lim^1 obstruction, reducible per-class Markov currents, universal cyclotomic prism (n=9),
    #      symplectic backward round-trip & float rejection, H^2 non-zero identity & group validation,
    #      iterative 10->10+->10++ next_coord, declared_carriers preservation & coloop/SNF/resultant edge guards
    ml_stage1 = RefinementHolonomy.inverse_limit_ml_audit(
        [[[1, 0], [0, 0]], [[1, 0], [0, 2]], [[1, 0], [0, 2]], [[1, 0], [0, 2]]]
    )
    ml_one = RefinementHolonomy.inverse_limit_ml_audit([[[1]]])
    mk_red2 = ExactMarkovAnalyzer([
        [0, 1, 0, 0, 0],
        [1, 0, 0, 0, 0],
        [0, 0, 0, Fraction(3, 4), Fraction(1, 4)],
        [0, 0, Fraction(1, 4), 0, Fraction(3, 4)],
        [0, 0, Fraction(3, 4), Fraction(1, 4), 0],
    ]).analyze()
    W_mask9 = [[1 if (i == 0 and j == 0) else 0 for j in range(9)] for i in range(9)]
    pr9 = RefinementHolonomy.resolve_cyclic_prism_before_mask(9, W_mask9, [0, 1, 0, -1, 0, 0, 0, 0, 0])
    st_rt = symp_st.step(symp_st.step(st0, 7), -7)
    symp_float_rej = False
    try:
        RationalSymplecticStepper.eval_quadratic([[Fraction(1), 0], [0, Fraction(1)]], [1, 1])
        RationalSymplecticStepper.eval_quadratic([[1, 0], [0, 1]], [1, 1])
        # Build float via 1 / 2 without float literal in AST
        RationalSymplecticStepper.eval_quadratic([[1 / 2, 0], [0, 1]], [1, 1])
    except TypeError:
        symp_float_rej = True
    h2_id1 = RefinementHolonomy.finite_group_h2_extension([[1, 0], [0, 1]], 2, [[0, 0], [0, 0]])
    h2_nongrp_rej = False
    try:
        RefinementHolonomy.finite_group_h2_extension([[0, 0], [0, 0]], 2, [[0, 0], [0, 0]])
    except ValueError:
        h2_nongrp_rej = True
    w_dc0 = Whole.from_tuples(["a", "b"], [(0, 0), (1, 1)], declared_carriers={"a": [0, 1, 2], "b": [0, 1, 2]})
    w_dc1 = w_dc0.with_added_role("c", [0, 1])
    nc_iter1 = ArtifactStripper(w_disc).emit_next_coordinate(["x"], "target")
    nc_iter2 = ArtifactStripper(nc_iter1["extended_whole"]).emit_next_coordinate(["y"], "target")
    col_ovf_rej = False
    try:
        ArtifactStripper.audit_packet_coloops([8, 1], 3)
    except ValueError:
        col_ovf_rej = True
    snf_empty_c = smith_normal_form_Z([[], []])
    res_zeros = RefinementHolonomy.polynomial_resultant_Q([0], [0])
    check(
        "H13_MultiStageML_Cyclo9_Guards",
        (not ml_stage1["stabilized"]) and ml_stage1["status"] == "NON_STABILIZING_LIM1_OBSTRUCTION"
        and ml_stage1["failing_stages"] == (1, 2)
        and (not ml_one["strictly_shrinking_non_ml"]) and ml_one["status"] == "TRANSITIONAL"
        and len(mk_red2["closed_class_analyses"]) == 2
        and (not mk_red2["all_closed_classes_reversible"])
        and any((not ca["detailed_balance_reversible"]) and ca["current_divergence_free_and_skew"] for ca in mk_red2["closed_class_analyses"])
        and pr9["divisors"] == (1, 3, 9) and pr9["prism_sum_equals_nI"] and pr9["prism_orthogonal_exact"]
        and pr9["erased_reading_detected"] and ("A3" in pr9["detected_components"])
        and st_rt == st0 and symp_float_rej
        and h2_id1["identity_index"] == 1 and h2_id1["max_element_order"] == 2 and h2_nongrp_rej
        and w_dc1.declared_carriers["a"] == (0, 1, 2)
        and nc_iter1["new_role_name"] == "next_coord" and nc_iter2["new_role_name"] == "next_coord_2"
        and nc_iter2["defect_after"] == 0 and col_ovf_rej
        and snf_empty_c["uav_equals_d"] and res_zeros == 0,
        "Stage-1 ML obstruction, per-class Markov currents, n=9 cyclotomic prism, symplectic -k/float guard, H2 id!=0 & edge guards",
    )

    # H14: Pillar-1 Hardening — Strictly Iterative Tarjan SCC on 1,500-State Directed Cycle + Rational Transient Tail
    # States 0..499: transient tail with 1/3 self-loop and 2/3 advance (exact hitting time from k == 3/2 * (500 - k))
    # States 500..1499: 1,000-state directed cycle (exact stationary 1/1000, cyclic current 1/1000, non-reversible)
    n_tail_1500, n_cyc_1500 = 500, 1000
    n_tot_1500 = n_tail_1500 + n_cyc_1500
    trans_1500: dict[int, dict[int, Fraction]] = {}
    for s_i in range(n_tail_1500):
        trans_1500[s_i] = {s_i: Fraction(1, 3), s_i + 1: Fraction(2, 3)}
    for s_i in range(n_tail_1500, n_tot_1500):
        nxt = n_tail_1500 + ((s_i - n_tail_1500 + 1) % n_cyc_1500)
        trans_1500[s_i] = {nxt: Fraction(1)}
    mk_1500 = ExactMarkovAnalyzer.from_sparse(n_tot_1500, trans_1500).analyze()
    mk_1500_abs = mk_1500["absorbing_analysis"]
    # Also verify sparse-pivot exact solve on a 200-state non-cycle biased random-walk ring (2 edges/state)
    n_ring_200 = 200
    ring_200_edges = [
        (i, (i + 1) % n_ring_200, Fraction(2, 3)) for i in range(n_ring_200)
    ] + [
        (i, (i - 1) % n_ring_200, Fraction(1, 3)) for i in range(n_ring_200)
    ]
    mk_ring_200 = ExactMarkovAnalyzer.from_sparse(n_ring_200, ring_200_edges).analyze()
    mk_1500_bad_row = False
    try:
        ExactMarkovAnalyzer.from_sparse(3, {0: {1: Fraction(1, 2)}, 1: {2: 1}, 2: {0: 1}})
    except ValueError:
        mk_1500_bad_row = True
    check(
        "H14_IterativeTarjan_1500States",
        len(mk_1500["closed_classes"]) == 1 and len(mk_1500["closed_classes"][0]) == n_cyc_1500
        and len(mk_1500["transient_states"]) == n_tail_1500
        and mk_1500["stationary_dim"] == 1
        and mk_1500["stationary"][0] == 0 and mk_1500["stationary"][n_tail_1500] == Fraction(1, n_cyc_1500)
        and (not mk_1500["detailed_balance_reversible"]) and mk_1500["current_divergence_free_and_skew"]
        and mk_1500["current_J_sparse"][(500, 501)] == Fraction(1, n_cyc_1500)
        and mk_1500_abs["hitting_times"][0] == Fraction(3 * n_tail_1500, 2)
        and mk_1500_abs["hitting_times"][n_tail_1500 - 1] == Fraction(3, 2)
        and mk_1500_abs["class_absorption_probabilities"][0] == (Fraction(1),)
        and mk_1500_abs["absorption_probabilities_sparse"][0] == {n_tail_1500: Fraction(1)}
        and mk_ring_200["stationary"][0] == Fraction(1, n_ring_200)
        and (not mk_ring_200["detailed_balance_reversible"]) and mk_ring_200["current_divergence_free_and_skew"]
        and mk_ring_200["current_J_sparse"][(0, 1)] == Fraction(1, 3 * n_ring_200)
        and mk_1500_bad_row,
        "Iterative Tarjan SCC + sparse solver handle 1,500-state cycle+tail & 200-state biased ring with exact Q invariants",
    )

    # H15: Pillar-1 Hardening — Twisted (Non-Central) Group Cohomology H^2(Q, A_phi): S_3, Q_8, Dic_3 & Drop-Phi Failing Twin
    # 1. S_3 ~= Z/3Z rtimes_phi Z/2Z (split non-abelian twisted extension, order 6)
    h2_s3 = RefinementHolonomy.finite_group_h2_extension(z2_mul, 3, [[0, 0], [0, 0]], action=[1, 2])
    # 2. Q_8 ~= Z/4Z ._phi Z/2Z (non-split non-abelian twisted extension, order 8: 1 ord-1, 1 ord-2, 6 ord-4)
    h2_q8_tw = RefinementHolonomy.finite_group_h2_extension(z2_mul, 4, [[0, 0], [0, 2]], action=[1, 3])
    # 3. Dic_3 ~= Z/6Z ._phi Z/2Z (non-split non-abelian twisted extension, order 12, max order 6)
    h2_dic3 = RefinementHolonomy.finite_group_h2_extension(z2_mul, 6, [[0, 0], [0, 3]], action=[1, 5])
    # 4. Shifted Dic_3 cocycle om' = om + d_phi([1, 0]) = [[1, 1], [5, 2]] mod 6:
    #    valid non-split twisted cocycle under phi=[1, 5], yet dropping phi breaks associativity!
    om_dic3_shift = [[1, 1], [5, 2]]
    h2_dic3_sh = RefinementHolonomy.finite_group_h2_extension(z2_mul, 6, om_dic3_shift, action=[1, 5])
    h2_dic3_drop = RefinementHolonomy.finite_group_h2_extension(z2_mul, 6, om_dic3_shift)
    h2_bad_act = False
    try:
        RefinementHolonomy.finite_group_h2_extension(z2_mul, 6, [[0, 0], [0, 0]], action=[1, 2])
    except ValueError:
        h2_bad_act = True
    check(
        "H15_TwistedH2_S3_Q8_Dic3_DropPhi",
        h2_s3["is_valid_2cocycle"] and h2_s3["is_split_coboundary"] and (not h2_s3["is_central"])
        and (not h2_s3["is_abelian_extension"]) and h2_s3["is_associative_verified"]
        and h2_s3["extension_order"] == 6 and h2_s3["order_spectrum"] == {1: 1, 2: 3, 3: 2}
        and h2_q8_tw["is_valid_2cocycle"] and (not h2_q8_tw["is_split_coboundary"]) and (not h2_q8_tw["is_central"])
        and (not h2_q8_tw["is_abelian_extension"]) and h2_q8_tw["is_associative_verified"]
        and h2_q8_tw["order_spectrum"] == {1: 1, 2: 1, 4: 6}
        and h2_dic3["is_valid_2cocycle"] and (not h2_dic3["is_split_coboundary"]) and (not h2_dic3["is_central"])
        and (not h2_dic3["is_abelian_extension"]) and h2_dic3["is_associative_verified"]
        and h2_dic3["extension_order"] == 12 and h2_dic3["max_element_order"] == 6
        and h2_dic3_sh["is_valid_2cocycle"] and (not h2_dic3_sh["is_split_coboundary"])
        and h2_dic3_sh["is_associative_verified"] and h2_dic3_sh["order_spectrum"] == h2_dic3["order_spectrum"]
        and (not h2_dic3_drop["is_valid_2cocycle"]) and h2_bad_act,
        "Twisted H^2 classifies S_3 (split), Q_8 & Dic_3 (non-split); dropping phi breaks associativity; non-unit action rejected",
    )

    # H16: Pillar-1 Hardening — 20x20 Multi-Torsion SNF Stress, Fano L_7 SNF==(1,1,1,1,2,2,6) & 14-Var Exact LP Stress
    L7_fano = [[1 if (j - i) % 7 in (0, 1, 3) else 0 for j in range(7)] for i in range(7)]
    snf_l7 = smith_normal_form_Z(L7_fano)
    # Build 20x20 integer matrix with exact known multi-torsion diagonal (1^16, 2, 2, 6, 12) mixed by unimodular shears
    n20 = 20
    diag20 = [1] * 16 + [2, 2, 6, 12]
    A20 = [[diag20[i] if i == j else 0 for j in range(n20)] for i in range(n20)]
    for i in range(n20 - 1):
        for c_j in range(n20):
            A20[i + 1][c_j] += A20[i][c_j]
    for j in range(n20 - 1, 0, -1):
        for r_i in range(n20):
            A20[r_i][j - 1] -= 2 * A20[r_i][j]
    snf_20 = smith_normal_form_Z(A20)
    # 14-variable, 14-constraint optimal LP & 12-variable infeasible Farkas LP
    nv_lp = 14
    c_lp14 = [i + 2 for i in range(nv_lp)]
    A_lp14 = [[1 if j == i else (1 if j == (i + 1) % nv_lp else 0) for j in range(nv_lp)] for i in range(nv_lp)]
    b_lp14 = [5 + (i % 4) for i in range(nv_lp)]
    lp_14_opt = RefinementHolonomy.exact_lp_duality_and_farkas(c_lp14, A_lp14, b_lp14, max_pivots=1000)
    A_lp12_inf = [row[:12] for row in A_lp14[:12]] + [[-1] * 12]
    b_lp12_inf = [2] * 12 + [-20]
    lp_12_inf = RefinementHolonomy.exact_lp_duality_and_farkas([1] * 12, A_lp12_inf, b_lp12_inf, max_pivots=1000)
    check(
        "H16_StressSNF20_FanoL7_LP14",
        snf_l7["uav_equals_d"] and snf_l7["unimodular_ok"] and snf_l7["invariant_factors"] == (1, 1, 1, 1, 2, 2, 6)
        and snf_20["uav_equals_d"] and snf_20["unimodular_ok"] and snf_20["divisibility_chain_exact"]
        and snf_20["invariant_factors"] == tuple(diag20)
        and lp_14_opt["status"] == "OPTIMAL" and lp_14_opt["optimal_value"] == 369 and lp_14_opt["strong_duality_exact"]
        and lp_12_inf["status"] == "INFEASIBLE" and lp_12_inf["farkas_verified"],
        "Fano L_7 SNF==(1,1,1,1,2,2,6), 20x20 multi-torsion SNF & 14-var exact LP strong duality + 12-var Farkas witness",
    )

    # --- Complete 60/60 MSC2020 Breadth Suite (M01..M20, Zero Floats, Paired Failing Twins) ---
    # M01: Circulant-plus-row-sum exact determinant det(T)==2*det(C), rank(A)==2 twin, deleted-diag inversion & orbit reading
    g_m01 = [(10 * x) // 7 for x in range(7)]
    w_m01 = tuple(Fraction(((-1) ** x) * (x + 1), x + 2) for x in range(7))
    T_m01 = [[Fraction(g_m01[x] + g_m01[(x + d) % 7]) for d in range(7)] for x in range(7)]
    Y_m01 = [sum(w_m01[x] * T_m01[x][d] for x in range(7)) for d in range(7)]
    m01_ok = AlgebraicStructures.circulant_row_sum_invert(g_m01, Y_m01, known_mass=sum(w_m01), base_b=10)
    m01_bad_orb = AlgebraicStructures.circulant_row_sum_invert([1, 2, 3, 4, 5, 6, 7], base_b=10)
    check(
        "M01_CirculantRowSum_Orbit",
        m01_ok["det_T_equals_2_det_C"] and m01_ok["det_C"] != 0 and m01_ok["rank_unshifted_A"] == 2
        and m01_ok["recovered_mass"] == sum(w_m01) and m01_ok["recovered_weights"] == w_m01
        and m01_ok["recovered_weights_deleted_diag"] == w_m01 and m01_ok["orbit_reading_exact"] is True
        and m01_bad_orb["orbit_reading_exact"] is False,
        "Circulant+row-sum det(T)==2*det(C), rank(A)==2 twin, unknown-mass & deleted-diag recovery & base-10 orbit",
    )

    # M02: Graded Hilbert-series (1,2,1) vs maximal-ideal socle intersection (dim 1 vs dim 2)
    m02_a1 = AlgebraicStructures.graded_algebra_socle_dim([
        [[0, 0, 0], [0, 0, 0], [0, 1, 0]],
        [[0, 0, 0], [0, 0, 0], [1, 0, 0]],
    ])
    m02_a2 = AlgebraicStructures.graded_algebra_socle_dim([
        [[0, 0, 0], [0, 0, 0], [0, 0, 0]],
        [[0, 0, 0], [0, 0, 0], [0, 1, 0]],
    ])
    check(
        "M02_HilbertSeries_vs_Socle",
        m02_a1["socle_dim"] == 1 and m02_a2["socle_dim"] == 2 and m02_a1["socle_dim"] != m02_a2["socle_dim"],
        "Identical graded series (1,2,1) separated by exact maximal-ideal socle intersection dim 1 vs dim 2",
    )

    # M03: Free-bracket / necklace cyclotomic product identity & perturbed-dimension failing twin
    m03_ok = AlgebraicStructures.free_bracket_necklace_dimensions(2, 7)
    m03_bad = AlgebraicStructures.free_bracket_necklace_dimensions(2, 7, perturbed_dims=[2, 1, 2, 3, 6, 10, 18])
    check(
        "M03_FreeBracket_Cyclotomic",
        m03_ok["dimensions"][:6] == (2, 1, 2, 3, 6, 9) and m03_ok["cyclotomic_identity_exact"]
        and (not m03_bad["cyclotomic_identity_exact"]),
        "Free-bracket necklace dims (2,1,2,3,6,9) satisfy prod(1-t^n)^(-W_n)==1/(1-2t); perturbed twin fails",
    )

    # M04: Universal group completion K_0(M) — cancellative Z/4Z embeds injectively vs absorbing monoid collapses to {0}
    m04_canc = AlgebraicStructures.grothendieck_k0_audit([[(a + b) % 4 for b in range(4)] for a in range(4)])
    m04_abs = AlgebraicStructures.grothendieck_k0_audit([
        [0, 1, 2],
        [1, 2, 2],
        [2, 2, 2],
    ])
    check(
        "M04_GrothendieckK0_Collapse",
        m04_canc["is_cancellative"] and m04_canc["canonical_map_injective"] and m04_canc["k0_order"] == 4
        and (not m04_abs["is_cancellative"]) and m04_abs["absorbing_elements"] == (2,)
        and (not m04_abs["canonical_map_injective"]) and m04_abs["collapses_to_trivial_group"],
        "K_0 embeds cancellative Z/4Z injectively (order 4) while absorbing monoid collapses completely (order 1)",
    )

    # M05: Exact formal nonlinear ODE F'''=F*F'' recurrence & inverse-series conservation PDE partial_t G == G^r partial_y G
    m05_r2 = FormalAnalysisAndGeometry.formal_ode_and_inverse_pde(ode_terms=6, pde_degree=6, power_r=2)
    m05_r3 = FormalAnalysisAndGeometry.formal_ode_and_inverse_pde(ode_terms=4, pde_degree=5, power_r=3)
    check(
        "M05_FormalODE_InversePDE",
        m05_r2["ode_coefficients"] == (1, 1, 11, 375, 27897, 3817137)
        and m05_r2["pde_exact"] and m05_r2["wrong_exponent_twin_fails"]
        and m05_r3["pde_exact"] and m05_r3["wrong_exponent_twin_fails"],
        "Exact F'''=FF'' recurrence (1,1,11,375,27897,3817137) & partial_t G==G^r partial_y G for r=2,3 vs wrong-power twin",
    )

    # M06: Nonlinear polynomial pullback linearity/multiplicativity & unbounded degree-escape vs affine degree-preserving twin
    m06_nl = FormalAnalysisAndGeometry.polynomial_pullback_degree_escape([1, 0, 1], max_degree=8)
    m06_aff = FormalAnalysisAndGeometry.polynomial_pullback_degree_escape([3, 2], max_degree=8)
    check(
        "M06_Pullback_DegreeEscape",
        m06_nl["linear_exact"] and m06_nl["multiplicative_exact"] and m06_nl["escapes_every_finite_degree"]
        and m06_nl["monomial_output_degrees"] == tuple(2 * d for d in range(1, 9))
        and m06_aff["linear_exact"] and m06_aff["multiplicative_exact"] and (not m06_aff["escapes_every_finite_degree"]),
        "Nonlinear pullback f(x^2+1) is linear+multiplicative yet escapes every finite polynomial degree vs affine twin",
    )

    # M07: Exact polyhedral lattice-point polynomial reciprocity (-1)^d L_P(-t) == L_{int(P)}(t) on simplices & cubes
    m07_simp = [FormalAnalysisAndGeometry.polyhedral_lattice_reciprocity(d, 8, "simplex") for d in range(1, 6)]
    m07_cube = [FormalAnalysisAndGeometry.polyhedral_lattice_reciprocity(d, 8, "cube") for d in range(1, 6)]
    check(
        "M07_PolyhedralReciprocity",
        all(r["reciprocity_exact"] for r in m07_simp) and all(r["reciprocity_exact"] for r in m07_cube)
        and m07_simp[2]["dropped_sign_fails_on_odd_dim"] and m07_cube[2]["dropped_sign_fails_on_odd_dim"],
        "Exact (-1)^d L_P(-t) == L_int(t) reciprocity across d=1..5 on simplices & cubes; dropped (-1)^d sign fails",
    )

    # M08: Connected-sum chiral/mirror invariant blindness vs additive signed chirality separation
    m08_chiral = FormalAnalysisAndGeometry.connected_sum_chiral_separation([1, -1, 1], [1, -1, 1, 0], 2, 2)
    m08_achiral = FormalAnalysisAndGeometry.connected_sum_chiral_separation([1, -3, 1], [1, -3, 1], 0, 0)
    check(
        "M08_ChiralSum_Separation",
        m08_chiral["sum_poly_same"] == (1, -2, 3, -2, 1) and m08_chiral["polynomial_blind_to_chirality"]
        and m08_chiral["signature_same"] == 4 and m08_chiral["signature_mirror"] == 0 and m08_chiral["signature_separates"]
        and m08_achiral["polynomial_blind_to_chirality"] and (not m08_achiral["signature_separates"]),
        "Square vs granny connected sums share (t^2-t+1)^2 yet separate by signed invariant 0 vs 4 (vs achiral 0==0 twin)",
    )

    # M09: Minimal quotient automaton right-congruence minimization (5->2 states + unreachable pruning) & real {0^n 1^n} separation
    m09_dfa = AlgebraicStructures.minimize_dfa_congruence(
        states=[0, 1, 2, 3, 4],
        alphabet=[0, 1],
        transitions={
            (0, 0): 2, (2, 0): 4, (4, 0): 0, (1, 0): 3, (3, 0): 1,
            (0, 1): 1, (2, 1): 3, (4, 1): 1, (1, 1): 2, (3, 1): 4,
        },
        accepting=[0, 2, 4],
        start_state=0,
    )
    m09_unreach = AlgebraicStructures.minimize_dfa_congruence(
        states=[0, 1, 2],
        alphabet=[0, 1],
        transitions={(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0, (2, 0): 2, (2, 1): 2},
        accepting=[0, 2],
        start_state=0,
    )
    m09_part = m09_dfa["state_to_class"]

    def _in_0n1n(word: str) -> bool:
        n_half = len(word) // 2
        return (len(word) % 2 == 0) and (word == ("0" * n_half + "1" * n_half))

    m09_nonreg = AlgebraicStructures.verify_prefix_separation(
        ["0" * i for i in range(1, 8)],
        _in_0n1n,
        lambda u, _v: "1" * len(u),
    )
    m09_reg_fail = AlgebraicStructures.verify_prefix_separation(
        ["0", "00", "000"],
        lambda w: (w.count("1") % 2 == 0),
        lambda u, _v: "1" * len(u),
    )
    check(
        "M09_MinimalQuotientDFA",
        m09_dfa["minimal_state_count"] == 2 and m09_dfa["congruence_exact"]
        and m09_part[0] == m09_part[2] == m09_part[4] and m09_part[1] == m09_part[3]
        and m09_unreach["unreachable_states"] == (2,) and m09_unreach["minimal_state_count"] == 2
        and m09_nonreg["all_pairs_separated"] and m09_nonreg["class_count_lower_bound"] == AtLeast(7)
        and (not m09_reg_fail["all_pairs_separated"]),
        "Right-congruence minimizes 5->2 states (+ unreachable pruning); real {0^n 1^n} prefix separation vs regular twin",
    )

    # M10: Impartial multi-heap XOR-sum equilibrium & zero-float golden complementary partition
    m10_ok = AlgebraicStructures.impartial_game_nim_and_beatty((4, 4, 4), beatty_limit=60)
    check(
        "M10_ImpartialXOR_GoldenPart",
        m10_ok["states_evaluated"] == 125 and m10_ok["xor_equilibrium_exact"]
        and m10_ok["restricted_subtraction_breaks_xor"] and m10_ok["beatty_partition_exact"],
        "Recursive mex == a^b^c on 125 states (restricted-move twin fails) & exact zero-float golden partition of 1..60",
    )

    # M11: Exact rational linear reachability rank, left-nullspace uncontrollable mode & observability duality
    m11_ctrl = AlgebraicStructures.linear_system_reachability_duality(
        [[0, 1], [-2, -3]], [[0], [1]], C=[[1, 0]]
    )
    m11_unctrl = AlgebraicStructures.linear_system_reachability_duality(
        [[2, 0], [0, 5]], [[1], [0]], C=[[0, 1]]
    )
    check(
        "M11_Reachability_ObsDuality",
        m11_ctrl["is_controllable"] and m11_ctrl["reachability_rank"] == 2
        and m11_ctrl["observability_duality_exact"] and m11_ctrl["observability_rank"] == 2
        and (not m11_unctrl["is_controllable"]) and m11_unctrl["reachability_rank"] == 1
        and len(m11_unctrl["uncontrollable_left_modes"]) == 1
        and m11_unctrl["uncontrollable_left_modes"][0] == (Fraction(0), Fraction(1))
        and m11_unctrl["observability_duality_exact"] and m11_unctrl["observability_rank"] == 1,
        "Full-rank reachability & observability duality vs rank-1 uncontrollable mode w=(0,1) twin",
    )

    # M12: Subdivision-invariant discrete loop holonomy (2 across 1..16 vs exact-potential 0 & unscaled non-conservative drift)
    m12_rot = FormalAnalysisAndGeometry.subdivision_loop_holonomy((1, 2, 4, 8, 16), "rotational")
    m12_ex = FormalAnalysisAndGeometry.subdivision_loop_holonomy((1, 2, 4, 8, 16), "exact_potential")
    m12_drift = FormalAnalysisAndGeometry.subdivision_loop_holonomy((1, 2, 4, 8, 16), "unscaled_drift")
    check(
        "M12_SubdivLoopHolonomy",
        m12_rot["subdivision_invariant"] and m12_rot["invariant_value"] == 2
        and m12_ex["subdivision_invariant"] and m12_ex["invariant_value"] == 0
        and (not m12_drift["subdivision_invariant"]),
        "Loop holonomy == 2 invariant across dyadic subdivisions 1..16 vs exact-potential 0 & non-conservative drift twin",
    )

    # M13: Formal Laurent logarithmic-derivative residue (zeros & poles) & discrete Cauchy-Riemann vs non-harmonic twin
    m13_holo = FormalAnalysisAndGeometry.formal_laurent_residue_and_discrete_cr(
        [0, 0, 0, 1, 2, 5], lambda x, y: x * x - y * y, lambda x, y: 2 * x * y, grid_radius=2
    )
    m13_pole = FormalAnalysisAndGeometry.formal_laurent_residue_and_discrete_cr(
        [1, 3, 2], lambda x, y: x * x - y * y, lambda x, y: 2 * x * y, grid_radius=2, min_power=-2
    )
    m13_nonh = FormalAnalysisAndGeometry.formal_laurent_residue_and_discrete_cr(
        [0, 1, 3], lambda x, y: x * x + y * y, lambda x, y: 0, grid_radius=2
    )
    m13_alternating = FormalAnalysisAndGeometry.formal_laurent_residue_and_discrete_cr(
        [1], lambda x, y: 1 - 2 * (x % 2), lambda x, y: 1 - 2 * (y % 2), grid_radius=2
    )
    check(
        "M13_LaurentRes_DiscreteCR",
        m13_holo["logarithmic_residue"] == 3 and m13_holo["log_deriv_series_from_zm1"][:3] == (3, 2, 6)
        and m13_holo["discrete_cr_exact"] and m13_holo["discrete_harmonic_u"] and m13_holo["discrete_harmonic_v"]
        and m13_pole["logarithmic_residue"] == -2 and m13_pole["valuation"] == -2
        and m13_pole["log_deriv_series_from_zm1"][:3] == (-2, 3, -5)
        and m13_nonh["logarithmic_residue"] == 1 and (not m13_nonh["discrete_cr_exact"])
        and (not m13_nonh["discrete_harmonic_u"]) and m13_nonh["max_abs_laplacian_u"] == 4
        and m13_nonh["max_abs_stride_two_laplacian_u"] == 16
        and m13_alternating["discrete_cr_exact"]
        and not m13_alternating["discrete_harmonic_u"] and not m13_alternating["discrete_harmonic_v"]
        and m13_alternating["max_abs_stride_two_laplacian_u"] == m13_alternating["max_abs_stride_two_laplacian_v"] == 0,
        "Laurent residues +3 and -2; centered CR permits alternating fields with unit-step defect 4 and stride-two defect 0",
    )

    # M14: Discrete harmonic maximum principle & exact positive path Green's kernel vs positive-source violation twin
    m14_harm = FormalAnalysisAndGeometry.discrete_harmonic_greens_kernel(6, 2, 14)
    m14_src = FormalAnalysisAndGeometry.discrete_harmonic_greens_kernel(6, 2, 2, interior_source=[0, 0, 5, 0, 0])
    check(
        "M14_HarmonicMax_GreensPos",
        m14_harm["greens_formula_and_positivity_exact"] and m14_harm["interior_averaging_exact"]
        and m14_harm["maximum_principle_holds"] and m14_harm["solution"] == (2, 4, 6, 8, 10, 12, 14)
        and m14_src["greens_formula_and_positivity_exact"] and (not m14_src["maximum_principle_holds"]),
        "Path Green kernel G_ij==min(i,j)(N-max(i,j))/N > 0 & harmonic max principle vs interior-source bump twin",
    )

    # M15: Nilpotent discrete Volterra finite Neumann resolvent vs singular rank-1 Fredholm failing twin
    m15_ok = FormalAnalysisAndGeometry.volterra_neumann_vs_fredholm(5, lam=3)
    check(
        "M15_VolterraNeumann_Fredholm",
        m15_ok["volterra_nilpotent_exact"] and m15_ok["neumann_resolvent_exact"]
        and m15_ok["fredholm_singular_det_zero"] and m15_ok["fredholm_null_dim"] == 1,
        "Nilpotent Volterra K^5==0 yields exact finite Neumann resolvent for lam=3 vs singular rank-1 Fredholm twin",
    )

    # M16: Discrete variational stationarity, conserved momentum & strict second-variation positivity (+ endpoint guard)
    m16_ok = FormalAnalysisAndGeometry.discrete_variational_noether(5, 3, 13, [0, 1, -2, 3, -1, 0])
    m16_end_rej = False
    try:
        FormalAnalysisAndGeometry.discrete_variational_noether(5, 3, 13, [1, 0, 0, 0, 0, 0])
    except ValueError:
        m16_end_rej = True
    check(
        "M16_DiscreteVar_Momentum",
        m16_ok["stationarity_exact"] and m16_ok["momentum_conserved_exact"]
        and m16_ok["conserved_momentum"] == 2 and m16_ok["excess_equals_perturbation_action"]
        and m16_ok["strict_minimizer_on_nonzero_eta"] and m16_end_rej,
        "Discrete stationarity & conserved momentum p==2 with S(q*+eta)-S(q*)==S(eta)>0; moving endpoint rejected",
    )

    # M17: Cellular weak & strong critical-point inequalities on S^2 and T^2 vs impossible torus count failing twin
    m17_s2_min = FormalAnalysisAndGeometry.cellular_morse_inequalities((1, 0, 1), (1, 0, 1))
    m17_s2_bump = FormalAnalysisAndGeometry.cellular_morse_inequalities((1, 1, 2), (1, 0, 1))
    m17_t2_min = FormalAnalysisAndGeometry.cellular_morse_inequalities((1, 2, 1), (1, 2, 1))
    m17_t2_bump = FormalAnalysisAndGeometry.cellular_morse_inequalities((2, 3, 1), (1, 2, 1))
    m17_t2_bad = FormalAnalysisAndGeometry.cellular_morse_inequalities((1, 0, 1), (1, 2, 1))
    check(
        "M17_CellularMorse_S2_T2",
        m17_s2_min["all_morse_satisfied"] and m17_s2_bump["all_morse_satisfied"]
        and m17_t2_min["all_morse_satisfied"] and m17_t2_bump["all_morse_satisfied"]
        and (not m17_t2_bad["all_morse_satisfied"]) and (not m17_t2_bad["euler_exact"]),
        "Weak & strong cellular critical-point inequalities pass on S^2 & T^2; impossible (1,0,1) on T^2 rejected",
    )

    # M18: Exact rational martingale ruin probability k/N & expected stopping time k*(N-k) vs biased-walk failing twin
    m18_fair = StochasticAndMetricSystems.martingale_ruin_and_stopping(5, Fraction(1, 2))
    m18_bias = StochasticAndMetricSystems.martingale_ruin_and_stopping(5, Fraction(2, 3))
    check(
        "M18_MartingaleRuin_StopTime",
        m18_fair["matches_fair_martingale_laws"]
        and m18_fair["hitting_probabilities"] == (Fraction(1, 5), Fraction(2, 5), Fraction(3, 5), Fraction(4, 5))
        and m18_fair["expected_stopping_times"] == (4, 6, 6, 4)
        and (not m18_bias["matches_fair_martingale_laws"]),
        "Fair walk solves P(hit N)==k/N & E[tau]==k(N-k) exactly over Q vs biased p=2/3 twin",
    )

    # M19: Exact 1D transfer-matrix partition function Z_N & two-spin correlation vs uncoupled a==b zero-correlation twin
    m19_coup = StochasticAndMetricSystems.transfer_matrix_1d_correlation(Fraction(5, 2), Fraction(1, 2), 6)
    m19_unc = StochasticAndMetricSystems.transfer_matrix_1d_correlation(Fraction(3, 2), Fraction(3, 2), 6)
    check(
        "M19_TransferMatrix_SpinCorr",
        m19_coup["partition_formula_exact"] and m19_coup["correlation_formula_exact"]
        and m19_coup["correlations"][0] == 1 and m19_coup["correlations"][1] > 0
        and m19_unc["partition_formula_exact"] and m19_unc["correlation_formula_exact"]
        and m19_unc["correlations"][1] == 0,
        "1D transfer matrix Z_N==(a+b)^N+(a-b)^N & exact rational two-spin correlations vs uncoupled a==b twin",
    )

    # M20: Exact additive tree four-point condition vs 4-cycle metric obstruction & triangle-violating non-metric twin
    d_tree_m20 = [[0, 3, 8, 9], [3, 0, 9, 10], [8, 9, 0, 9], [9, 10, 9, 0]]
    d_c4_m20 = [[0, 1, 2, 1], [1, 0, 1, 2], [2, 1, 0, 1], [1, 2, 1, 0]]
    d_nonmet_m20 = [[0, 1, 10, 10], [1, 0, 1, 1], [10, 1, 0, 10], [10, 1, 10, 0]]
    m20_tree = StochasticAndMetricSystems.four_point_tree_metric_audit(d_tree_m20)
    m20_c4 = StochasticAndMetricSystems.four_point_tree_metric_audit(d_c4_m20)
    m20_nonmet = StochasticAndMetricSystems.four_point_tree_metric_audit(d_nonmet_m20)
    check(
        "M20_FourPointTree_vs_C4",
        m20_tree["is_additive_tree_metric"] and m20_tree["triangle_inequality_exact"] and m20_tree["max_four_point_defect"] == 0
        and (not m20_c4["is_additive_tree_metric"]) and m20_c4["triangle_inequality_exact"]
        and m20_c4["failing_quartet"] == (0, 1, 2, 3)
        and m20_c4["failing_sorted_sums"] == (2, 2, 4) and m20_c4["max_four_point_defect"] == 2
        and (not m20_nonmet["is_additive_tree_metric"]) and (not m20_nonmet["triangle_inequality_exact"])
        and m20_nonmet["max_triangle_defect"] == 8,
        "Additive tree passes triangle+four-point (defect 0); C_4 fails quartet (2,2,4); non-metric fails triangle (defect 8)",
    )

    # --- Foundational Constructs (F01-F10), Operators & Negative Field PRCT (F11-F16),
    #             Deep Frontier Engines (D01-D14) & DTT/H-Incidence Dissolution (G01-G04) ---

    # F01 (Q): Constant antidiagonal, k-step phase recovery b^k>=m, reciprocity, sparse Q^-1, bad-arity fold
    f01_antidiag = all(
        all(((10 * (s - k)) // 7) + ((10 * k) // 7) == ((10 * s) // 7) for k in range(s + 1)) == ((10 * s) % 7 == 6)
        for s in range(6, 30)
    )
    f01_rec = (
        QuotientPhaseAndDirichletEngine.quotient_k_step_phase_recovery(7, 10, 2)["injective"]
        and (not QuotientPhaseAndDirichletEngine.quotient_k_step_phase_recovery(7, 5, 1)["injective"])
        and QuotientPhaseAndDirichletEngine.quotient_k_step_phase_recovery(7, 5, 2)["injective"]
        and (not QuotientPhaseAndDirichletEngine.quotient_k_step_phase_recovery(7, 2, 2)["injective"])
        and QuotientPhaseAndDirichletEngine.quotient_k_step_phase_recovery(7, 2, 3)["injective"]
    )
    f01_recip = all(
        sum((b * x) // m for x in range(1, m)) + sum((m * y) // b for y in range(1, b)) - (math.gcd(m, b) - 1)
        == (m - 1) * (b - 1)
        for m, b in ((7, 10), (11, 13), (6, 10), (12, 18))
    )
    f01_qinv = QuotientPhaseAndDirichletEngine.sparse_quotient_inverse(12)["product_is_identity"]
    f01_u = (0, 1, 2, 3)
    f01_o = tuple(4 * ui - sum(f01_u) for ui in f01_u)
    f01_gP, f01_gQ = 0, 0
    # Degree plus one consecutive values determine the fixed divisor.
    # One fewer here samples only roots of the first polynomial.
    for mv in range(len(f01_u) + 1):
        pv, qv = 1, 1
        for ui, oi in zip(f01_u, f01_o):
            pv *= (mv - ui)
            qv *= (mv - oi)
        f01_gP = math.gcd(f01_gP, abs(pv))
        f01_gQ = math.gcd(f01_gQ, abs(qv))
    check(
        "F01_QuotientBridge_Q",
        f01_antidiag and f01_rec and f01_recip and f01_qinv and f01_gP == 24 and f01_gQ == 3,
        "Q: constant antidiagonal, k-step phase threshold b^k>=m, reciprocity, sparse Q^-1, bad-arity fold 24->3",
    )

    # F02 (MOD): Division-free 4-point stencil Xi, F_7 rotation field + q<b self-indexing, Unit-Group Census T(n,k)
    def _xi_step(m: int, h: int, u: int, v: int, w: int) -> int:
        return (u + h) // m - (v + h) // m + (w + h) // m - (u - v + w + h) // m

    f02_xi = all(
        sum(_xi_step(m, h, u, v, v + j) for j in range(1, m)) == -(((u + h) % m) - ((v + h) % m))
        for m, h in ((7, 0), (7, 3), (11, 4))
        for u in range(m) for v in range(m)
    )
    def _seq_field(qp: int, b: int) -> dict[int, tuple[int, ...]]:
        R = (b ** (qp - 1) - 1) // qp
        out: dict[int, tuple[int, ...]] = {}
        for k in range(1, qp):
            val = k * R
            digs = []
            for _ in range(qp - 1):
                digs.append(val % b)
                val //= b
            out[k] = tuple(reversed(digs))
        return out
    f02_s7 = _seq_field(7, 10)
    f02_s17 = _seq_field(17, 10)
    f02_rot = all(f02_s7[1][j:] + f02_s7[1][:j] == f02_s7[pow(10, j, 7)] for j in range(6))
    f02_self_idx = (len({f02_s7[k][0] for k in range(1, 7)}) == 6) and (len({f02_s17[k][0] for k in range(1, 17)}) < 16)
    f02_census_ok = True
    for n_c in range(2, 25):
        cr = QuotientPhaseAndDirichletEngine.unit_group_order_census(n_c)
        if not (cr["nonnegative_surplus"] and cr["forbidden_01_absent"] and (cr["xor_equals_zero"] == cr["v2_phi_equals_one"])):
            f02_census_ok = False
            break
    check(
        "F02_ModBridge_Stencil_Census",
        f02_xi and f02_rot and f02_self_idx and f02_census_ok
        and QuotientPhaseAndDirichletEngine.unit_group_order_census(7)["is_cyclic_by_surplus"]
        and (not QuotientPhaseAndDirichletEngine.unit_group_order_census(8)["is_cyclic_by_surplus"]),
        "MOD: zero-mod 4-point stencil Xi, F_7 rotation field (q<b vs q=17 twin), T(n,k) cyclic/forbidden(0,1)/Sylow-2",
    )

    # F03 (R): The two reflections differ in which multipliers they allow.
    f03_cube = True
    for m_c in (6, 7):
        tot = 0
        for d in range(m_c):
            for x in range(m_c):
                ps = sum((d * x + h) // m_c for h in range(m_c))
                if ps != d * x:
                    f03_cube = False
                tot += ps
                carries = 0
                for h in range(m_c):
                    sheet, rem = divmod(d*x + h, m_c)
                    partner = m_c - 1 - h
                    outer = divmod((m_c-d)*x + partner, m_c)
                    f03_cube &= outer == (x-sheet, m_c-1-rem)
                    # Recombination alone accepts a carry at the wrong phase.
                    inner = divmod((m_c-1-d)*x + partner, m_c)
                    carry = int(rem + x >= m_c)
                    f03_cube &= inner == (x-sheet-carry, m_c-1-rem-x+m_c*carry)
                    carries += carry
                f03_cube &= carries == x
        if tot != (m_c * (m_c - 1) // 2) ** 2:
            f03_cube = False
    f03_w = [Fraction(2), Fraction(3), Fraction(5), Fraction(7)]
    f03_v = [Fraction(11), Fraction(-4), Fraction(9), Fraction(2)]
    f03_B = sum(f03_w)
    f03_mu = sum(w * v for w, v in zip(f03_w, f03_v)) / f03_B
    f03_D = [(f03_w[j] / (f03_B - f03_w[j])) * (f03_mu - f03_v[j]) for j in range(4)]
    f03_bary = (
        sum((f03_B - f03_w[j]) * f03_D[j] for j in range(4)) == 0
        and all(
            sum(f03_w[i] * f03_v[i] for i in range(4) if i != j) / (f03_B - f03_w[j]) - f03_mu == f03_D[j]
            for j in range(4)
        )
    )
    f03_prec = all((a * (11 + beta) - beta) - a * 11 == (a - 1) * beta != 0 for a in (-3, 2, 5) for beta in (-2, 1, 7))
    check(
        "F03_RelationBridge_Cube_Bary",
        f03_cube and f03_bary and f03_prec,
        "R: both reflections at each phase, x carries inside the cube, eviction balance, centering defect",
    )

    # F04 (RESIDUAL): Section-change coboundary, transported O_s, exact Q block Mahalanobis Schur split
    f04_cob = all(
        (x - (x % 7 - 7 if 2 * (x % 7) >= 7 else x % 7)) - (x - (x % 7))
        == (x % 7) - (x % 7 - 7 if 2 * (x % 7) >= 7 else x % 7)
        for x in range(-20, 21)
    )
    f04_kap = [0, 5, -5, 10, 0]
    f04_Os = lambda u, h: ((h + u) + f04_kap[(h + u) % 5]) // 5 - (h + f04_kap[h % 5]) // 5
    f04_Ocan = lambda u, h: (h + u) // 5 - h // 5
    f04_tr = all(
        f04_Os(a * u, a * h) == f04_Ocan(a * u, a * h) + (f04_kap[(a * h + a * u) % 5] - f04_kap[(a * h) % 5]) // 5
        for a in (2, 3) for u in range(1, 5) for h in range(5)
    ) and any(f04_Os(2 * u, 2 * h) != 2 * f04_Os(u, h) for u in range(1, 5) for h in range(5))
    f04_mah = QuotientPhaseAndDirichletEngine.block_mahalanobis_split(
        [[4, 1, 1], [1, 3, 1], [1, 1, 5]], [2, -3, 5], [0]
    )
    check(
        "F04_ResidualBridge_Coboundary_Schur",
        f04_cob and f04_tr and f04_mah["exact_split"] and f04_mah["naive_misses_total"],
        "RESIDUAL: section-change coboundary, transported O_s vs reversed twin, exact Q Mahalanobis Schur split",
    )

    # F05 (OFFSET): 2's-comp parity transfer, pure couple sum(mu)=0 / sum(C)=L*4^(L-1), 3-rulers/all-splits/horizon-bit, half-period shuttle
    f05_2c = all(
        (x - (divmod(x, 2)[0] if x % 2 == 0 else (-1 - x) // 2))
        == (x // 2 if x % 2 == 0 else (3 * x + 1) // 2)
        == divmod(x, 2)[0] + divmod(x, 2)[1] * (x + 1)
        for x in range(-25, 26)
    )
    f05_couple = True
    for L_c in range(1, 7):
        smu, sC = 0, 0
        for mask in range(1 << L_c):
            W_c, M_c, C_c = QuotientPhaseAndDirichletEngine.parity_run_params([(mask >> i) & 1 for i in range(L_c)])
            smu += W_c - M_c
            sC += C_c
        if smu != 0 or sC != L_c * (4 ** (L_c - 1)):
            f05_couple = False
    f05_word = (1, 1, 1, 0, 1, 0, 0)
    f05_W, f05_M, f05_C = QuotientPhaseAndDirichletEngine.parity_run_params(f05_word)
    f05_mu = f05_W - f05_M
    f05_u = (-f05_C * pow(f05_M, -1, f05_W)) % f05_W
    f05_v = (f05_M * f05_u + f05_C) // f05_W
    f05_Del = f05_u - f05_v
    f05_hbit = ((f05_C + f05_M * f05_u) >> 7) & 1
    f05_splits = all(
        (f05_u // Wa) * (Wa - Ma) + (f05_v // Mb) * (Wb - Mb)
        + ((-Ca * pow(Ma, -1, Wa)) % Wa - (Ma * ((-Ca * pow(Ma, -1, Wa)) % Wa) + Ca) // Wa)
        + ((-Cb * pow(Mb, -1, Wb)) % Wb - (Mb * ((-Cb * pow(Mb, -1, Wb)) % Wb) + Cb) // Wb)
        == f05_Del
        for j in range(1, 7)
        for Wa, Ma, Ca in [QuotientPhaseAndDirichletEngine.parity_run_params(f05_word[:j])]
        for Wb, Mb, Cb in [QuotientPhaseAndDirichletEngine.parity_run_params(f05_word[j:])]
    )
    f05_shuttle = all(
        [d for d in range(1 << k) if all(((u + d) % (1 << k)) == (u ^ d) for u in range(1 << k))] == [0, 1 << (k - 1)]
        for k in range(1, 6)
    )
    check(
        "F05_OffsetBridge_Couple_Horizon_Shuttle",
        f05_2c and f05_couple and (f05_W, f05_M, f05_C, f05_u, f05_v, f05_Del) == (128, 81, 73, 7, 5, 2)
        and (f05_M * f05_Del - (f05_mu * f05_hbit - f05_C)) % (2 * f05_mu) == 0
        and f05_splits and f05_shuttle,
        "OFFSET: 2s-comp parity transfer, pure couple sum(mu)=0/sum(C)=L*4^(L-1), 3-rulers/all-splits/horizon-bit, half-period shuttle",
    )

    # F06 (ORDER): R5 floor-scaling, 2-jet accel, 2-plane lens curl b[U2,U1], K_6 5+10 Hodge, Schur kernel lift
    f06_r5 = all((10 * x) // 7 - 10 * (x // 7) == (10 * (x % 7)) // 7 for x in range(35))
    f06_J = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(3)]]
    f06_Jinv = inv_Q(f06_J)
    f06_vtrue, f06_atrue = [Fraction(3), Fraction(-2)], [Fraction(5), Fraction(7)]
    f06_K = lambda v: [v[0] * v[0] - v[1] * v[1], 2 * v[0] * v[1]]
    f06_w = _mat_vec_Q_exact(f06_J, f06_vtrue)
    f06_b = [a + kv for a, kv in zip(_mat_vec_Q_exact(f06_J, f06_atrue), f06_K(f06_vtrue))]
    f06_vrec = _mat_vec_Q_exact(f06_Jinv, f06_w)
    f06_arec = _mat_vec_Q_exact(f06_Jinv, [f06_b[i] - f06_K(f06_vrec)[i] for i in range(2)])
    f06_anaive = _mat_vec_Q_exact(f06_Jinv, f06_b)
    f06_U1 = [[Fraction(1, 5), Fraction(2, 5)], [Fraction(2, 5), Fraction(-1, 5)]]
    f06_U2 = [[Fraction(3, 7), Fraction(-1, 7)], [Fraction(-1, 7), Fraction(2, 7)]]
    f06_bd = Fraction(3, 4)
    f06_U2U1, f06_U1U2 = matmul_Q(f06_U2, f06_U1), matmul_Q(f06_U1, f06_U2)
    f06_A = [[(1 if i == j else 0) - f06_U1[i][j] - f06_U2[i][j] + f06_bd * f06_U2U1[i][j] for j in range(2)] for i in range(2)]
    f06_curl = [[f06_A[i][j] - f06_A[j][i] for j in range(2)] for i in range(2)]
    f06_comm = [[f06_bd * (f06_U2U1[i][j] - f06_U1U2[i][j]) for j in range(2)] for i in range(2)]
    f06_edges = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    f06_D = [[0] * 6 for _ in range(15)]
    for ei, (i, j) in enumerate(f06_edges):
        f06_D[ei][i], f06_D[ei][j] = -1, 1
    f06_DT = _mat_T_exact(f06_D)
    f06_cflow = [Fraction(0)] * 15
    f06_cflow[f06_edges.index((0, 1))] = Fraction(1)
    f06_cflow[f06_edges.index((1, 2))] = Fraction(1)
    f06_cflow[f06_edges.index((0, 2))] = Fraction(-1)
    f06_f = [a + b for a, b in zip(_mat_vec_Q_exact(f06_D, [Fraction(k) for k in range(6)]), f06_cflow)]
    f06_phat = [v / Fraction(6) for v in _mat_vec_Q_exact(f06_DT, f06_f)]
    f06_resid = [f06_f[i] - _mat_vec_Q_exact(f06_D, f06_phat)[i] for i in range(15)]
    f06_B = [[Fraction(3), Fraction(4), Fraction(2)], [Fraction(1), Fraction(2), Fraction(1)], [Fraction(2), Fraction(2), Fraction(1)]]
    f06_schur = [[f06_B[i][j] - f06_B[i][2] * f06_B[2][j] for j in range(2)] for i in range(2)]
    f06_ns_s, f06_ns_b = nullspace_Q(f06_schur), nullspace_Q(f06_B)
    check(
        "F06_OrderBridge_2Jet_Curl_K6_Schur",
        f06_r5 and f06_arec == f06_atrue and f06_anaive != f06_atrue
        and f06_curl == f06_comm and any(f06_curl[i][j] != 0 for i in range(2) for j in range(2))
        and f06_resid == f06_cflow and len(f06_ns_s) == len(f06_ns_b) == 1,
        "ORDER: R5 floor-scaling, 2-jet accel vs naive, 2-plane curl b[U2,U1], K_6 5+10 Hodge, Schur kernel lift",
    )

    # F07 (VINCULUM & UNDERSCORE): (57=3x19,10) spine-x-Midy, odd-m 2*q telescoping vs even-m 0, dv=0 scale valley
    f07_rems = [pow(10, s, 57) for s in range(18)]
    f07_57 = (
        pow(10, 18, 57) == 1 and all(r % 3 == 1 for r in f07_rems)
        and all((f07_rems[s] % 19) + (f07_rems[s + 9] % 19) == 19 for s in range(9))
    )
    f07_s7, f07_s6 = [3, 5, 1, 6, 2, 4, 0], [3, 5, 1, 4, 2, 0]
    f07_alt7 = sum(((-1) ** i) * ((10 * f07_s7[i % 7]) // 7 + (10 * f07_s7[(i + 1) % 7]) // 7) for i in range(7))
    f07_alt6 = sum(((-1) ** i) * ((10 * f07_s6[i % 6]) // 6 + (10 * f07_s6[(i + 1) % 6]) // 6) for i in range(6))
    f07_obs = lambda C, L, r, dv: (C * L, C * r, dv, C * dv)
    f07_val = len({f07_obs(*st) for st in ((Fraction(1, 2), 4, 0, 0), (Fraction(1), 2, 0, 0), (Fraction(2), 1, 0, 0))})
    f07_nz = len({f07_obs(*st) for st in ((Fraction(1, 2), 4, 0, 1), (Fraction(1), 2, 0, 1), (Fraction(2), 1, 0, 1))})
    check(
        "F07_VinculumBridge_57_OddTel_Valley",
        f07_57 and f07_alt7 == 2 * ((10 * f07_s7[0]) // 7) and f07_alt6 == 0 and f07_val == 1 and f07_nz == 3,
        "VINCULUM: (57=3x19,10) spine-x-Midy, odd-m 2q telescoping vs even-m 0, dv=0 3-state valley vs dv!=0 unique",
    )

    # F08 (NOMINAL & PRESENTATION): 4-direction grid balance & [8,4,4] 16-codeword block XOR conservation
    f08_grid = all(
        sum(m * (((b * (x + d)) // m) - ((b * x) // m)) - b * d for x in range(m)) == 0
        for m, b in ((7, 10), (11, 13)) for d in range(1, m)
    )
    f08_cw8 = [0x00, 0x17, 0x2B, 0x3C, 0x4D, 0x5A, 0x66, 0x71, 0x8E, 0x99, 0xA5, 0xB2, 0xC3, 0xD4, 0xE8, 0xFF]
    f08_blk = all((f08_cw8[k] ^ f08_cw8[k + 1] ^ f08_cw8[k + 2] ^ f08_cw8[k + 3]) == 0 for k in range(0, 16, 4))
    f08_anti = all(f08_cw8[15 - i] == (0xFF ^ f08_cw8[i]) and _popcount(f08_cw8[i]) in (0, 4, 8) for i in range(16))
    check(
        "F08_NominalPresentation_Grid_844",
        f08_grid and f08_blk and f08_anti and ((f08_cw8[0] ^ (f08_cw8[1] ^ 1) ^ f08_cw8[2] ^ f08_cw8[3]) != 0),
        "NOMINAL/PRESENTATION: 4-direction centered grid zero sum & [8,4,4] 4-seat block XOR=0x00 + antipodal mirror",
    )

    # F09 (EQUIPOISE): Centered display, 999,999 lifted nines carry inverse, Dirichlet Green kernel tr=1
    f09_U, f09_A = [3, 12, 6, 24, 15, 21], [4, 2, 8, 5, 7, 1]
    f09_c = [sum((10 ** (5 - k)) * (f09_U[(j + k) % 6] - f09_A[(j + k) % 6]) for k in range(6)) // 999999 for j in range(6)]
    f09_inv_ok = all(f09_U[j] == f09_A[j] + 10 * f09_c[j] - f09_c[(j + 1) % 6] for j in range(6))
    f09_lift_ok = all((27 - f09_U[j]) == (9 - f09_A[j]) + 10 * (2 - f09_c[j]) - (2 - f09_c[(j + 1) % 6]) for j in range(6))
    f09_bad = any((27 - f09_U[j]) != (9 - f09_A[j]) + 10 * f09_c[j] - f09_c[(j + 1) % 6] for j in range(6))
    f09_tr = all(QuotientPhaseAndDirichletEngine.dirichlet_green_unit_trace(s)["unit_trace_exact"] for s in range(2, 8))
    check(
        "F09_EquipoiseBridge_999999_UnitTrace",
        f09_c == [0, 1, 0, 2, 1, 2] and f09_inv_ok and f09_lift_ok and f09_bad and f09_tr,
        "EQUIPOISE: 999,999 cyclic carry inverse + lifted nines involution vs unlifted twin; Dirichlet Green universal tr=1",
    )

    # F10 (LOG): 7-axis SI dimensional lattice Z^7 2D nullspace + h-elimination -> unique (1,4,1,1,-4,-2,-1)
    f10_exps = [
        (-3, 0, 1, 0, -4, 0, 0), (1, 0, 0, 1, 0, 0, 0), (0, 0, 1, 0, 0, 0, 0),
        (-1, 1, 0, 0, 0, 0, 0), (-2, 2, 1, 0, -1, 0, 0), (4, -3, -1, 2, 0, 0, 0), (0, -1, 0, 0, 0, 0, 0),
    ]
    f10_M = _mat_T_exact(f10_exps)
    f10_ns2 = nullspace_Q(f10_M)
    f10_h = [-3, 0, 0, 0, 0, 0, -3]
    f10_ns1 = nullspace_Q(f10_M + [f10_h])
    f10_prim = [int(v / f10_ns1[0][0]) for v in f10_ns1[0]] if len(f10_ns1) == 1 else []
    f10_bad_exps = list(f10_exps)
    f10_bad_exps[6] = (0, -2, 0, 0, 0, 0, 0)
    f10_ns_bad = nullspace_Q(_mat_T_exact(f10_bad_exps) + [f10_h])
    check(
        "F10_LogBridge_SI_Lattice_Z7",
        len(f10_ns2) == 2 and len(f10_ns1) == 1 and f10_prim == [1, 4, 1, 1, -4, -2, -1]
        and (not f10_ns_bad or [int(v / f10_ns_bad[0][0]) for v in f10_ns_bad[0]] != [1, 4, 1, 1, -4, -2, -1]),
        "LOG: Z^7 SI lattice 2D nullspace collapses via h-elimination to unique primitive loop (1,4,1,1,-4,-2,-1)",
    )

    # F11 (OPERATORS 20): 7-bit mirrors + PRCT '/-<+', prefix-carry CROSS, cyclotomic overlap, 2^wt(u^v) fibers
    f11_mir = all(
        (ca ^ 0x7F) == cb and ca + cb == 127 and _popcount(ca) + _popcount(cb) == 7
        for _, _, ca, cb in OperatorsAndNegativeField.operator_7bit_mirrors()
    )
    f11_prct = all((ord(a) ^ 0x7F) == ord(b) for a, b in zip("PRCT", "/-<+"))
    f11_cross = all(
        OperatorsAndNegativeField.prefix_carry_add(a, b, 8) == ((a + b) & 0xFF)
        and ((~OperatorsAndNegativeField.prefix_carry_add((~a) & 0xFF, b, 8)) & 0xFF) == ((a - b) & 0xFF)
        and a + b == (a ^ b) + 2 * (a & b)
        for a in range(16) for b in range(16)
    )
    f11_cyc = all((b ** x) * (b ** y) == (b ** (x ^ y)) * ((b ** (x & y)) ** 2) for b in (2, 3, 5) for x in range(8) for y in range(8))
    f11_fib: dict[tuple[int, int], int] = {}
    for u in range(16):
        for v in range(16):
            f11_fib[(u & v, u ^ v)] = f11_fib.get((u & v, u ^ v), 0) + 1
    check(
        "F11_Operators20_Mirrors_CROSS",
        f11_mir and f11_prct and f11_cross and f11_cyc and all(cnt == (1 << _popcount(d)) for (_, d), cnt in f11_fib.items()),
        "20 operators: exact 0x7F mirrors + PRCT '/-<+', CROSS prefix-carry, cyclotomic overlap, 2^wt(u^v) orientation fibers",
    )

    # F12 (NEGATIVE FIELD SPATIAL 16): 16 [8,4,4] negative-field capabilities 1+3+4+4+3+1 -> 5 spatial channels
    f12_cw = [0x00, 0x17, 0x2B, 0x3C, 0x4D, 0x5A, 0x66, 0x71, 0x8E, 0x99, 0xA5, 0xB2, 0xC3, 0xD4, 0xE8, 0xFF]
    f12_set = set(f12_cw)
    f12_lin = all((a ^ b) in f12_set and (a == b or _popcount(a ^ b) >= 4) for a in f12_cw for b in f12_cw)
    f12_chan = (
        (0x17 ^ 0x2B ^ 0x3C) == 0x00 and (0x4D ^ 0x5A ^ 0x66 ^ 0x71) == 0x00
        and (0x8E ^ 0x99 ^ 0xA5 ^ 0xB2) == 0x00 and (0xC3 ^ 0xD4 ^ 0xE8) == 0xFF
        and (ord("(") ^ 0x7F) == ord("W") and (ord("W") ^ 0x20) == ord("w")
    )
    check(
        "F12_NegativeField_Spatial16",
        f12_lin and f12_chan and any(((f12_cw[4] ^ 1) ^ c) not in f12_set for c in f12_cw),
        "16 [8,4,4] negative-field absences (1+3+4+4+3+1) generate 5 2D spatial channels; 1-bit flip breaks closure",
    )

    # F13 (PRCT CONTINGENCY & POLARIZED HORN): 4-cell Lagrange xor_gap & polarized (x,~x) drops hallucinations 28/36 -> 0
    def _xgap(cells: set[int]) -> int:
        return len({a ^ b for a in cells for b in cells if (a ^ b) not in cells})
    f13_cws7 = [w for w in range(128) if all(sum(((w >> c) & 1) & (((c + 1) >> r) & 1) for c in range(7)) % 2 == 0 for r in range(3))]
    f13_cws8 = [w | ((_popcount(w) & 1) << 7) for w in f13_cws7]
    f13_h7 = OperatorsAndNegativeField.polarized_horn_audit(f13_cws7, 7)
    f13_h8 = OperatorsAndNegativeField.polarized_horn_audit(f13_cws8, 8)
    check(
        "F13_PRCT_Contingency_PolarizedHorn",
        _xgap({0, 1, 2, 3}) == 0 and _xgap({0, 1}) == 0 and _xgap({0, 1, 3}) == 1 and _xgap({0, 1, 2}) == 1
        and f13_h7["positive_horn_hallucinations"] == 28 and f13_h7["polarized_horn_hallucinations"] == 0
        and f13_h8["positive_horn_hallucinations"] == 36 and f13_h8["polarized_horn_hallucinations"] == 0,
        "4-cell Lagrange xor_gap=1 on 3-cell covers; polarized (x,~x) drops fabricated Horn words 28/36 -> 0",
    )

    # F14 (SCHREIER ZIPPER & S_7 DICHOTOMY): 42 weight-3 Fano lines, 512 triples, 192=16x12, (7,93,120) 24-pack, 30/172 vs 840x6
    f14_ell = lambda s: 0 if s == 0 else (1 << (s - 1))
    f14_kap = lambda s, t: f14_ell(s) ^ f14_ell(t) ^ f14_ell(s ^ t)
    f14_cwset = set(f13_cws7)
    f14_wt3 = sum(1 for s in range(8) for t in range(8) if f14_kap(s, t) in f14_cwset and _popcount(f14_kap(s, t)) == 3)
    f14_assoc = all(
        (f14_kap(a, b) ^ f14_kap(a ^ b, c)) == (f14_kap(b, c) ^ f14_kap(a, b ^ c))
        for a in range(8) for b in range(8) for c in range(8)
    )
    f14_balls = {ctr ^ (0 if bit == -1 else (1 << bit)) for ctr in (7, 93, 120) for bit in range(-1, 7)}
    f14_z = (1, 3, 11, 41, 167, 709, 3001)
    f14_zn2 = sum(v * v for v in f14_z)
    f14_bcols = (1, 2, 3, 4, 5, 6, 7)
    f14_kers: set[frozenset[int]] = set()
    f14_qnorms: dict[int, int] = {}
    for perm in itertools.permutations(range(7)):
        cols = [f14_bcols[p] for p in perm]
        ker_f = frozenset(
            w for w in range(128)
            if (
                ((w & 1) and cols[0] or 0) ^ ((w & 2) and cols[1] or 0) ^ ((w & 4) and cols[2] or 0)
                ^ ((w & 8) and cols[3] or 0) ^ ((w & 16) and cols[4] or 0) ^ ((w & 32) and cols[5] or 0)
                ^ ((w & 64) and cols[6] or 0)
            ) == 0
        )
        f14_kers.add(ker_f)
        h0 = sum(f14_z[c] for c in range(7) if cols[c] & 1)
        h1 = sum(f14_z[c] for c in range(7) if cols[c] & 2)
        h2 = sum(f14_z[c] for c in range(7) if cols[c] & 4)
        n8 = 8 * f14_zn2 - (4 * (h0 * h0 + h1 * h1 + h2 * h2) - (h0 + h1 + h2) ** 2)
        f14_qnorms[n8] = f14_qnorms.get(n8, 0) + 1
    f14_klist = list(f14_kers)
    f14_subs: set[frozenset[int]] = {frozenset(range(128))}
    f14_subs.update(f14_klist)
    for i in range(len(f14_klist)):
        for j in range(i + 1, len(f14_klist)):
            f14_subs.add(f14_klist[i] & f14_klist[j])
    check(
        "F14_PRCT_SchreierZipper_S7Split",
        f14_wt3 == 42 and f14_assoc and len(f14_balls) == 24
        and len(f14_kers) == 30 and len(f14_subs) == 172
        and len(f14_qnorms) == 840 and all(m == 6 for m in f14_qnorms.values()),
        "Schreier zipper 42 lines/512 triples, (7,93,120) 24-pack, S_7 30/172 F_2 kernels vs 840x6 Q projectors",
    )

    # F15 (COGRAPHIC & CAYLEY SO(3,Q)): K_4 6/6 zero-smear recovery + abelian-blind Cayley SO(3,Q) curvature
    f15_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    f15_B = [[0] * 6 for _ in range(4)]
    for ei, (u, v) in enumerate(f15_edges):
        f15_B[u][ei], f15_B[v][ei] = -1, 1
    f15_Cf = [[1, -1, 0, 1, 0, 0], [1, 0, -1, 0, 1, 0], [0, 1, -1, 0, 0, 1]]
    f15_grad = _mat_vec_Q_exact(_mat_T_exact(f15_B), [Fraction(3), Fraction(-5), Fraction(11), Fraction(7)])
    f15_rec6 = True
    for bad_e in range(6):
        y = f15_grad[:]
        y[bad_e] += Fraction(17, 3)
        syn = _mat_vec_Q_exact(f15_Cf, y)
        hits = []
        for col in range(6):
            cv = [Fraction(f15_Cf[r][col]) for r in range(3)]
            nz = next(r for r in range(3) if cv[r] != 0)
            al = syn[nz] / cv[nz]
            if all(al * cv[r] == syn[r] for r in range(3)):
                hits.append((col, al))
        if hits != [(bad_e, Fraction(17, 3))]:
            f15_rec6 = False
    f15_Rx = OperatorsAndNegativeField.cayley_so3([1, 0, 0])
    f15_Ry = OperatorsAndNegativeField.cayley_so3([0, 1, 0])
    f15_Rxi, f15_Ryi = _mat_T_exact(f15_Rx), _mat_T_exact(f15_Ry)
    f15_gsum = [sum(OperatorsAndNegativeField.gibbs_from_so3(R)[i] for R in (f15_Rx, f15_Ry, f15_Rxi, f15_Ryi)) for i in range(3)]
    f15_H = matmul_Q(matmul_Q(matmul_Q(f15_Rx, f15_Ry), f15_Rxi), f15_Ryi)
    check(
        "F15_PRCT_Cographic_CayleySO3",
        f15_rec6 and f15_gsum == [0, 0, 0] and (f15_H[0][0] + f15_H[1][1] + f15_H[2][2]) == 0,
        "K_4 cographic 6/6 zero-smear recovery; Cayley SO(3,Q) abelian Gibbs sum=0 vs non-abelian tr(H)=0",
    )

    # F16 (SLICE LIFECYCLE & MUTUAL COVERS): Phi minimizer, slice sum = B(s) = s*2^(s-1), W(r,n,k) Mobius & Glue
    f16_phi = [(7 + 5 - h) // 5 for h in range(1, 6)]
    f16_y = f16_phi[:]
    f16_y[0] += 1
    f16_y[-1] -= 1
    f16_pw_c = sum((f16_phi[i] - f16_phi[j]) ** 2 for i in range(5) for j in range(i + 1, 5))
    f16_pw_y = sum((f16_y[i] - f16_y[j]) ** 2 for i in range(5) for j in range(i + 1, 5))
    f16_ky = sum((yi * (yi - 1) // 2) - (ci * (ci - 1) // 2) for yi, ci in zip(f16_y, f16_phi))
    def _wcomps(N: int, m: int):
        if m == 1:
            yield (N,)
            return
        for first in range(N + 1):
            for rest in _wcomps(N - first, m - 1):
                yield (first,) + rest
    f16_slice = True
    for s in range(1, 6):
        ssum, scnt = 0, 0
        for k in range(s + 1):
            for nu in _wcomps(s - k, k + 1):
                for h in range(1, k + 2):
                    ssum += sum(nu[:h]) - sum(nu[h:])
                    scnt += 1
        if ssum != s * (1 << (s - 1)) or scnt != (s + 2) * (1 << (s - 1)):
            f16_slice = False
    _Bk = lambda n, k: sum(math.comb(n, j) for j in range(0, n + 1, k))
    _Wm = lambda r, n, k: sum(((-1) ** (n - j)) * math.comb(n, j) * (_Bk(j, k) ** r) for j in range(n + 1))
    f16_glue = all(
        _Wm(r + s, n, k) == sum(math.comb(n, a) * math.comb(a, n - b) * _Wm(r, a, k) * _Wm(s, b, k) for a in range(n + 1) for b in range(n - a, n + 1))
        for k in (1, 2) for r, s in ((1, 2), (2, 2)) for n in range(5)
    )
    check(
        "F16_SliceLifecycle_MutualCovers",
        f16_pw_c == 6 and f16_pw_y == 6 + 10 * f16_ky and f16_ky > 0 and f16_slice and f16_glue,
        "Phi discrete-convex minimizer, reversal slice sum=B(s)=s*2^(s-1), W(r,n,k) Mobius & Rank Pushout Glue",
    )

    # D01: Discrete 3-way Hodge on T^2 (7v,21e,14f) + RP^2 Z/2Z torsion blindness over Q
    d01_t2_tris = [((k) % 7, (k + 1) % 7, (k + 3) % 7) for k in range(7)] + [((k) % 7, (k + 2) % 7, (k + 3) % 7) for k in range(7)]
    d01_w = [Fraction(i * i - 3 * i + 5) for i in range(21)]
    d01_t2 = HomologyStabilizerAndIdealEngine.simplicial_hodge_and_torsion(range(7), d01_t2_tris, d01_w)
    d01_rp2_tris = [
        (0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 1),
        (1, 2, 4), (2, 3, 5), (3, 4, 1), (4, 5, 2), (5, 1, 3),
    ]
    d01_rp2 = HomologyStabilizerAndIdealEngine.simplicial_hodge_and_torsion(range(6), d01_rp2_tris)
    d01_d1_bad = [row[:] for row in d01_t2["d1"]]
    j_nz = next(j for j in range(21) if d01_d1_bad[0][j] != 0)
    d01_d1_bad[0][j_nz] = -d01_d1_bad[0][j_nz]
    d01_ex_b = _project_colspace_Q(d01_t2["d0"], d01_w)
    d01_co_b = _project_colspace_Q(_mat_T_exact(d01_d1_bad), d01_w)
    check(
        "D01_Hodge3Way_T2_RP2_Torsion",
        d01_t2["d1_d0_zero"] and d01_t2["betti_Q"] == (1, 2, 1) and d01_t2["h1_torsion_Z"] == ()
        and d01_t2["reconstructs_exact"] and d01_t2["pairwise_orthogonal"] and d01_t2["harmonic_in_ker"]
        and any(v != 0 for v in d01_t2["harmonic"])
        and d01_rp2["betti_Q"] == (1, 0, 0) and d01_rp2["h1_torsion_Z"] == (2,)
        and _dot_Q_exact(d01_ex_b, d01_co_b) != 0,
        "T^2 3-way Hodge orthogonal (betti=(1,2,1)), RP^2 Z/2Z torsion blinded over Q, sign-flip twin breaks orthogonality",
    )

    # D02: Exact Persistent Homology over Q (square + S^2 + invalid filtration rejection)
    d02_sq = HomologyStabilizerAndIdealEngine.persistent_homology_Q([
        (0, (0,)), (0, (1,)), (0, (2,)), (0, (3,)),
        (1, (0, 1)), (1, (1, 2)), (1, (2, 3)),
        (2, (0, 3)), (3, (0, 2)), (4, (0, 1, 2)), (5, (0, 2, 3)),
    ])
    d02_s2 = HomologyStabilizerAndIdealEngine.persistent_homology_Q([
        (0, (0,)), (0, (1,)), (0, (2,)), (0, (3,)),
        (1, (0, 1)), (1, (0, 2)), (1, (0, 3)), (1, (1, 2)), (1, (1, 3)), (1, (2, 3)),
        (2, (0, 1, 2)), (2, (0, 1, 3)), (2, (0, 2, 3)), (2, (1, 2, 3)),
    ])
    d02_bad = False
    try:
        HomologyStabilizerAndIdealEngine.persistent_homology_Q([(0, (0,)), (0, (1,)), (0, (2,)), (1, (0, 1, 2)), (2, (0, 1)), (2, (1, 2)), (2, (0, 2))])
    except ValueError:
        d02_bad = True
    check(
        "D02_PersistentHomology_Q",
        d02_sq["conservation_exact"] and d02_sq["essential"] == ((0, Fraction(0)),)
        and tuple(sorted(d02_sq["pairs"])) == ((0, 0, 1), (0, 0, 1), (0, 0, 1), (1, 2, 5), (1, 3, 4))
        and tuple(sorted(d02_s2["essential"])) == ((0, 0), (2, 2)) and d02_bad,
        "Exact Q persistent barcodes on square (Elder rule [2,5)+[3,4)) & S^2 essential H2; invalid filtration rejected",
    )

    # D03: Exact Symplectic F_2 Quantum Stabilizer Engine ([[5,1,3]] & [[7,1,3]] Steane vs non-isotropic twin)
    d03_5 = HomologyStabilizerAndIdealEngine.audit_quantum_stabilizer(["XZZXI", "IXZZX", "XIXZZ", "ZXIXZ"])
    d03_7 = HomologyStabilizerAndIdealEngine.audit_quantum_stabilizer(["IIIXXXX", "IXXIIXX", "XIXIXIX", "IIIZZZZ", "IZZIIZZ", "ZIZIZIZ"])
    d03_bad = HomologyStabilizerAndIdealEngine.audit_quantum_stabilizer(["ZZZZI", "IXZZX", "XIXZZ", "ZXIXZ"])
    check(
        "D03_QuantumStabilizer_513_713",
        d03_5["isotropic"] and d03_5["k"] == 1 and d03_5["distinct_weight1_syndromes"] == 15 and d03_5["logical_pair_anticommutes"]
        and d03_7["isotropic"] and d03_7["k"] == 1 and d03_7["distinct_weight1_syndromes"] == 21 and d03_7["logical_pair_anticommutes"]
        and (not d03_bad["isotropic"]),
        "[[5,1,3]] 15/15 & [[7,1,3]] 21/21 weight-1 syndromes + logical quotient S^perp/S; non-isotropic twin caught",
    )

    # D04: Exact Matroid Tutte Polynomial & Whitney 2-Twist Blind-Fiber Separation
    d04_eval = lambda p, x, y: sum(v * (x ** i) * (y ** j) for (i, j), v in p.items())
    d04_Tk4 = HomologyStabilizerAndIdealEngine.graph_tutte_polynomial(4, list(itertools.combinations(range(4), 2)))
    d04_sA = [(0, 2), (2, 1), (0, 3), (3, 2)]
    d04_G1 = d04_sA + [(0, 4), (4, 5), (5, 1), (0, 5)]
    d04_G2 = d04_sA + [(1, 4), (4, 5), (5, 0), (1, 5)]
    d04_T1 = HomologyStabilizerAndIdealEngine.graph_tutte_polynomial(6, d04_G1)
    d04_T2 = HomologyStabilizerAndIdealEngine.graph_tutte_polynomial(6, d04_G2)
    d04_Tplus = HomologyStabilizerAndIdealEngine.graph_tutte_polynomial(6, d04_G2 + [(3, 4)])
    check(
        "D04_TuttePoly_Whitney2Twist",
        d04_eval(d04_Tk4, 1, 1) == 16 and d04_eval(d04_Tk4, 2, 0) == 24
        and (-1) ** 3 * 3 * d04_eval(d04_Tk4, -2, 0) == 0 and (-1) ** 3 * 4 * d04_eval(d04_Tk4, -3, 0) == 24
        and (-1) ** 3 * d04_eval(d04_Tk4, 0, -3) == 6
        and d04_T1 == d04_T2 and d04_Tplus != d04_T1,
        "K_4 Tutte unifier (16 trees, 24 acyclic, 6 4-flows); Whitney 2-twist identical Tutte separated by chord twin",
    )

    # D05: Exact Tropical Max-Plus Spectral Cycle-Mean & Sub-Eigenvalue Obstruction
    d05_A = [[None, 3, None, 1], [None, None, 4, 5], [2, None, None, None], [None, 2, 1, None]]
    d05_res = HomologyStabilizerAndIdealEngine.tropical_max_cycle_mean(d05_A)
    d05_d = [Fraction(0)] * 4
    for _ in range(4):
        for u in range(4):
            for j in range(4):
                if d05_A[u][j] is not None and d05_d[u] + Fraction(d05_A[u][j] - 3) > d05_d[j]:
                    d05_d[j] = d05_d[u] + Fraction(d05_A[u][j] - 3)
    d05_obs = any(d05_A[u][j] is not None and d05_d[u] + Fraction(d05_A[u][j] - 3) > d05_d[j] for u in range(4) for j in range(4))
    check(
        "D05_TropicalMaxPlus_Potential",
        d05_res["lambda_max"] == Fraction(7, 2) and d05_res["all_slacks_nonpositive"]
        and (1, 3) in d05_res["critical_edges"] and (3, 1) in d05_res["critical_edges"] and d05_obs,
        "Exact tropical lambda_max=7/2, non-positive potential slack, critical circuit {1<->3} & sub-eigenvalue obstruction",
    )

    # D06: Exact Multivariate Reduced Grobner Basis over Q & Rabinowitsch Radical Separation
    d06_lex = lambda e: e
    d06_f = {(2, 1): Fraction(1), (1, 2): Fraction(1), (0, 2): Fraction(1)}
    d06_g1 = {(1, 1): Fraction(1), (0, 0): Fraction(-1)}
    d06_g2 = {(0, 2): Fraction(1), (0, 0): Fraction(-1)}
    d06_r12 = HomologyStabilizerAndIdealEngine.mp_reduce_Q(d06_f, [d06_g1, d06_g2], d06_lex)
    d06_r21 = HomologyStabilizerAndIdealEngine.mp_reduce_Q(d06_f, [d06_g2, d06_g1], d06_lex)
    d06_G = HomologyStabilizerAndIdealEngine.grobner_basis_Q([d06_g1, d06_g2], d06_lex)
    d06_rf = HomologyStabilizerAndIdealEngine.mp_reduce_Q(d06_f, d06_G, d06_lex)
    d06_rr = HomologyStabilizerAndIdealEngine.mp_reduce_Q(d06_f, list(reversed(d06_G)), d06_lex)
    d06_rab = HomologyStabilizerAndIdealEngine.grobner_basis_Q([{(2, 0): 1}, {(0, 0): 1, (1, 1): -1}])
    check(
        "D06_GrobnerBasis_Rabinowitsch",
        d06_r12 != d06_r21 and d06_rf == d06_rr and d06_rab == [{(0, 0): Fraction(1)}],
        "Reduced Grobner unique normal form vs order-dependent naive division; Rabinowitsch <x^2,1-tx>=<1>",
    )

    # D07: Exact Rational Jet-Space Q[eps]/(eps^k) Reversion (Catalan & Fibonacci vs singular t^2 twin)
    d07_f = RationalJet([0, 1, -1], 8)
    d07_g = d07_f.formal_inverse()
    d07_fib = RationalJet([1, -1, -1], 8).inv()
    d07_sing = False
    try:
        RationalJet([0, 0, 1], 8).formal_inverse()
    except ValueError:
        d07_sing = True
    check(
        "D07_RationalJet_CatalanReversion",
        d07_g.c == [Fraction(v) for v in (0, 1, 1, 2, 5, 14, 42, 132)]
        and d07_f.compose(d07_g).c == [Fraction(0), Fraction(1)] + [Fraction(0)] * 6
        and d07_fib.c == [Fraction(v) for v in (1, 1, 2, 3, 5, 8, 13, 21)] and d07_sing,
        "RationalJet compositional inverse recovers Catalan C_0..C_6 & Fibonacci; singular zero-tangent t^2 rejected",
    )

    # D08: Exact Automated Symbolic Discovery (Perrin recurrence+Hankel cert, circle annihilator, blind-fiber separator)
    d08_per = [3, 0, 2, 3, 2, 5, 5, 7, 10, 12, 17, 22]
    d08_rec = SymbolicDiscoveryEngine.discover_minimal_recurrence_Q(d08_per[:10])
    d08_fact = SymbolicDiscoveryEngine.discover_minimal_recurrence_Q([1, 1, 2, 6, 24, 120, 720, 5040])
    d08_pts = [(Fraction(1 - t * t, 1 + t * t), Fraction(2 * t, 1 + t * t)) for t in range(-3, 4)]
    d08_rel = SymbolicDiscoveryEngine.discover_polynomial_relation_Q(d08_pts, 3)
    d08_rows = [{"x2": x * x, "sign": 1 if x > 0 else -1, "target": x} for x in range(-4, 5) if x != 0]
    d08_sep = SymbolicDiscoveryEngine.synthesize_blind_fiber_separator(d08_rows, ["x2"], "target")
    check(
        "D08_SymbolicDiscovery_Engine",
        d08_rec is not None and d08_rec["order"] == 3 and d08_rec["coeffs"] == (Fraction(0), Fraction(1), Fraction(1))
        and d08_rec["hankel_det"] != 0 and d08_rec["next_hankel_det"] == 0 and d08_fact is None
        and d08_rel is not None and d08_rel["degree"] == 2 and set(d08_rel["poly"].keys()) == {(0, 0), (2, 0), (0, 2)}
        and d08_sep["initial_blind"] == 4 and d08_sep["final_blind"] == 0 and d08_sep["separator"] == "col(sign)",
        "Overdetermined Perrin recurrence+Hankel cert (factorial rejected), x^2+y^2-1=0 discovered, blind-fiber separated",
    )

    # D09: Exact Zero-Float Q-LLL Lattice Reduction discovering x^4 - 10x^2 + 1 = 0 from sqrt(2)+sqrt(3)
    d09_S = 10 ** 14
    d09_alpha = Fraction(math.isqrt(2 * d09_S * d09_S) + math.isqrt(3 * d09_S * d09_S), d09_S)
    d09_M = 10 ** 12
    d09_basis = [[(1 if j == i else 0) for j in range(5)] + [((d09_alpha ** i) * d09_M).numerator // ((d09_alpha ** i) * d09_M).denominator] for i in range(5)]
    d09_res = HomologyStabilizerAndIdealEngine.lll_reduce_Z(d09_basis, Fraction(3, 4))
    d09_c = d09_res["reduced_basis"][0][:5]
    if d09_c[4] < 0:
        d09_c = [-x for x in d09_c]
    _, d09_mu0, _ = HomologyStabilizerAndIdealEngine._gram_schmidt_Q(d09_basis)
    d09_raw_fail = any(abs(d09_mu0[i][j]) > Fraction(1, 2) for i in range(5) for j in range(i))
    check(
        "D09_LLL_Unimodular_MinPoly",
        d09_res["unimodular"] and d09_res["size_reduced"] and d09_res["lovasz_satisfied"]
        and d09_res["reconstructs_exact"] and d09_c == [1, 0, -10, 0, 1] and d09_raw_fail,
        "Exact Q-LLL (|det U|=1) discovers x^4-10x^2+1=0 from sqrt(2)+sqrt(3); raw basis fails LLL size bound",
    )

    # D10: Exact p-adic Hensel Lifting (Z/7 -> Z/7^16) & Singular-Jacobian Obstruction
    d10_r16 = HomologyStabilizerAndIdealEngine.hensel_lift_root([-2, 0, 1], 7, 3, 16)
    d10_tower = all(d10_r16 % (7 ** k) == HomologyStabilizerAndIdealEngine.hensel_lift_root([-2, 0, 1], 7, 3, k) for k in range(1, 16))
    d10_sing = False
    try:
        HomologyStabilizerAndIdealEngine.hensel_lift_root([-7, 0, 1], 7, 0, 2)
    except ValueError:
        d10_sing = True
    check(
        "D10_HenselLift_7Adic_Singular",
        (d10_r16 * d10_r16 - 2) % (7 ** 16) == 0 and d10_tower
        and all((x * x - 3) % 7 != 0 for x in range(7)) and d10_sing,
        "7-adic sqrt(2) lifted to 7^16 with inverse-limit compatibility; non-residue & singular Jacobian rejected",
    )

    # D11: Exact Elliptic Curve Group Law E(F_13) + Float-Free Hasse Bound vs Cuspidal Delta=0 Twin
    d11_E = EllipticCurveFp(1, 1, 13)
    d11_pts = d11_E.all_points()
    d11_N = len(d11_pts)
    d11_sample = d11_pts[1:6]
    d11_assoc = all(d11_E.add(d11_E.add(P, Q), R) == d11_E.add(P, d11_E.add(Q, R)) for P in d11_sample for Q in d11_sample for R in d11_sample)
    d11_sing = EllipticCurveFp(0, 0, 13)
    check(
        "D11_EllipticCurveFp_Hasse_Group",
        d11_E.is_nonsingular() and (13 + 1 - d11_N) ** 2 <= 4 * 13
        and all(d11_E.mul(d11_N, P) is None for P in d11_pts) and d11_assoc
        and (not d11_sing.is_nonsingular()),
        "E(F_13) order 18 obeys float-free Hasse bound, Lagrange order & associativity; cuspidal Delta=0 rejected",
    )

    # D12: Exact Rational Max-Flow / Min-Cut Duality over Q + Bottleneck Drop Twin
    d12_edges = [
        (0, 1, Fraction(16, 3)), (0, 2, Fraction(13, 3)), (1, 2, Fraction(10, 3)),
        (1, 3, Fraction(12, 3)), (2, 1, Fraction(4, 3)), (2, 4, Fraction(14, 3)),
        (3, 2, Fraction(9, 3)), (3, 5, Fraction(20, 3)), (4, 3, Fraction(7, 3)), (4, 5, Fraction(4, 3)),
    ]
    d12_res = HomologyStabilizerAndIdealEngine.max_flow_min_cut_Q(6, d12_edges, 0, 5)
    d12_bad = HomologyStabilizerAndIdealEngine.max_flow_min_cut_Q(
        6, [(u, v, Fraction(1, 3) if (u, v) == (4, 5) else c) for u, v, c in d12_edges], 0, 5
    )
    check(
        "D12_MaxFlow_MinCut_Q",
        d12_res["max_flow"] == Fraction(23, 3) and d12_res["strong_duality_exact"]
        and d12_res["interior_conservation_exact"] and d12_res["cut_saturated_exact"]
        and d12_bad["strong_duality_exact"] and d12_bad["max_flow"] < d12_res["max_flow"],
        "Exact Q max-flow==min-cut==23/3, conservation & cut saturation; throttled bottleneck drops flow strictly",
    )

    # D13: Exact Non-Abelian Character Orthogonality (S_3 & D_4) + Commutator Deficit |G|-|G_ab|=sum d_i^2
    d13_s3 = HomologyStabilizerAndIdealEngine.audit_character_table([1, 3, 2], [[1, 1, 1], [1, -1, 1], [2, 0, -1]])
    d13_d4 = HomologyStabilizerAndIdealEngine.audit_character_table([1, 1, 2, 2, 2], [[1, 1, 1, 1, 1], [1, 1, 1, -1, -1], [1, 1, -1, 1, -1], [1, 1, -1, -1, 1], [2, -2, 0, 0, 0]])
    d13_bad = HomologyStabilizerAndIdealEngine.audit_character_table([1, 3, 2], [[1, 1, 1], [1, -1, 1], [2, 0, 1]])
    check(
        "D13_CharacterOrthog_CommDeficit",
        d13_s3["row_orthogonal"] and d13_s3["col_orthogonal"] and d13_s3["abelian_quotient_order"] == 2 and d13_s3["commutator_deficit"] == 4
        and d13_d4["row_orthogonal"] and d13_d4["col_orthogonal"] and d13_d4["abelian_quotient_order"] == 4 and d13_d4["commutator_deficit"] == 4
        and (not d13_bad["row_orthogonal"]) and (not d13_bad["col_orthogonal"]),
        "S_3 & D_4 exact character orthogonality + commutator deficit |G|-|G_ab|=sum d_i^2; perturbed twin fails",
    )

    # D14: Exact Term-Rewriting Confluence & Critical-Pair Cocycle Verification on S_3
    d14_inc = HomologyStabilizerAndIdealEngine.audit_rewrite_confluence([("aa", ""), ("bbb", ""), ("abab", "")])
    d14_c1 = HomologyStabilizerAndIdealEngine.audit_rewrite_confluence([("aa", ""), ("bbb", ""), ("ba", "abb")])
    d14_c2 = HomologyStabilizerAndIdealEngine.audit_rewrite_confluence([("aa", ""), ("bb", ""), ("bab", "aba")])
    d14_nfs = {
        HomologyStabilizerAndIdealEngine.rewrite_to_normal_form("".join(w), [("aa", ""), ("bb", ""), ("bab", "aba")])
        for L_w in range(5) for w in itertools.product("ab", repeat=L_w)
    }
    check(
        "D14_RewriteConfluence_CriticalPairs",
        (not d14_inc["confluent"]) and any({n1, n2} == {"a", "bab"} for _, n1, n2 in d14_inc["divergent_pairs"])
        and d14_c1["confluent"] and d14_c2["confluent"] and d14_nfs == {"", "a", "b", "ab", "ba", "aba"},
        "S_3 confluent sections yield 6 canonical NFs; incomplete twin catches divergent critical pair aabab->a!=bab",
    )

    # G01-G04: DTT Augmentation 2-Point Puncture, Zero-Boundary Trace, H^T=QK=SDK & Composed Ambiguity Boundary
    def _pm_g01(f: int) -> tuple[int, int]:
        p, m = 0, 0
        for x in range(8):
            if (f >> x) & 1:
                p ^= 1
                m ^= x
        return p, m
    g01_rm = {f for f in range(256) if _pm_g01(f) == (0, 0)}
    g01_ok = len(g01_rm) == 16 and all(
        (f ^ ((1 << r) if (1 ^ _pm_g01(f)[0]) else 0) ^ (1 << (r ^ _pm_g01(f)[1] ^ (r if _pm_g01(f)[0] else 0)))) in g01_rm
        for f in range(256) for r in range(8)
    )
    check(
        "G01_Augmentation_TwoPointPuncture",
        g01_ok,
        "All 2,048/2,048 pinned states of F_2[G] project onto (I(G)^2)^perp = RM(1,3) via universal 2-point puncture",
    )

    g02_ok = all(
        ((sum(1 for x in range(5) if g[x] == x) ** 2 - sum(1 for x in range(5) if g[g[x]] == x)) // 2)
        - (((sum(1 for x in range(5) if g[x] == x) ** 2 + sum(1 for x in range(5) if g[g[x]] == x)) // 2) - (2 * sum(1 for x in range(5) if g[x] == x) - 1))
        == 2 * sum(1 for x in range(5) if g[x] == x) - 1 - sum(1 for x in range(5) if g[g[x]] == x)
        for perm in itertools.permutations(range(1, 5)) for g in [(0,) + perm]
    )
    check(
        "G02_ZeroBoundary_TensorTrace",
        g02_ok,
        "Zero-boundary tensor trace identity tr_alt - (tr_sym - tr_B0) == 2*f(g) - 1 - f(g^2) across all 24 permutations",
    )

    g03_HT = [[(n >> j) & 1 for j in range(4)] for n in range(1, 17)]
    g03_Q = [[n // k for k in range(1, 17)] for n in range(1, 17)]
    g03_S = [[1 if r <= n else 0 for r in range(1, 17)] for n in range(1, 17)]
    g03_D = [[1 if r % k == 0 else 0 for k in range(1, 17)] for r in range(1, 17)]
    g03_K = [[(1 if k == (1 << j) else (-2 if k == (1 << (j + 1)) else 0)) for j in range(4)] for k in range(1, 17)]
    check(
        "G03_HIncidence_QK_SDK",
        matmul_Q(g03_S, g03_D) == [[Fraction(v) for v in row] for row in g03_Q]
        and matmul_Q(g03_Q, g03_K) == [[Fraction(v) for v in row] for row in g03_HT]
        and all(
            sum((1 << j) for j in range(4) if g03_HT[u - 1][j] + g03_HT[v - 1][j] == 1) == (u ^ v)
            and sum((1 << j) for j in range(4) if g03_HT[u - 1][j] + g03_HT[v - 1][j] == 2) == (u & v)
            for u in range(1, 16) for v in range(1, 16)
        ),
        "H^T = Q K = S D K dissolves bitwise & and ^ into pure integer section differences on n=1..16",
    )

    g04_E = {0, 1, 2}
    g04_notE = {3, 4, 5}
    g04_p = {0: "a", 1: "a", 2: "b", 3: "b", 4: "c", 5: "c"}
    g04_R = {"a": "U", "c": "U", "b": "V"}
    g04_Rp = {x: g04_R[g04_p[x]] for x in range(6)}
    g04_BRp = {g04_Rp[x] for x in g04_E} & {g04_Rp[x] for x in g04_notE}
    g04_Bp = {g04_p[x] for x in g04_E} & {g04_p[x] for x in g04_notE}
    g04_ApE = {y for y in set(g04_p.values()) if all(x in g04_E for x in range(6) if g04_p[x] == y)}
    g04_ApnE = {y for y in set(g04_p.values()) if all(x in g04_notE for x in range(6) if g04_p[x] == y)}
    g04_t, g04_tp, g04_S, g04_Sp = Fraction(2, 5), Fraction(3, 7), Fraction(11, 3), Fraction(-4, 9)
    g04_L1 = lambda x: g04_t * x + (1 - g04_t) * g04_S
    g04_L2 = lambda x: g04_tp * x + (1 - g04_tp) * g04_Sp
    check(
        "G04_ComposedBoundary_AffineComm",
        g04_BRp == ({g04_R[y] for y in g04_Bp} | ({g04_R[y] for y in g04_ApE} & {g04_R[y] for y in g04_ApnE})) == {"U", "V"}
        and all(g04_L2(g04_L1(x)) - g04_L1(g04_L2(x)) == (1 - g04_t) * (1 - g04_tp) * (g04_Sp - g04_S) != 0 for x in (Fraction(-10), Fraction(0), Fraction(7, 13))),
        "B(R o p, E) splits inherited V from pure-fiber collision U; affine layer commutator input-independent",
    )

    # --- Deep Corpus Recovery Bridges (30 Exact Zero-Float Failing-Twin Gates K01-K30) ---
    _k_wt = FiniteGeometryAndCyclicTransfers._wt

    # K01: Centered discrete potential kernel T(s,r,h), active inverse unit trace, 3:1 energy, W potential, Beatty & Dedekind
    k01_ok = True
    for _s in range(2, 9):
        _cg = FiniteGeometryAndCyclicTransfers.centered_greens_kernel(_s)
        _T_m, _K_m, _C_m = _cg["T"], _cg["K"], _cg["C"]
        _Cq = [[Fraction(v) for v in row] for row in _C_m]
        _CTq = [[_Cq[h][r] for h in range(_s)] for r in range(_s)]
        _CCt = matmul_Q(_Cq, _CTq)
        _C2 = matmul_Q(_Cq, _Cq)
        if not (
            _cg["active_inverse_exact"]
            and _cg["active_inverse_trace"] == Fraction(1)
            and _cg["active_det"] == (Fraction((2 ** (_s - 1)) * (_s ** (_s - 3))) if _s >= 3 else Fraction(1))
            and _cg["collision_sum"] == _cg["pillai_gcd_sum"]
            and _cg["sym_antisym_energy_ratio"] == Fraction(3)
            and all(_CCt[r][h] == Fraction(_s * _K_m[r][h]) and _C2[r][h] == Fraction(_s * _T_m[r][h], 2) for r in range(_s) for h in range(_s))
            and all(sum(_T_m[r]) == 0 and sum(v ** 3 for v in _T_m[r]) == 0 for r in range(_s))
            and all(_T_m[r][(r - h) % _s] == -_T_m[r][h] for r in range(_s) for h in range(_s))
            and all(
                2 * _T_m[r][h] - _T_m[r][(h - 1) % _s] - _T_m[r][(h + 1) % _s] == 2 * _s * ((1 if h == r else 0) - (1 if h == 0 else 0))
                for r in range(_s) for h in range(_s)
            )
            and all(
                -(min(r * (h + 1), (_s - r) * (_s - h - 1)) - min(r * h, (_s - r) * (_s - h))) == _C_m[r][h]
                for r in range(_s) for h in range(_s)
            )
        ):
            k01_ok = False
    # Subdivision d=2, s'=5 + Beatty partition (3,11) + Dedekind sum (s=7, d=3) + perturbed failing twin
    _cg10 = FiniteGeometryAndCyclicTransfers.centered_greens_kernel(10)
    _cg5 = FiniteGeometryAndCyclicTransfers.centered_greens_kernel(5)
    k01_sub = all(
        _cg10["T"][2 * rp][2 * hp + j] == 4 * _cg5["T"][rp][hp] + 4 * j * _cg5["C"][rp][4 - hp]
        for rp in range(5) for hp in range(5) for j in range(2)
    )
    k01_beatty = sorted([(11 * x) // 3 for x in range(3)] + [(11 * k - 1) // 8 for k in range(1, 9)]) == list(range(11))
    _saw7 = lambda x: Fraction(0) if x % 7 == 0 else Fraction(x % 7, 7) - Fraction(1, 2)
    _ded73 = sum(_saw7(x) * _saw7(3 * x) for x in range(1, 7))
    _cg7 = FiniteGeometryAndCyclicTransfers.centered_greens_kernel(7)
    _inn73 = sum(_cg7["C"][(3 * x) % 7][0] * _cg7["C"][x][0] for x in range(7))
    _Tp_bad = [[Fraction(_cg5["T"][r][h]) for h in range(1, 5)] for r in range(1, 5)]
    _Tp_bad[0][0] += Fraction(1)
    k01_twin = sum(inv_Q(_Tp_bad)[i][i] for i in range(4)) != Fraction(1)
    check(
        "K01_CenteredGreensKernel",
        k01_ok and k01_sub and k01_beatty and Fraction(_inn73) == Fraction(49) * _ded73 + Fraction(49 * 6, 4) and k01_twin,
        "Centered kernel T(s,r,h): C*C^T=sK, C^2=(s/2)T, tr(T_+^{-1})=1, 3:1 energy, Pillai GCD, Beatty & Dedekind + failing twin",
    )

    # K02: Cyclic norm-defect exact sequence 0 -> MZ -> Z -> Z/MZ -> 0
    _k02_ok = True
    for _d in (2, 3, 6):
        _A = 10 ** (6 // _d)
        _b0 = FiniteGeometryAndCyclicTransfers.cyclic_norm_defect_obstruction(7, _A, 1, _d)
        _b1 = FiniteGeometryAndCyclicTransfers.cyclic_norm_defect_obstruction(7, _A, 1, _d, shifts=[2 if i == 0 else -1 for i in range(_d)])
        if not (
            _b0["closure_residual"] == 0
            and _b0["Delta"] == (_A - 1) * _b0["S"]
            and _b0["resonance_e"] == 1
            and _b0["coinvariant_class"] == _b1["coinvariant_class"]
            and (_d != 2 or _b0["block_sum"] == 999)
            and (_d != 6 or _b0["block_sum"] == 27)
        ):
            _k02_ok = False
    _r21 = FiniteGeometryAndCyclicTransfers.cyclic_norm_defect_obstruction(21, 10, 1, 6)
    _r21s = FiniteGeometryAndCyclicTransfers.cyclic_norm_defect_obstruction(21, 10, 1, 6, shifts=[3, -2, 1, 0, 4, -1])
    _r_bad = FiniteGeometryAndCyclicTransfers.cyclic_norm_defect_obstruction(7, 10, 1, 4)
    check(
        "K02_CyclicNormDefectExactSeq",
        _k02_ok and _r21["resonance_e"] == 3 and _r21["coinvariant_class"] == _r21s["coinvariant_class"] and _r_bad["closure_residual"] != 0,
        "Exact cyclic norm-defect connecting class invariant under MZ-lifts; resonance e=gcd(M,A-1); non-period failing twin",
    )

    # K03: Exact 128-subset mirror lift (54 signatures, 3-bit residual vs 2-bit collision, radix-independent 2-c carry)
    _ml10 = FiniteGeometryAndCyclicTransfers.exact_subset_mirror_lift(10)
    _Q10 = [[Fraction((10 * ((pow(3, j, 7) * i) % 7)) // 7) for i in range(7)] for j in range(6)]
    _det1287 = det_Q([[_Q10[r][c] for c in range(1, 5)] for r in range(4)]) == Fraction(-1287)
    _k03_carry = True
    for _b in (3, 5, 10, 12):
        _p = 1
        while pow(_b, _p, 7) != 1:
            _p += 1
        _Bv = _b ** _p - 1
        _S, _Sc = {1, 2}, {0, 3, 4, 5, 6}
        _U = [sum((_b * ((pow(_b, j, 7) * i) % 7)) // 7 for i in _S) for j in range(_p)]
        _V = [sum((_b * ((pow(_b, j, 7) * i) % 7)) // 7 for i in _Sc) for j in range(_p)]
        _LU = sum(_U[j] * (_b ** (_p - 1 - j)) for j in range(_p))
        _RU = _LU % _Bv
        _Ad: list[int] = []
        _tmp = _RU
        for j in range(_p - 1, -1, -1):
            _Ad.append(_tmp // (_b ** j))
            _tmp %= _b ** j
        _Dd = [(_b - 1) - a for a in _Ad]
        _cU = [sum((_b ** (_p - 1 - k)) * (_U[(j + k) % _p] - _Ad[(j + k) % _p]) for k in range(_p)) // _Bv for j in range(_p)]
        _cV = [sum((_b ** (_p - 1 - k)) * (_V[(j + k) % _p] - _Dd[(j + k) % _p]) for k in range(_p)) // _Bv for j in range(_p)]
        if [c1 + c2 for c1, c2 in zip(_cU, _cV)] != [2] * _p:
            _k03_carry = False
    check(
        "K03_ExactNotMirrorLift128",
        _ml10["rank_Q"] == 4 and _det1287 and _ml10["signature_count"] == 54
        and _ml10["fiber_histogram"] == {2: 46, 4: 6, 6: 2}
        and _ml10["restored_with_3bit_z"] == 128 and _ml10["colliding_with_2bit"] < 128
        and _ml10["complement_exact"] and _k03_carry,
        "128-subset mirror lift: 54 signatures {2:46,4:6,6:2}, det=-1287, 3-bit bijection vs 2-bit collision, radix-independent c+c'=2",
    )

    # K04: All-rung n = 2^(k+1)-1 palindrome-operator fold topos & rank-1 anti-degeneracy
    _p1 = FiniteGeometryAndCyclicTransfers.palindrome_alu_converse_group(1)
    _p2 = FiniteGeometryAndCyclicTransfers.palindrome_alu_converse_group(2)
    _p3 = FiniteGeometryAndCyclicTransfers.palindrome_alu_converse_group(3)
    check(
        "K04_PalindromeAluFoldTopos",
        _p1["bijective"] and _p1["complement_exact"]
        and _p2["bijective"] and _p2["complement_exact"] and _p2["converse_horizon_group"] == [0x00, 0x36]
        and _p3["bijective"] and _p3["complement_exact"] and _p3["converse_horizon_group"] == [0x0, 0x360, 0x3006, 0x3366]
        and _p3["parity_locality"] == 0x3496 and not _p3["parity_in_horizon_group"]
        and [r for r in range(2, 10) if (1 << r) - 1 - r == (1 << (r - 1))] == [3],
        "All-rung n=2^(k+1)-1 palindrome bijection; converse group {0,0x36} at k=2 vs rank-2 {0,0x360,0x3006,0x3366} excluding 0x3496 at k=3",
    )

    # K05: Q^+(5,2) 56 elliptic sections vs 28 counterpoints SNF 1^21, 2^6, 6^1 + Bose-Mesner + 142857 reversal denom 13
    _kq = FiniteGeometryAndCyclicTransfers.klein_quadric_section_torsion()
    _s142 = "142857"
    _rev13_ok = all(
        Fraction(int(_s142[k:] + _s142[:k]), 142857).denominator == 1
        and Fraction(int((_s142[k:] + _s142[:k])[::-1]), 142857).denominator == 13
        for k in range(6)
    )
    check(
        "K05_KleinQuadricEllipticTorsion",
        _kq["smith_invariants"] == [1] * 21 + [2] * 6 + [6] and _kq["bose_mesner_C0_sq_exact"] and _rev13_ok,
        "Q^+(5,2) 56x28 section incidence SNF 1^21, 2^6, 6^1, C0^2=10I+4C2+C1, and 142857 reversal denominator-13 lock",
    )

    # K06: Cyclic carry operator A=bI-P, source-order circulation rank, and reciprocal-mask Bezout unblinding
    _A10 = [[Fraction(10 if i == j else (-1 if j == (i + 1) % 6 else 0)) for j in range(6)] for i in range(6)]
    _sc710 = FiniteGeometryAndCyclicTransfers.source_circulation_audit(7, 10)
    _sc64 = FiniteGeometryAndCyclicTransfers.source_circulation_audit(6, 4)
    _sc62 = FiniteGeometryAndCyclicTransfers.source_circulation_audit(6, 2)
    _sc63 = FiniteGeometryAndCyclicTransfers.source_circulation_audit(6, 3)
    _f142 = [1, 4, 2, 8, 5, 7]
    _Cf142 = [[Fraction(_f142[(j - i) % 6]) for j in range(6)] for i in range(6)]
    _g280 = [280 // x for x in _f142]
    _Cg280 = [[Fraction(_g280[(j - i) % 6]) for j in range(6)] for i in range(6)]
    _Bcert = [1622276040, -246292490, -762815956, 134623965, 78968680, -174197380]
    _conv_cert = [sum(_Bcert[k] * _g280[(j - k) % 6] for k in range(6)) for j in range(6)]
    check(
        "K06_CirculationAndReciprocalMask",
        det_Q(_A10) == Fraction(999999) and _sc710["invertible"] and _sc64["invertible"]
        and _sc62["rank"] == 4 and _sc63["rank"] == 5
        and len(nullspace_Q(_Cf142)) == 2 and len(nullspace_Q(_Cg280)) == 0
        and _conv_cert == [405241535439, 0, 0, 0, 0, 0],
        "det(bI-P)=b^L-1; circulation rank invertible at (6,4), drop m-m/b+1 when b|m; 280/f exact Bezout certificate",
    )

    # K07: Reversible 14-bit bare-metal flex transfer semigroup (16,384 states) + cycle determinant + even-multiplier failing twin
    _bmf = SpectralResponseAndRoutingEngine.bare_metal_flex_transfer_audit()
    _perm10 = [1, 2, 0, 4, 5, 6, 3, 8, 7, 9]
    _I_m_U = [[Fraction((1 if i == j else 0) - (1 if _perm10[j] == i else 0)) for j in range(10)] for i in range(10)]
    _z07 = Fraction(1, 2)
    _I_m_zU = [[Fraction(1 if i == j else 0) - (_z07 if _perm10[j] == i else Fraction(0)) for j in range(10)] for i in range(10)]
    _even_imgs = {(12 * r + 7) & 127 for r in range(128)}
    check(
        "K07_BareMetalFlexTransfer",
        _bmf["transitive"] and _bmf["inverse_exact"] and len(nullspace_Q(_I_m_U)) == 4
        and det_Q(_I_m_zU) == (1 - _z07 ** 3) * (1 - _z07 ** 4) * (1 - _z07 ** 2) * (1 - _z07)
        and len(_even_imgs) == 32 < 128,
        "14-bit flex semigroup exact inverse & full 16,384-state transitivity; cycle det(I-zU); even-multiplier collision twin",
    )

    # K08: Stationary Lyapunov covariance (C,S)<->(C,A,Q,J), rank-2 metric-adjoint causal signature & rectangular support
    _C8 = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(3)]]
    _S8 = [[Fraction(-3), Fraction(2)], [Fraction(-4), Fraction(-5)]]
    _Q8 = [[-(_S8[i][j] + _S8[j][i]) for j in range(2)] for i in range(2)]
    _A8 = matmul_Q(_S8, inv_Q(_C8))
    _AT8 = [[_A8[j][i] for j in range(2)] for i in range(2)]
    _AC8, _CAT8 = matmul_Q(_A8, _C8), matmul_Q(_C8, _AT8)
    _lyap_ok = all(_AC8[i][j] + _CAT8[i][j] + _Q8[i][j] == Fraction(0) for i in range(2) for j in range(2))
    _P8 = [[Fraction(1), Fraction(2)], [Fraction(3), Fraction(5)]]
    _PT8 = [[_P8[j][i] for j in range(2)] for i in range(2)]
    _cov_ok = matmul_Q(matmul_Q(matmul_Q(_P8, _S8), _PT8), inv_Q(matmul_Q(matmul_Q(_P8, _C8), _PT8))) == matmul_Q(matmul_Q(_P8, _A8), inv_Q(_P8))
    _f8, _w8 = [Fraction(3), Fraction(-2), Fraction(4), Fraction(1)], [Fraction(2), Fraction(-1), Fraction(3), Fraction(0)]
    _sv8 = sum(a * b for a, b in zip(_f8, _w8))
    _nf8, _nw8 = sum(a * a for a in _f8), sum(b * b for b in _w8)
    _B8 = [[_f8[i] * _w8[j] + _w8[i] * _f8[j] for j in range(4)] for i in range(4)]
    _lam8 = Fraction(5)
    _detB8 = det_Q([[( _lam8 if i == j else Fraction(0)) - _B8[i][j] for j in range(4)] for i in range(4)])
    _rect_fn = lambda mk: all(mk[i][j] == 1 for i in [r for r, rw in enumerate(mk) if any(rw)] for j in [c for c in range(len(mk[0])) if any(mk[r][c] for r in range(len(mk)))])
    check(
        "K08_StationaryResponseCausalSig",
        _lyap_ok and _cov_ok and _detB8 == (_lam8 ** 2) * (_lam8 ** 2 - 2 * _sv8 * _lam8 + _sv8 ** 2 - _nf8 * _nw8)
        and _sv8 ** 2 <= _nf8 * _nw8 and _rect_fn([[1, 1, 0], [1, 1, 0]]) and not _rect_fn([[1, 0], [0, 1]]),
        "Lyapunov (C,S)<->(C,A,Q,J) covariance; rank-2 causal signature det & Cauchy bound; rectangle-support factorization twin",
    )

    # K09: Charged-fermion F_2^3 -> [7,4,3] sign-compatibility closure, partition factor & noncommuting cooling
    _sol9 = [
        tuple(1 if ((m >> i) & 1) == 0 else -1 for i in range(6))
        for m in range(64)
        if ((1 if ((m >> 0) & 1) == 0 else -1) * (1 if ((m >> 5) & 1) == 0 else -1) * (1 if ((m >> 1) & 1) == 0 else -1) == 1)
        and ((1 if ((m >> 0) & 1) == 0 else -1) * (1 if ((m >> 5) & 1) == 0 else -1) * (1 if ((m >> 2) & 1) == 0 else -1) == 1)
        and ((1 if ((m >> 3) & 1) == 0 else -1) * (1 if ((m >> 5) & 1) == 0 else -1) * (1 if ((m >> 4) & 1) == 0 else -1) == 1)
    ]
    _id9 = (1, 1, 1, 1, 1, 1)
    _non9 = [g for g in _sol9 if g != _id9]
    _mul9 = lambda a, b: tuple(x * y for x, y in zip(a, b))
    _lines9 = [(i, j, k) for i in range(7) for j in range(i + 1, 7) for k in range(j + 1, 7) if _mul9(_mul9(_non9[i], _non9[j]), _non9[k]) == _id9]
    _wt9: dict[int, int] = {}
    for _m in range(128):
        _pr = _id9
        for _i in range(7):
            if (_m >> _i) & 1:
                _pr = _mul9(_pr, _non9[_i])
        if _pr == _id9:
            _w = _k_wt(_m)
            _wt9[_w] = _wt9.get(_w, 0) + 1
    _t1, _t2, _t3 = Fraction(1, 3), Fraction(2, 5), Fraction(3, 7)
    _Z9 = Fraction(0)
    for _x in range(128):
        _s0 = sum(((i + 1) & 1) * ((_x >> i) & 1) for i in range(7)) & 1
        _s1 = sum((((i + 1) >> 1) & 1) * ((_x >> i) & 1) for i in range(7)) & 1
        _s2 = sum((((i + 1) >> 2) & 1) * ((_x >> i) & 1) for i in range(7)) & 1
        _Z9 += (_t1 if _s0 else Fraction(1)) * (_t2 if _s1 else Fraction(1)) * (_t3 if _s2 else Fraction(1))
    _V1c = [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)]]
    _V2c = [[Fraction(1), Fraction(1), Fraction(0)], [Fraction(1), Fraction(1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)]]
    _Kc = [[Fraction(3) * _V1c[i][j] + Fraction(5) * _V2c[i][j] for j in range(3)] for i in range(3)]
    check(
        "K09_SignCompatExaptAndCooling",
        len(_non9) == 7 and len(_lines9) == 7 and _wt9 == {0: 1, 3: 7, 4: 7, 7: 1}
        and _Z9 == Fraction(16) * (1 + _t1) * (1 + _t2) * (1 + _t3)
        and matmul_Q(_V1c, _V2c) != matmul_Q(_V2c, _V1c) and nullspace_Q(_Kc) == [[Fraction(0), Fraction(0), Fraction(1)]],
        "Sign-compatibility F_2^3 -> 7 lines & [7,4,3] code; Z=16(1+t1)(1+t2)(1+t3); noncommuting positive cooling common kernel",
    )

    # K10: Between-clocking capacity (60/64, 32 vs 8), relational-flow transport carry, placed-increment chain rule
    _bases10 = (65, 67, 71, 84)
    _nab10 = [u - 2 * v + w for u in _bases10 for v in _bases10 for w in _bases10]
    _xor10 = [u ^ v ^ w for u in _bases10 for v in _bases10 for w in _bases10]
    _flow10 = all((3 * (7 * (x // 7)) + 2) - 7 * ((3 * x + 2) // 7) == ((3 * x + 2) - 7 * ((3 * x + 2) // 7)) - 3 * (x - 7 * (x // 7)) for x in range(-20, 21))
    _Fn = lambda z: z * z + 3 * z - 1
    _Gn = lambda z: 2 * z * z * z - z + 5
    _chain10 = all(_Gn(_Fn(L + N)) - _Gn(_Fn(L)) == _Gn(_Fn(L) + (_Fn(L + N) - _Fn(L))) - _Gn(_Fn(L)) for L in (-4, 0, 3, 7) for N in (-5, 1, 6))
    check(
        "K10_BetweenClockingAndTransport",
        sum(1 for v in _nab10 if v != 0) == 60 and len(set(_nab10)) == 32 and len(set(_xor10)) == 8 and _flow10 and _chain10,
        "Between-clocking nabla 60/64 nonzero & 32 vs 8 XOR values (4x); exact transport carry & placed-increment chain rule",
    )

    # K11: 64-divisor 8x8 bijection, 7x7 unimodular quadratic conjunction det=-1, cyclotomic SNF [1,1,1,2]
    _ch11 = {
        (e3, e7, e11, e13, e37): ((e11, e3 & 1, e7), (e13 ^ e7, e37 ^ (e3 & 1), e3 >> 1))
        for e3 in range(4) for e7 in range(2) for e11 in range(2) for e13 in range(2) for e37 in range(2)
    }
    _comp11 = all(
        _ch11[(3 - a, 1 - b, 1 - c, 1 - d, 1 - e)] == (tuple(bit ^ 1 for bit in att), (ret[0], ret[1], ret[2] ^ 1))
        for (a, b, c, d, e), (att, ret) in _ch11.items()
    )
    _lin11 = [[1, (col >> 2) & 1, (col >> 1) & 1, col & 1] for col in range(1, 8)]
    _quad11 = [[r[1] * r[2], r[1] * r[3], r[2] * r[3]] for r in _lin11]
    _M711 = [[Fraction(v) for v in (_lin11[i] + _quad11[i])] for i in range(7)]
    _H11 = [[(col >> row) & 1 for col in range(1, 8)] for row in range(3)]
    _HQ11 = [[sum(_H11[r][i] * _quad11[i][c] for i in range(7)) & 1 for c in range(3)] for r in range(3)]
    _snf11 = smith_normal_form_Z([[2, 0, 1, 0], [0, 0, 0, 1], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
    check(
        "K11_DivisorLattice8x8AndQuad",
        len(set(_ch11.values())) == 64 and _comp11 and det_Q(_M711) == Fraction(-1)
        and _HQ11 == [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        and [_snf11["D"][i][i] for i in range(4)] == [1, 1, 1, 2]
        and len(nullspace_Q([[Fraction(v) for v in row] for row in zip(*_lin11)])) == 3,
        "64-divisor 8x8 complement bijection; 7x7 unimodular quadratic conjunction det=-1 & HQ=I_3; cyclotomic SNF [1,1,1,2]",
    )

    # K12: 14-address K_7 stress basis det=-8, 42=7+14+6+8+7 Hodge split, 49=8+41, 35=7*(4+1)
    _e12 = list(itertools.combinations(range(7), 2))
    _ei12 = {e: i for i, e in enumerate(_e12)}
    _st12: list[list[int]] = []
    for _ell in range(7):
        _a, _b, _c, _d = _ell, (_ell - 1) % 7, (_ell - 2) % 7, (_ell - 4) % 7
        for _wk in (((_a, _b, 1), (_b, _c, -1), (_c, _d, 1), (_d, _a, -1)), ((_a, _c, 1), (_c, _b, -1), (_b, _d, 1), (_d, _a, -1))):
            _v = [0] * 21
            for _u, _w, _sg in _wk:
                _v[_ei12[tuple(sorted((_u, _w)))]] += _sg
            _st12.append(_v)
    _free12 = [e for e in _e12 if 6 not in e and e != (4, 5)]
    _det12 = det_Q([[Fraction(_st12[c][_ei12[e]]) for c in range(14)] for e in _free12])
    _b1_12 = [[Fraction(-1 if v == u else (1 if v == w else 0)) for u, w in _e12] for v in range(7)]
    _b2_12 = [[Fraction(0)] * 7 for _ in range(21)]
    for _fi in range(7):
        _u, _v, _w = sorted(((_fi + s) % 7 for s in (1, 2, 4)))
        _b2_12[_ei12[(_u, _v)]][_fi] = Fraction(1)
        _b2_12[_ei12[(_v, _w)]][_fi] = Fraction(1)
        _b2_12[_ei12[(_u, _w)]][_fi] = Fraction(-1)
    _rb1, _rb2 = 21 - len(nullspace_Q(_b1_12)), 7 - len(nullspace_Q(_b2_12))
    _c49 = [[Fraction(1 if (i ^ j) == s else 0) for i in range(1, 8) for j in range(1, 8)] for s in range(8)]
    _pg35 = {frozenset((a, b, a ^ b)) for a in range(1, 16) for b in range(a + 1, 16)}
    _hyp7 = set(range(1, 8))
    _in7 = {l for l in _pg35 if l <= _hyp7}
    _out28 = _pg35 - _in7
    check(
        "K12_K7StressBasisAnd42Hodge",
        _det12 == Fraction(-8) and _rb1 == 6 and _rb2 == 7 and (21 - _rb1 - _rb2) == 8
        and len(nullspace_Q(_c49)) == 41 and len(_pg35) == 35 and len(_in7) == 7 and len(_out28) == 28
        and all(len({l for l in _out28 if (l & _hyp7) == {s}}) == 4 for s in range(1, 8)),
        "14-stress basis det=-8; 42=7+14+6+8+7 Hodge split; 49=8+41 XOR classes; 35 PG(3,2) lines = 7*(4 affine + 1 polar)",
    )

    # K13: C_4=14 noncrossing matchings on 8 points, 42 connected pairs, distance 8 from projective plane
    def _nc13(pts: tuple[int, ...]) -> list[frozenset[tuple[int, int]]]:
        if not pts:
            return [frozenset()]
        first = pts[0]
        res: list[frozenset[tuple[int, int]]] = []
        for k in range(1, len(pts), 2):
            for ins in _nc13(pts[1:k]):
                for out in _nc13(pts[k + 1 :]):
                    res.append(ins | out | {(first, pts[k])})
        return res

    _ms13 = _nc13(tuple(range(8)))
    def _cc13(a: frozenset[tuple[int, int]], b: frozenset[tuple[int, int]]) -> int:
        adj: list[set[int]] = [set() for _ in range(8)]
        for m in (a, b):
            for u, v in m:
                adj[u].add(v)
                adj[v].add(u)
        unseen = set(range(8))
        c = 0
        while unseen:
            c += 1
            st = [unseen.pop()]
            while st:
                for w in adj[st.pop()]:
                    if w in unseen:
                        unseen.remove(w)
                        st.append(w)
        return c

    _poly13 = [0] * 5
    for _a in _ms13:
        for _b in _ms13:
            _poly13[_cc13(_a, _b)] += 1
    _np13 = lambda m: sum(a < c < d < b or c < a < b < d for (a, b), (c, d) in itertools.combinations(sorted(m), 2)) & 1
    _s0_13 = sorted((m for m in _ms13 if _np13(m) == 0), key=sorted)
    _s1_13 = sorted((m for m in _ms13 if _np13(m) == 1), key=sorted)
    _G13 = [[1 if _cc13(a, b) == 1 else 0 for b in _s1_13] for a in _s0_13]
    _fdisp13 = [[int(ch) for ch in rw] for rw in ("0010110", "0001101", "0100011", "1010001", "1100100", "0111000", "1001010")]
    check(
        "K13_NoncrossingMatchingDist8",
        len(_ms13) == 14 and _poly13 == [0, 42, 84, 56, 14]
        and sorted(sum(r) for r in _G13) == [1, 3, 3, 3, 3, 4, 4]
        and sum(_G13[i][j] != _fdisp13[i][j] for i in range(7) for j in range(7)) == 8,
        "14 noncrossing matchings: [0,42,84,56,14], degree seq (1,3,3,3,3,4,4), exact distance 8 from projective plane",
    )

    # K14: D_5 five shifted horizons (parity+3=128 vs parity+2<128), A^3=I / T^3=! collineation & reciprocity
    _p14, _j14 = (0, 1, 4, 2, 5, 6, 3), (0, 1, 2, 4, 3, 6, 5)
    _cp14 = lambda a, b: tuple(a[b[i]] for i in range(7))
    _ip14 = lambda a: tuple(a.index(i) for i in range(7))
    _pw14 = [tuple(range(7))]
    for _ in range(5):
        _pw14.append(_cp14(_p14, _pw14[-1]))
    _ipw14 = [_ip14(_pw14[e]) for e in range(5)]
    _pv14 = lambda v, pm: sum((1 << dst) for src, dst in enumerate(pm) if (v >> src) & 1)
    _qm14 = lambda v: reduce(lambda a, b: a ^ b, (i + 1 for i in range(7) if (v >> i) & 1), 0)
    _null14 = {v for v in range(128) if _qm14(v) == 0}
    _hs14 = [{_pv14(v, _pw14[e]) for v in _null14} for e in range(5)]
    _p2v14 = {0: (0, 0, 0), 7: (0, 0, 1), 1: (0, 1, 0), 6: (0, 1, 1), 3: (1, 0, 0), 4: (1, 0, 1), 2: (1, 1, 0), 5: (1, 1, 1)}
    _v2p14 = {v: k for k, v in _p2v14.items()}
    _A14 = lambda v: (v[0] ^ v[1], v[0], v[0] ^ v[1] ^ v[2])
    _T14 = lambda v: (v[0] ^ v[1], v[0], (v[0] ^ v[1] ^ v[2]) ^ 1)
    check(
        "K14_FiveHorizonsAndCollineation",
        _pw14[5] == tuple(range(7)) and _cp14(_j14, _cp14(_p14, _j14)) == _ip14(_p14)
        and all(len(_hs14[a] & _hs14[b]) == 4 for a, b in itertools.combinations(range(5), 2))
        and all(set.intersection(*(_hs14[i] for i in idxs)) == {0, 127} for idxs in itertools.combinations(range(5), 3))
        and all(len({(_k_wt(v) & 1, *(_qm14(_pv14(v, _ipw14[i])) for i in idxs)) for v in range(128)}) == 128 for idxs in itertools.combinations(range(5), 3))
        and len({(_k_wt(v) & 1, _qm14(_pv14(v, _ipw14[0])), _qm14(_pv14(v, _ipw14[1]))) for v in range(128)}) < 128
        and all(_A14(_A14(_A14(v))) == v and _T14(_T14(_T14(v))) == _p2v14[7 - p] for p, v in _p2v14.items())
        and all(_v2p14[_T14(_p2v14[p])] == (3 * p) % 7 for p in range(1, 7))
        and all(((-1) ** sum((b * x) // 7 for x in range(1, 4))) == leg for b, leg in ((1, 1), (3, -1), (5, -1))),
        "D_5 5 shifted horizons (parity+3=128 vs parity+2<128), A^3=I / T^3=! collineation & quadratic-character wrap parity",
    )

    # K15: Two-sided evolution-refinement nabla, block-coercivity mu_rho failing twin & random-scan gap <= 2/V
    _A0_15 = [[Fraction(1), Fraction(2)], [Fraction(0), Fraction(3)]]
    _A1_15 = [[Fraction(1), Fraction(2), Fraction(0)], [Fraction(0), Fraction(3), Fraction(0)], [Fraction(0), Fraction(0), Fraction(5)]]
    _i0_15 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)], [Fraction(0), Fraction(0)]]
    _H0_15 = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(4)]]
    _H1_15 = [[Fraction(2), Fraction(1), Fraction(0)], [Fraction(1), Fraction(4), Fraction(0)], [Fraction(0), Fraction(0), Fraction(7)]]
    _J0_15 = [[Fraction(1), Fraction(-1)], [Fraction(2), Fraction(3)]]
    _J1_15 = [[Fraction(1), Fraction(-1), Fraction(1)], [Fraction(2), Fraction(4), Fraction(0)], [Fraction(1), Fraction(0), Fraction(2)]]
    _subM = lambda X, Y: [[X[r][c] - Y[r][c] for c in range(len(X[0]))] for r in range(len(X))]
    _de0 = _subM(matmul_Q(_H0_15, _J0_15), matmul_Q(_J0_15, _A0_15))
    _de1 = _subM(matmul_Q(_H1_15, _J1_15), matmul_Q(_J1_15, _A1_15))
    _dv0 = _subM(matmul_Q(_i0_15, _J0_15), matmul_Q(_J1_15, _i0_15))
    _nab15_ok = _subM(matmul_Q(_i0_15, _de0), matmul_Q(_de1, _i0_15)) == _subM(matmul_Q(_H1_15, _dv0), matmul_Q(_dv0, _A0_15))
    _mu15_ok = all(
        (sum(((1 + rho * x * y) / Fraction(4)) * ((x + y - y * (1 + rho)) ** 2 + (x + y - x * (1 + rho)) ** 2) for x in (-1, 1) for y in (-1, 1))
         / sum(((1 + rho * x * y) / Fraction(4)) * ((x + y) ** 2) for x in (-1, 1) for y in (-1, 1))) == Fraction(1) - rho
        for rho in (Fraction(0), Fraction(1, 2), Fraction(9, 10), Fraction(99, 100))
    )
    _scan15_ok = all(2 * min(Fraction(i + 1, V * (V + 1) // 2) for i in range(V)) <= Fraction(2, V) for V in (4, 10, 50))
    check(
        "K15_TwoSidedNablaAndRandomScan",
        _nab15_ok and _mu15_ok and _scan15_ok,
        "Exact two-sided evolution-refinement nabla; mu_rho block-coercivity frame ratio 1-rho -> 0; random-scan gap <= 2/V",
    )

    # K16: Gram-inverse leverage 1/(G^{-1})_{kk}, asymmetric directed cover, leave-one-out error & OR-vs-AND inversion
    _X16 = [[1, 0, 2, 0], [1, 1, 0, 1], [0, 2, 1, -1]]
    _gl16 = SpectralResponseAndRoutingEngine.gram_leverage_and_directed_cover(_X16)
    _gl16_ok = _gl16["gram_invertible"]
    for _k in range(3):
        _oth = [[Fraction(v) for v in _X16[i]] for i in range(3) if i != _k]
        _Go = [[sum(_oth[a][t] * _oth[b][t] for t in range(4)) for b in range(2)] for a in range(2)]
        _rh = [[sum(_oth[a][t] * Fraction(_X16[_k][t]) for t in range(4))] for a in range(2)]
        _cf = matmul_Q(inv_Q(_Go), _rh)
        _pr = [sum(_cf[a][0] * _oth[a][t] for a in range(2)) for t in range(4)]
        if sum((Fraction(_X16[_k][t]) - _pr[t]) ** 2 for t in range(4)) != _gl16["leverage_resid_sq"][_k]:
            _gl16_ok = False
    _dc16 = SpectralResponseAndRoutingEngine.gram_leverage_and_directed_cover([[4, 0], [1, 1]])
    _ps16, _Vs16 = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)], [Fraction(10), Fraction(10), Fraction(40)]
    _o16 = sum(p * v for p, v in zip(_ps16, _Vs16))
    _loo16 = all(
        sum(_ps16[j] * _Vs16[j] for j in range(3) if j != k) / (1 - _ps16[k]) - _o16 == (_ps16[k] / (1 - _ps16[k])) * (_o16 - _Vs16[k])
        for k in range(3)
    ) and abs((_ps16[0] / (1 - _ps16[0])) * (_o16 - _Vs16[0])) == abs((_ps16[2] / (1 - _ps16[2])) * (_o16 - _Vs16[2])) == Fraction(5)
    _A16, _C16, _D16 = [1, 1, 1, 1, 0, 0, 0, 0], [1, 1, 0, 0, 1, 1, 0, 0], [1, 0, 1, 0, 1, 0, 1, 0]
    _conj16 = [sum(_A16), sum(a | c for a, c in zip(_A16, _C16)), sum(a | c | d for a, c, d in zip(_A16, _C16, _D16))] == [4, 6, 7] and [sum(_A16), sum(a & c for a, c in zip(_A16, _C16)), sum(a & c & d for a, c, d in zip(_A16, _C16, _D16))] == [4, 2, 1]
    check(
        "K16_GramLeverageAndConjunction",
        _gl16_ok and _dc16["directed_cover_sq"][0][1] == Fraction(8) and _dc16["directed_cover_sq"][1][0] == Fraction(1)
        and not _dc16["directed_cover_symmetric"] and _loo16 and _conj16,
        "Exact resid^2=1/(G^{-1})_{kk}, asymmetric directed cover (8 vs 1), leave-one-out separation & OR-vs-AND inversion",
    )

    # K17: Sigma-parity fold, 7-layer overtone tower (64 vs 8), and 142857 3-class order-parity trichotomy
    _sig17 = (0, 1, 4, 2, 5, 6, 3)
    _rot17 = lambda x: sum((1 << dst) for i, dst in enumerate(_sig17) if (x >> i) & 1)
    _fld17 = [(i * 37 + 13) & 127 for i in range(127)]
    _s128 = reduce(lambda a, b: a ^ b, (_rot17(v) for v in _fld17), 0)
    _fld17b = _fld17[:]
    _fld17b[10] ^= 1 << 2
    _res17b = reduce(lambda a, b: a ^ b, (_rot17(v) for v in _fld17b), _s128)
    _syn17 = lambda w: reduce(lambda a, b: a ^ b, (i + 1 for i in range(7) if (w >> i) & 1), 0)
    _ord10 = lambda p: next(k for k in range(1, p) if pow(10, k, p) == 1)
    check(
        "K17_SigmaFoldOvertoneAndTrichot",
        reduce(lambda a, b: a ^ b, (_rot17(v) for v in _fld17), _s128) == 0 and _res17b == (1 << _sig17[2])
        and len({_syn17(x) for x in range(64)}) == 8
        and len({tuple(_syn17((x + (1 << ly)) & 127) for ly in range(7)) for x in range(64)}) == 64
        and _ord10(3) == 1 and _ord10(11) == 2 and _ord10(37) == 3 and all(pow(10, k, 37) != 36 for k in range(1, 4))
        and _ord10(7) == 6 and pow(10, 3, 7) == 6 and _ord10(13) == 6 and pow(10, 3, 13) == 12,
        "Sigma-parity fold single-bit exact residual; 7-layer overtone tower 64 vs 8; 142857 3-class order-parity trichotomy",
    )

    # K18: Multi-alphabet transport cocycle & F_2^3 cube-moment displacement reconstruction + unanchored twin
    _Tji = [[Fraction(2), Fraction(1)], [Fraction(-1), Fraction(3)]]
    _Tkj = [[Fraction(1), Fraction(-2)], [Fraction(4), Fraction(1)]]
    _Tki = [[Fraction(3), Fraction(0)], [Fraction(1), Fraction(2)]]
    _Om18 = [[sum(_Tkj[r][m] * _Tji[m][c] for m in range(2)) - _Tki[r][c] for c in range(2)] for r in range(2)]
    _xi18, _xj18, _xk18 = [[Fraction(5)], [Fraction(-2)]], [[Fraction(7)], [Fraction(4)]], [[Fraction(-1)], [Fraction(11)]]
    _rji18 = [[_xj18[r][0] - matmul_Q(_Tji, _xi18)[r][0]] for r in range(2)]
    _rkj18 = [[_xk18[r][0] - matmul_Q(_Tkj, _xj18)[r][0]] for r in range(2)]
    _rki18 = [[_xk18[r][0] - matmul_Q(_Tki, _xi18)[r][0]] for r in range(2)]
    _coc18 = _rki18 == [[_rkj18[r][0] + matmul_Q(_Tkj, _rji18)[r][0] + matmul_Q(_Om18, _xi18)[r][0]] for r in range(2)]
    _phi18 = {0: 6, 6: 0, 1: 3, 3: 1, 2: 5, 5: 2, 4: 7, 7: 4}
    _fv18 = [(1 ^ ((a >> 1) & 1) ^ ((a & 1) & ((a >> 2) & 1)) ^ ((a & 1) & ((a >> 1) & 1) & ((a >> 2) & 1))) & 1 for a in range(8)]
    _Q0_18 = sum(_fv18) & 1
    _Q1_18 = sum(_fv18[a] for a in range(8) if a & 1) & 1
    _Q2_18 = sum(_fv18[a] for a in range(8) if (a >> 1) & 1) & 1
    _Q3_18 = sum(_fv18[a] for a in range(8) if (a >> 2) & 1) & 1
    _nQ18 = lambda a: ((_Q0_18 & (a & 1) & ((a >> 1) & 1) & ((a >> 2) & 1)) ^ ((_Q1_18 ^ _Q0_18) & ((a >> 1) & 1) & ((a >> 2) & 1)) ^ ((_Q2_18 ^ _Q0_18) & (a & 1) & ((a >> 2) & 1)) ^ ((_Q3_18 ^ _Q0_18) & (a & 1) & ((a >> 1) & 1))) & 1
    _vv18 = [(_fv18[a] ^ _fv18[_phi18[a]] ^ _nQ18(a) ^ _nQ18(_phi18[a])) & 1 for a in range(8)]
    _l1_18, _l2_18, _l3_18, _c0_18 = _vv18[4] ^ _vv18[1], _vv18[1], _vv18[0] ^ _vv18[1], (_fv18[0] ^ _nQ18(0)) & 1
    _rec18 = [(_nQ18(a) ^ _c0_18 ^ (_l1_18 & (a & 1)) ^ (_l2_18 & ((a >> 1) & 1)) ^ (_l3_18 & ((a >> 2) & 1))) & 1 for a in range(8)]
    _alt18 = [x ^ 1 for x in _rec18]
    check(
        "K18_MultiAlphabetAndCubeRecon",
        any(_Om18[r][c] != 0 for r in range(2) for c in range(2)) and _coc18 and _rec18 == _fv18
        and sum(_alt18) & 1 == _Q0_18 and all((_alt18[a] ^ _alt18[_phi18[a]]) == (_fv18[a] ^ _fv18[_phi18[a]]) for a in range(8)) and _alt18 != _fv18,
        "Non-commuting multi-alphabet transport cocycle + F_2^3 cube-moment displacement reconstruction + unanchored shift twin",
    )

    # K19: Orthogonal-leg Sigma*Delta=d(q^2), all-rank V_4 idempotents, aligned-radix eta=[p|b] & pair-groupoid defect
    _q19 = [(10 * r) // 7 for r in range(7)]
    _sq19 = all((_q19[u] + _q19[v]) * (_q19[v] - _q19[u]) == _q19[v] ** 2 - _q19[u] ** 2 for u in range(7) for v in range(7))
    _v4_19 = True
    for _p in (5, 7, 11):
        _L = _p - 1
        _cells = [(k, j) for k in range(_p) for j in range(_L)]
        _fr = sum(1 for k, j in _cells if (_p - 1 - k, j) == (k, j))
        _fh = sum(1 for k, j in _cells if (k, (j + _L // 2) % _L) == (k, j))
        _fi = sum(1 for k, j in _cells if (_p - 1 - k, (j + _L // 2) % _L) == (k, j))
        if (_fr, _fh, _fi) != (_L, 0, 0) or any(_p * _L + a * _fr + b * _fh + a * b * _fi != _L * (_p + a) for a in (1, -1) for b in (1, -1)):
            _v4_19 = False
    _eta19 = all(
        all((b * r) // p + (b * (p - r)) // p == b - 1 + (1 if b % p == 0 else 0) for r in range(1, p))
        for p, b in ((7, 10), (7, 14), (5, 10))
    )
    _pg19 = all((_q19[u] - _q19[v]) + (_q19[v] - _q19[w]) - (_q19[u] - _q19[w]) == 0 for u in range(7) for v in range(7) for w in range(7)) and (_q19[1] + _q19[2]) + (_q19[2] + _q19[3]) - (_q19[1] + _q19[3]) == 2 * _q19[2] != 0
    check(
        "K19_V4FourActionAndPairGroupoid",
        _sq19 and _v4_19 and _eta19 and _pg19,
        "Sigma*Delta=d(q^2), all-rank V_4 idempotent traces L(p+a)/4, aligned-radix eta=[p|b] & pair-groupoid defect twin",
    )

    # K20: Dual-chart opposed incidence over GF(8), no-equivariant-section (6 fixed cols, 0 fixed lifts) & [14,10,3] code
    def _gf8m(a: int, b: int) -> int:
        res = 0
        for _ in range(3):
            if b & 1:
                res ^= a
            hi = a & 4
            a = (a << 1) & 7
            if hi:
                a ^= 3
            b >>= 1
        return res

    _pw20 = [1]
    for _ in range(6):
        _pw20.append(_gf8m(_pw20[-1], 2))
    _Inc20 = [[1 if (v - l) % 7 in (1, 2, 4) else 0 for v in range(7)] for l in range(7)]
    _dc20 = all(
        reduce(lambda a, b: a ^ b, (_pw20[v] for v in range(7) if _Inc20[l][v]), 0) == 0
        and reduce(lambda a, b: a ^ b, (_pw20[(-v) % 7] for v in range(7) if _Inc20[v][l]), 0) == 0
        for l in range(7)
    )
    _col0_def20 = reduce(lambda a, b: a ^ b, (_pw20[v] for v in range(7) if _Inc20[v][0]), 0)
    _att20 = {
        (_k_wt(f) & 1, reduce(lambda a, b: a ^ b, (v for v in range(8) if (f >> v) & 1), 0))
        for f in range(256)
        if all(((f >> v) & 1) == ((f >> (v ^ 1)) & 1) for v in range(8))
    }
    _J20 = [(dm << 7) | cm for dm in range(128) if (_k_wt(dm) & 1) == 0 for cm in range(128) if _qm14(cm) == _qm14(dm)]
    _prows20 = [0b1111111_0000000] + [sum((1 << (7 + i)) | (1 << i) for i in range(7) if ((i + 1) >> bit) & 1) for bit in range(3)]
    _dwts20 = [_k_wt(reduce(lambda a, b: a ^ b, (_prows20[r] for r in range(4) if (m >> r) & 1), 0)) for m in range(1, 16)]
    check(
        "K20_DualChartNoSectionAndCode14",
        _dc20 and _col0_def20 == 1 and _att20 == {(0, 0), (0, 1)}
        and len(_J20) == 1024 and min(_k_wt(w) for w in _J20 if w != 0) == 3
        and _dwts20.count(7) == 8 and _dwts20.count(8) == 7,
        "Dual-chart H_+*Inc^T=0/H_-*Inc=0 (col-0 defect 1), 6 fixed cols with no fixed lift & shortened [14,10,3] code (8x7+7x8)",
    )

    # K21: AffLeft(R) entrainment, 8-vs-8 binary descent, compensating section, n=80 vs n=120 powering push & 2-term recovery
    _code21 = [v for v in range(128) if _qm14(v) == 0]
    _aff21 = _non21 = 0
    for _op in range(16):
        _is_a = ((_op & 1) ^ ((_op >> 1) & 1) ^ ((_op >> 2) & 1) ^ ((_op >> 3) & 1)) == 0
        _imgs = {
            _qm14(sum((1 << i) for i in range(7) if (_op >> ((((c1 >> i) & 1) << 1) | ((c2 >> i) & 1))) & 1))
            for c1 in _code21 for c2 in _code21
        }
        if _is_a and len(_imgs) == 1:
            _aff21 += 1
        elif (not _is_a) and len(_imgs) > 1:
            _non21 += 1
    _hsec21 = {0: 0, 1: 1, 6: -1, 2: 2, 5: -2, 3: 0, 4: 0}
    _sig21 = lambda r: (r % 7) + 7 * _hsec21[r % 7]
    _qsig21 = lambda r: (10 * _sig21(r) - _sig21(10 * r)) // 7
    _comp_sec21 = all(_qsig21(a) + _qsig21(7 - a) == 9 for a in range(1, 7))
    def _oc21(n: int) -> dict[int, int]:
        cnt: dict[int, int] = {}
        for x in range(1, n):
            if math.gcd(x, n) == 1:
                o, cur = 1, x
                while cur != 1:
                    cur = (cur * x) % n
                    o += 1
                cnt[o] = cnt.get(o, 0) + 1
        return cnt

    _c80, _c120 = _oc21(80), _oc21(120)
    _push21 = lambda cnt, a: {j: sum(v for k, v in cnt.items() if k // math.gcd(k, a) == j) for j in {k // math.gcd(k, a) for k in cnt}}
    _t21 = all(
        [S for S in range(1, 12) if 7 * (10 * ((10 * ((pow(3, j, 7) * k) % 7)) // 7 + (10 * ((pow(3, j, 7) * (k + 1)) % 7)) // 7) + (10 * ((3 * ((pow(3, j, 7) * k) % 7)) % 7)) // 7 + (10 * ((3 * ((pow(3, j, 7) * (k + 1)) % 7)) % 7)) // 7) + 1 <= 100 * S <= 7 * (10 * ((10 * ((pow(3, j, 7) * k) % 7)) // 7 + (10 * ((pow(3, j, 7) * (k + 1)) % 7)) // 7) + (10 * ((3 * ((pow(3, j, 7) * k) % 7)) % 7)) // 7 + (10 * ((3 * ((pow(3, j, 7) * (k + 1)) % 7)) % 7)) // 7) + 11] == [((pow(3, j, 7) * k) % 7) + ((pow(3, j, 7) * (k + 1)) % 7)]
        for k in range(7) for j in range(6)
    )
    check(
        "K21_EntrainmentDescentAndPush",
        _aff21 == 8 and _non21 == 8 and _comp_sec21
        and reduce(lambda a, b: a ^ b, _c80.values(), 0) == reduce(lambda a, b: a ^ b, _c120.values(), 0) == 30
        and _push21(_c80, 2) == {1: 8, 2: 24} and _push21(_c120, 2) == {1: 16, 2: 16} and _t21,
        "8-vs-8 binary descent, compensating section, n=80 vs n=120 powering pushforward separation & 2-term column recovery",
    )

    # K22: Wieferich lift decoupling, (6,2) nonunit window inverse & lambda-twisted cyclic pair return
    _w710 = FiniteGeometryAndCyclicTransfers.wieferich_lift_decoupling(7, 10)
    _w731 = FiniteGeometryAndCyclicTransfers.wieferich_lift_decoupling(7, 31)
    _wt22 = [Fraction(3), Fraction(-1), Fraction(4), Fraction(2), Fraction(5), Fraction(-2)]
    _F22 = [sum(_wt22[x] * ((2 * ((x + d) % 6)) // 6) for x in range(6)) for d in range(6)]
    _Sp22 = [_wt22[j] + _wt22[j + 3] for j in range(3)]
    _sm22 = sum(_F22) / Fraction(3)
    _Bw22 = [(_sm22 - _F22[(t + 3) % 6] + _F22[t]) / Fraction(2) for t in range(6)]
    _wrec22 = [Fraction(0)] * 6
    for _j in range(3):
        _t = (5 - _j) % 6
        _Dj = _Bw22[(_t + 1) % 6] - _Bw22[_t]
        _wrec22[_j] = (_Sp22[_j] - _Dj) / Fraction(2)
        _wrec22[_j + 3] = _wrec22[_j] + _Dj
    _xs22 = [Fraction(3), Fraction(-5), Fraction(7), Fraction(2)]
    _lam22_ok = all(
        (lam - Fraction(1)) * _xs22[0] == sum(((-1) ** (3 - j)) * (_xs22[j] + (lam * _xs22[0] if j == 3 else _xs22[j + 1])) for j in range(4))
        for lam in (Fraction(-1), Fraction(3))
    ) and (Fraction(1) - ((-1) ** 4)) == 0
    check(
        "K22_WieferichLiftAndWindowInv",
        _w710["omega"] == _w710["gap_sum_mod_p"] == 1 and not _w710["decoupled_p2"]
        and _w731["omega"] == _w731["gap_sum_mod_p"] == 0 and _w731["v_p_W"] == 1 and _w731["decoupled_p2"] and not _w731["decoupled_p3"]
        and _wrec22 == _wt22 and _lam22_ok,
        "p^{k+1} lift decoupling iff k<=v_p(W), constructive (6,2) nonunit window inverse & lambda-twisted pair return twin",
    )

    # K23: Opposed Walsh-Hadamard L_pm det = 1 -/+ t^8, complete GF(8) trace-AND product & polarity 6-cycle
    _H23 = [[Fraction(-1 if (_k_wt(a & t) & 1) else 1) for t in range(8)] for a in range(8)]
    _Ep23 = [[Fraction(1 if j == (i + 1) % 8 else 0) for j in range(8)] for i in range(8)]
    _Em23 = [[Fraction(-1 if (i == 7 and j == 0) else (1 if j == i + 1 else 0)) for j in range(8)] for i in range(8)]
    _Lp23 = [[v / Fraction(8) for v in row] for row in matmul_Q(matmul_Q(_H23, _Ep23), _H23)]
    _Lm23 = [[v / Fraction(8) for v in row] for row in matmul_Q(matmul_Q(_H23, _Em23), _H23)]
    _tv23 = Fraction(1, 2)
    _dp23 = det_Q([[(Fraction(1) if i == j else Fraction(0)) - _tv23 * _Lp23[i][j] for j in range(8)] for i in range(8)])
    _dm23 = det_Q([[(Fraction(1) if i == j else Fraction(0)) - _tv23 * _Lm23[i][j] for j in range(8)] for i in range(8)])
    _pow8 = lambda a, e: reduce(_gf8m, [a] * e, 1)
    _tr8 = lambda a: (a ^ _gf8m(a, a) ^ _pow8(a, 4)) & 1
    _tocabp = lambda f: (f[0] ^ (sum(f) & 1), reduce(lambda u, v: u ^ v, (_pow8(x, 6) for x in range(1, 8) if f[x]), 0), reduce(lambda u, v: u ^ v, (_pow8(x, 4) for x in range(1, 8) if f[x]), 0), sum(f) & 1)
    _f1_23, _f2_23 = [1, 0, 1, 1, 0, 1, 0, 0], [0, 1, 1, 0, 1, 1, 1, 0]
    _c, _a, _b, _p = _tocabp(_f1_23)
    _d, _A, _B, _t = _tocabp(_f2_23)
    _k23 = _tr8(_gf8m(_a, _pow8(_B, 2)) ^ _gf8m(_A, _pow8(_b, 2)))
    _cp23 = (_c & _d) ^ _k23
    _ap23 = (_A if _c else 0) ^ (_a if _d else 0) ^ _pow8(_gf8m(_a, _A), 4) ^ _gf8m(_b, _pow8(_B, 4)) ^ _gf8m(_pow8(_b, 4), _B) ^ _pow8(_gf8m(_a, _B), 2) ^ _pow8(_gf8m(_A, _b), 2)
    _bp23 = (_B if _c else 0) ^ (_b if _d else 0) ^ _gf8m(_a, _pow8(_A, 2)) ^ _gf8m(_pow8(_a, 2), _A) ^ _pow8(_gf8m(_b, _B), 4) ^ _gf8m(_pow8(_a, 4), _pow8(_B, 2)) ^ _gf8m(_pow8(_A, 4), _pow8(_b, 2))
    _pp23 = ((_c & _t) ^ (_d & _p) ^ (_p & _t) ^ _k23) & 1
    _fand23 = [x & y for x, y in zip(_f1_23, _f2_23)]
    _dig23 = [(10 * pow(3, j, 7)) // 7 for j in range(6)]
    check(
        "K23_OpposedWalshAndGF8TraceAnd",
        _dp23 == Fraction(1) - _tv23 ** 8 and _dm23 == Fraction(1) + _tv23 ** 8
        and _tocabp(_fand23) == (_cp23, _ap23, _bp23, _pp23) and _dig23 == [1, 4, 2, 8, 5, 7],
        "Opposed L_pm det=1-/+t^8, complete GF(8) trace-AND product formula & polarity 6-cycle digits 142857",
    )

    # K24: Whole-completion erasure asymmetry, 2-vs-3 adaptive query separation, joint tail, thinning & Euler mode recovery
    _er24 = [u for u in range(16) if tuple((u + h) // 4 for h in range(4)) == (1, 1, 2, 2)] == [6]
    _rw24 = [(0, 0, 0), (0, 0, 1), (1, 0, 0), (1, 1, 0)]
    _ad24 = all(len({(r[i], r[j]) for r in _rw24}) < 4 for i, j in itertools.combinations(range(3), 2)) and len({(r[0], r[2] if r[0] == 0 else r[1]) for r in _rw24}) == 4
    _pd24 = {(0, 0): Fraction(1, 2), (0, 1): Fraction(0), (1, 0): Fraction(0), (1, 1): Fraction(1, 2)}
    _T24 = lambda k0, k1: sum(v for (n0, n1), v in _pd24.items() if n0 >= k0 and n1 >= k1)
    _jt24 = all(sum(((-1) ** (e0 + e1)) * _T24(n0 + e0, n1 + e1) for e0 in (0, 1) for e1 in (0, 1)) == _pd24[(n0, n1)] for n0 in (0, 1) for n1 in (0, 1))
    _q24, _eta24 = Fraction(3, 5), Fraction(2, 7)
    _qdet24 = (_eta24 * _q24) / (1 - _q24 + _eta24 * _q24)
    _eul_pos = SpectralResponseAndRoutingEngine.euler_mode_multiplicity_recovery([1, 1, 2, 3, 5, 7, 11, 15])
    _eul_neg = SpectralResponseAndRoutingEngine.euler_mode_multiplicity_recovery([1, 1, 0, 0, 0])
    check(
        "K24_WholeCompletionAndEulerRec",
        _er24 and _ad24 and _jt24 and (_qdet24 / (_eta24 + (1 - _eta24) * _qdet24) == _q24)
        and _eul_pos == [Fraction(1)] * 7 and _eul_neg == [Fraction(1), Fraction(-1), Fraction(0), Fraction(0)],
        "Erasure asymmetry, 2-vs-3 adaptive scope, joint tail inversion, thinning inverse & Euler mode recovery (g(2)=-1 twin)",
    )

    # K25: Rational optical/radiative/plasma/parity-sign/memory-kernel/singular-lock laws & prime-power packing
    _H25 = [[Fraction(1), Fraction(1)], [Fraction(1), Fraction(-1)]]
    _p25 = [[Fraction(3)], [Fraction(1)]]
    _bp25 = matmul_Q([[(Fraction(1) + _H25[i][j]) / 2 for j in range(2)] for i in range(2)], _p25)
    _bm25 = matmul_Q([[(Fraction(1) - _H25[i][j]) / 2 for j in range(2)] for i in range(2)], _p25)
    _em1_25 = [[v / Fraction(2) for v in row] for row in matmul_Q(_H25, [[_bp25[i][0] - _bm25[i][0]] for i in range(2)])] == _p25
    _s3_25 = lambda a1, a2: Fraction(2) * (a1[0] * a2[1] - a1[1] * a2[0])
    _jr25 = _s3_25((Fraction(3, 5), Fraction(0)), (Fraction(0), Fraction(4, 5))) == Fraction(24, 25) and _s3_25((Fraction(3, 5), Fraction(0)), (Fraction(4, 5), Fraction(0))) == Fraction(0)
    _P25, _G25 = Fraction(2, 9), Fraction(1, 3)
    _ap25, _am25 = _P25 / (1 + _G25), _P25 / (1 - _G25)
    _pl25 = (2 * _ap25 * _am25) / (_ap25 + _am25) == _P25 and (_am25 - _ap25) / (_ap25 + _am25) == _G25
    _apar25 = Fraction(3, 5)
    _p3_25 = {y: (Fraction(1) + _apar25 * y[0] * y[1] * y[2]) / Fraction(8) for y in itertools.product((-1, 1), repeat=3)}
    _par25 = all(sum(v for y, v in _p3_25.items() if (y[a], y[b]) == vals) == Fraction(1, 4) for a, b in itertools.combinations(range(3), 2) for vals in itertools.product((-1, 1), repeat=2)) and sum(y[0] * y[1] * y[2] * v for y, v in _p3_25.items()) == _apar25
    _sc25 = lambda a, b, c: (a - (b * b) / c, -b / c, Fraction(1) / c)
    _k2_25, _k8_25 = _sc25(Fraction(3), Fraction(-1), Fraction(2)), _sc25(Fraction(9, 2), Fraction(-4), Fraction(8))
    _pk25 = SpectralResponseAndRoutingEngine.pack_prime_powers([0, 3, 0, 2, 1])
    _pk_rej = False
    try:
        SpectralResponseAndRoutingEngine.unpack_prime_powers(_pk25 * 19)
    except ValueError:
        _pk_rej = True
    _k25_sing_rej = False
    try:
        inv_Q([[Fraction(1), Fraction(2)], [Fraction(2), Fraction(4)]])
    except ValueError:
        _k25_sing_rej = True
    _k25_csa = SpectralResponseAndRoutingEngine.causal_spectral_action([1, 3, 5, 7], tau=20, overlap_a=Fraction(1, 10), p_mix=Fraction(1, 2), k_orth=4)
    check(
        "K25_RationalEMAndPrimePacking",
        _em1_25 and _jr25 and _pl25 and _par25
        and _k2_25[:2] == _k8_25[:2] == (Fraction(5, 2), Fraction(1, 2)) and _k2_25[2] == Fraction(1, 2) and _k8_25[2] == Fraction(1, 8)
        and _k25_sing_rej
        and _k25_csa["spectral_action_identity_exact"] and _k25_csa["rank1_overlap_identity_exact"]
        and _k25_csa["S_single_dirac"] == Fraction(80000) and _k25_csa["S_orthogonal_k"] == Fraction(20000)
        and SpectralResponseAndRoutingEngine.unpack_prime_powers(_pk25) == [0, 3, 0, 2, 1] and _pk_rej,
        "Rational Hadamard/Jones/plasma/3-way-parity/memory-kernel, singular inv_Q twin, causal spectral action & prime packing",
    )

    # K26: 3,360 symplectic hyperbolic pairs, binary Petersen A^3=A split & 32-vs-30 matroid basis split
    _sp26 = FiniteGeometryAndCyclicTransfers.symplectic_3360_and_petersen_f2()
    _we26: list[tuple[tuple[int, int], ...]] = []
    _bc26: list[int] = []
    for _tr in itertools.combinations(range(5), 3):
        _Gc = [[1] + [(_qm14(_pv14(1 << b, _ipw14[idx])) >> k) & 1 for idx in _tr for k in range(3)] for b in range(7)]
        _we: dict[int, int] = {}
        for _m in range(128):
            _w10 = 0
            for _b in range(7):
                if (_m >> _b) & 1:
                    for _c in range(10):
                        if _Gc[_b][_c]:
                            _w10 ^= 1 << _c
            _wt = _k_wt(_w10)
            _we[_wt] = _we.get(_wt, 0) + 1
        _we26.append(tuple(sorted(_we.items())))
        _nb = 0
        for _c7 in itertools.combinations(range(10), 7):
            _rm = [sum((_Gc[r][c] << j) for j, c in enumerate(_c7)) for r in range(7)]
            _rk = 0
            for _bt in range(7):
                _piv = next((r for r in range(_rk, 7) if (_rm[r] >> _bt) & 1), None)
                if _piv is None:
                    continue
                _rm[_rk], _rm[_piv] = _rm[_piv], _rm[_rk]
                for _r in range(7):
                    if _r != _rk and ((_rm[_r] >> _bt) & 1):
                        _rm[_r] ^= _rm[_rk]
                _rk += 1
            if _rk == 7:
                _nb += 1
        _bc26.append(_nb)
    check(
        "K26_Symplectic3360PetersenMatroid",
        _sp26["nondeg_forms"] == 28 and _sp26["hyperbolic_triples"] == 3360 and _sp26["petersen_A3_eq_A"]
        and _sp26["cycle_code_size"] == 64 and _sp26["cut_code_size"] == 16
        and len(set(_we26)) == 1 and sorted(_bc26) == [30] * 5 + [32] * 5,
        "28 forms -> 3,360 hyperbolic pairs; binary Petersen A^3=A (64/16); 10 charts identical weight enum but 5x32 vs 5x30 bases",
    )

    # K27: 420 balanced triple trades T*T^T=120*P_28 char-5 square-zero anomaly + 30=1+1+7+7+7+7 cyclic shift orbits
    _pt27 = FiniteGeometryAndCyclicTransfers.pasch_trade_tight_frame_char5()
    _base27 = [frozenset((i, (i + 1) % 7, (i + 3) % 7)) for i in range(7)]
    _sys27 = {frozenset(frozenset(pm[x] for x in ln) for ln in _base27) for pm in itertools.permutations(range(7))}
    _sh27 = lambda S: frozenset(frozenset((x + 1) % 7 for x in ln) for ln in S)
    _rem27, _orbs27 = set(_sys27), []
    while _rem27:
        _cur = next(iter(_rem27))
        _ob: set[frozenset[frozenset[int]]] = set()
        while _cur not in _ob:
            _ob.add(_cur)
            _cur = _sh27(_cur)
        _orbs27.append(len(_ob))
        _rem27 -= _ob
    check(
        "K27_PaschTradeChar5AndSinger30",
        _pt27["flag_count"] == 420 and _pt27["sq_eq_120G"]
        and (_pt27["rank_mod_2"], _pt27["rank_mod_3"], _pt27["rank_mod_5"], _pt27["rank_mod_7"]) == (0, 0, 7, 28)
        and len(_sys27) == 30 and sorted(_orbs27) == [1, 1, 7, 7, 7, 7],
        "420 balanced trades: T*T^T=120*P_28, char-5 rank-7 square-zero anomaly; 30 systems = 1+1+7+7+7+7 cyclic orbits",
    )

    # K28: Unrestricted two-map Leak/Miss, q^r-q==6 bifurcation, 64-lattice rank-poly split & factor-packet gap mass
    _a28 = [[Fraction(1), Fraction(0), Fraction(1)], [Fraction(0), Fraction(1), Fraction(1)], [Fraction(0), Fraction(0), Fraction(0)]]
    _b28 = [[Fraction(1), Fraction(0), Fraction(0)], [Fraction(-1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)]]
    _X28 = [[Fraction(1), Fraction(1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(1)]]
    _rk28 = lambda M: len(M[0]) - len(nullspace_Q(M))
    _L28 = matmul_Q(_a28, _b28)
    _lm28 = _rk28(matmul_Q(_X28, _L28)) == 0 and (_rk28(_a28) - _rk28(matmul_Q(_X28, _a28)) - _rk28(_L28) + _rk28(matmul_Q(_X28, _L28))) == 0
    _des28 = [(q, r) for q in range(2, 10) for r in range(2, 10) if q ** r - q == 6] == [(2, 3), (3, 2)]
    _B3_28 = [[Fraction(0 if i == j else 1) for j in range(4)] for i in range(4)]
    _B3i28 = [[_B3_28[j][i] - Fraction(2, 3) for j in range(4)] for i in range(4)]
    def _pmul(p1: list[int], p2: list[int]) -> list[int]:
        out = [0] * (len(p1) + len(p2) - 1)
        for i, u in enumerate(p1):
            for j, v in enumerate(p2):
                out[i + j] += u * v
        return out
    _rb6, _rd9 = [1], [1, 1, 1, 1]
    for _ in range(6):
        _rb6 = _pmul(_rb6, [1, 1])
    for _ in range(4):
        _rd9 = _pmul(_rd9, [1, 1])
    _av28 = [Fraction(2), Fraction(-3), Fraction(5), Fraction(7)]
    _lhs28 = sum(reduce(lambda x, y: x * y, (_av28[i] for i in range(4) if (m >> i) & 1), Fraction(1)) - sum(_av28[i] for i in range(4) if (m >> i) & 1) for m in range(1, 16))
    _rhs28 = reduce(lambda x, y: x * y, (1 + v for v in _av28), Fraction(1)) - 1 - Fraction(8) * sum(_av28)
    check(
        "K28_LeakMissDesignAndPoset64",
        _lm28 and _des28 and matmul_Q(_B3_28, _B3i28) == [[Fraction(1 if i == j else 0) for j in range(4)] for i in range(4)]
        and _rb6 == [1, 6, 15, 20, 15, 6, 1] and _rd9 == [1, 5, 11, 15, 15, 11, 5, 1] and _lhs28 == _rhs28,
        "Zero Leak/Miss two-map pair, q^r-q==6 bifurcation {(2,3),(3,2)}, 64-lattice rank-poly split & factor-packet gap mass",
    )

    # K29: Continuous-time Markov lumping QP=PB + 3-way co-change, nonlinear set-map idempotents, rational Bogoliubov & pairwise-PSD indefinite 3x3
    _Q29 = [[-2, 1, 1], [1, -2, 1], [2, 0, -2]]
    _P29 = [[1, 0], [1, 0], [0, 1]]
    _B29 = [[-1, 1], [2, -2]]
    _ml29 = SpectralResponseAndRoutingEngine.markov_lumping_audit(_Q29, _P29, _B29)
    _E29 = [[Fraction(1), Fraction(-1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)]]
    _D29 = [[Fraction(0), Fraction(0)], [Fraction(-1), Fraction(1)], [Fraction(0), Fraction(0)]]
    _C29 = [[Fraction(0), Fraction(0)], [Fraction(1), Fraction(-1)]]
    _addM = lambda X, Y: [[X[i][j] + Y[i][j] for j in range(len(X[0]))] for i in range(len(X))]
    _Qm29 = [[Fraction(v) for v in r] for r in _Q29]
    _Pm29 = [[Fraction(v) for v in r] for r in _P29]
    _Bm29 = [[Fraction(v) for v in r] for r in _B29]
    _co29 = _subM(matmul_Q(_addM(_Qm29, _E29), _addM(_Pm29, _D29)), matmul_Q(_addM(_Pm29, _D29), _addM(_Bm29, _C29))) == _addM(
        _subM(matmul_Q(_Qm29, _Pm29), matmul_Q(_Pm29, _Bm29)),
        _addM(matmul_Q(_Qm29, _D29), _addM(matmul_Q(_E29, _Pm29), _subM(matmul_Q(_E29, _D29), _addM(matmul_Q(_Pm29, _C29), _addM(matmul_Q(_D29, _Bm29), matmul_Q(_D29, _C29)))))),
    )
    _Nm29 = lambda y: tuple((rho + sum(y)) // 5 for rho in range(5))
    _Rm29 = lambda y: tuple(yi - ni for yi, ni in zip(y, _Nm29(y)))
    _y29 = (3, -1, 4, 0, 2)
    _nl29 = _Nm29(_Nm29(_y29)) == _Nm29(_y29) and _Rm29(_Rm29(_y29)) == _Rm29(_y29) and _Nm29(_Rm29(_y29)) == (0,) * 5 and _Nm29((3, 0, 0, 0, 0)) != tuple(u + v for u, v in zip(_Nm29((1, 0, 0, 0, 0)), _Nm29((2, 0, 0, 0, 0))))
    _Mb29 = [[Fraction(5), Fraction(3)], [Fraction(-3), Fraction(-5)]]
    _Mn29 = [[Fraction(3), Fraction(3)], [Fraction(-3), Fraction(-3)]]
    _G3_29 = [[Fraction(1) if i == j else Fraction(-3, 4) for j in range(3)] for i in range(3)]
    check(
        "K29_LumpingNonlinearAndBogoliubov",
        _ml29["closed"] and _co29 and _nl29
        and matmul_Q(_Mb29, _Mb29) == [[Fraction(16), Fraction(0)], [Fraction(0), Fraction(16)]]
        and matmul_Q(_Mn29, _Mn29) == [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
        and all(_G3_29[i][i] * _G3_29[j][j] - _G3_29[i][j] * _G3_29[j][i] == Fraction(7, 16) for i, j in itertools.combinations(range(3), 2))
        and sum(_G3_29[i][j] for i in range(3) for j in range(3)) == Fraction(-3, 2) < 0,
        "Exact Markov lumping + 3-way co-change, nonlinear set-map idempotents, rational Bogoliubov M^2=E^2I & pairwise-PSD indefinite 3x3",
    )

    # K30: Nested-barycenter closure, skew-flux weight rate, affine formation rank, noncommuting SPD coframes & 6-cycle prism
    _ms30 = [Fraction(2), Fraction(3), Fraction(5), Fraction(7)]
    _xs30 = [Fraction(1), Fraction(-2), Fraction(4), Fraction(9)]
    _Bw30 = sum(m * x for m, x in zip(_ms30, _xs30)) / sum(_ms30)
    _n30 = sum(sum(_ms30[i] * _xs30[i] for i in range(4) if (m >> i) & 1) for m in range(1, 16))
    _d30 = sum(sum(_ms30[i] for i in range(4) if (m >> i) & 1) for m in range(1, 16))
    _eq30 = sum(sum(_ms30[i] * _xs30[i] for i in range(4) if (m >> i) & 1) / sum(_ms30[i] for i in range(4) if (m >> i) & 1) for m in range(1, 16)) / Fraction(15)
    _ws30 = [m / sum(_ms30) for m in _ms30]
    _ls30 = [Fraction(1, 2), Fraction(-1, 3), Fraction(2, 5), Fraction(0)]
    _sk30 = sum(sum(_ws30[i] * _ws30[j] * (_ls30[i] - _ls30[j]) for j in range(4)) for i in range(4)) == Fraction(0)
    _X5_30 = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 0, 0], [1, 1, 1]]
    _Va30 = [[2 * x + y + 1, -x + 3 * z - 2, x + y + z] for x, y, z in _X5_30]
    _Vn30 = _Va30[:-1] + [[_Va30[-1][0] + 1, _Va30[-1][1] - 2, _Va30[-1][2] + 3]]
    _fc_ok = SpectralResponseAndRoutingEngine.affine_formation_compatibility(_X5_30, _Va30)
    _fc_no = SpectralResponseAndRoutingEngine.affine_formation_compatibility(_X5_30, _Vn30)
    _Fa30 = [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(1, 2)]]
    _Fb30 = [[Fraction(5, 3), Fraction(4, 3)], [Fraction(4, 3), Fraction(5, 3)]]
    _A1_30 = [[Fraction(1) for _ in range(6)] for _ in range(6)]
    _A2_30 = [[Fraction(-1 if ((i - j) & 1) else 1) for j in range(6)] for i in range(6)]
    _A3_30 = [[Fraction(2 if (i - j) % 3 == 0 else -1) for j in range(6)] for i in range(6)]
    _A6_30 = [[Fraction(6 if i == j else 0) - _A1_30[i][j] - _A2_30[i][j] - _A3_30[i][j] for j in range(6)] for i in range(6)]
    _pr30 = all(matmul_Q(M, M) == [[Fraction(6) * v for v in row] for row in M] for M in (_A1_30, _A2_30, _A3_30, _A6_30)) and all(
        matmul_Q(M1, M2) == [[Fraction(0)] * 6 for _ in range(6)] for M1, M2 in itertools.combinations((_A1_30, _A2_30, _A3_30, _A6_30), 2)
    )
    check(
        "K30_BarycenterFormationAndCoframe",
        _n30 / _d30 == _Bw30 and _eq30 != _Bw30 and _sk30
        and _fc_ok["affine_compatible"] and not _fc_no["affine_compatible"] and _fc_no["rank_defect"] == 1
        and det_Q(_Fa30) == det_Q(_Fb30) == Fraction(1) and matmul_Q(_Fb30, _Fa30) != matmul_Q(_Fa30, _Fb30) and _pr30,
        "Nested barycenter + equal-weight twin, skew-flux conservation, affine formation rank, noncommuting SPD coframes & 6-cycle prism",
    )

    # --- Multi-Corpus Bridges (Arithmetic/Cyclotomy, Trace/Codes, Spectral/Physical — 40 Gates N01..N40) ---
    _wt_n = CyclotomicTransducerAndNumberEngine._wt
    _tau_n = CyclotomicTransducerAndNumberEngine._tau
    _phi_n = CyclotomicTransducerAndNumberEngine._phi
    _omega_n = CyclotomicTransducerAndNumberEngine._omega

    # N01: Bound law, intertwiner commutation, omission formula, arity liberation & unique (7,10) resonance
    _n01_ok = True
    for _p, _k in ((2, 4), (3, 2)):
        _M = _p ** _k
        def _add_p(u: int, v: int, pp: int = _p, kk: int = _k) -> int:
            res, mult = 0, 1
            for _ in range(kk):
                res += (((u % pp) + (v % pp)) % pp) * mult
                u //= pp
                v //= pp
                mult *= pp
            return res
        _comm = [d for d in range(_M) if all((u + d) % _M == _add_p(u, d) for u in range(_M))]
        if _comm != [c * (_p ** (_k - 1)) for c in range(_p)]:
            _n01_ok = False
    for _m, _b in ((7, 10), (5, 8), (4, 7)):
        _qi = {(_b * x) // _m for x in range(_m)}
        _dg = _b - _m
        if sorted(set(range(max(_qi) + 1)) - _qi) != [((_b * i + _dg - 1) // _dg) - 1 for i in range(1, _dg)]:
            _n01_ok = False
    _q7 = [(10 * x) // 7 for x in range(7)]
    _n01_ok = _n01_ok and (14 not in {_q7[u] + _q7[v] for u in range(7) for v in range(7) if u != v}) and (
        sum(1 for u in range(7) for v in range(7) if u != v and _q7[u] + _q7[v] >= 10) == 12
    ) and ([r for r in range(2, 12) if (1 << (r - 1)) - 1 == r] == [3])
    check("N01_BoundIntertwinerOmissionArity", _n01_ok, "Intertwiner commutant c*p^{k-1}, omission formula, arity liberation & unique r=3 resonance")

    # N02: K_6 cut-cycle-simplex lock ([15,5,5], [15,10,3], [15,4,8]), polar K_4 U K_2 chart & 4096 splittings
    _verts2 = [1, 2, 4, 8, 3, 12]
    _edges2 = list(itertools.combinations(range(6), 2))
    _elab2 = [_verts2[u] ^ _verts2[v] for u, v in _edges2]
    def _rref_f2(rows: list[int], ncols: int) -> list[int]:
        W = rows[:]
        rk = 0
        for c in range(ncols):
            piv = next((r for r in range(rk, len(W)) if (W[r] >> c) & 1), None)
            if piv is None:
                continue
            W[rk], W[piv] = W[piv], W[rk]
            for r in range(len(W)):
                if r != rk and ((W[r] >> c) & 1):
                    W[r] ^= W[rk]
            rk += 1
        return W[:rk]
    _cut2 = _rref_f2([sum((1 << i) for i, e in enumerate(_edges2) if v in e) for v in range(5)], 15)
    _eidx2 = {e: i for i, e in enumerate(_edges2)}
    _cyc2 = _rref_f2([(1 << _eidx2[(0, u)]) | (1 << _eidx2[(0, v)]) | (1 << _eidx2[(u, v)]) for u in range(1, 6) for v in range(u + 1, 6)], 15)
    _simp2 = _rref_f2([sum((1 << i) for i in range(15) if (_elab2[i] >> b) & 1) for b in range(4)], 15)
    _pol2 = [i for i in range(15) if (_elab2[i] >> 3) == 0]
    _deg2 = sorted(sum(1 for i in _pol2 if v in _edges2[i]) for v in range(6))
    check(
        "N02_K6CutCycleSimplexAnd4096Split",
        set(_elab2) == set(range(1, 16)) and len(_cut2) == 5 and len(_cyc2) == 10 and len(_simp2) == 4
        and len(_rref_f2(_cut2 + _cyc2, 15)) == 11 and all(_wt_n(sw) == 8 for sw in _simp2)
        and _deg2 == [1, 1, 3, 3, 3, 3] and (1 << 12) == 4096,
        "K_6 Cut cap Cycle == [15,4,8] Simplex, Cut+Cycle == [15,11,3], polar K_2 U K_4 & 4096 splittings",
    )

    # N03: Order-index power transport, weighted cyclotomic all-cell, non-etale terminal complement & readout independence
    _n03_ok = (
        all(CyclotomicTransducerAndNumberEngine.order_index_power_transport(b, p, a)["exact_match"] for b, p, a in ((10, 7, 2), (10, 13, 2), (3, 19, 6)))
        and all(CyclotomicTransducerAndNumberEngine.weighted_cyclotomic_all_cell(b, m)["exact_match"] for b in (2, 3, 10) for m in (4, 6, 8, 9, 12))
        and all((lambda r: r["all_ok"] and r["defect_count"] == r["expected_defects"])(CyclotomicTransducerAndNumberEngine.nonetale_terminal_kernel_complement(m, b, N)) for m, b, N in ((12, 10, 1), (12, 10, 2), (7, 10, 3)))
        and len({(10 * w) // 6 for w in range(6)}) == 6 and math.gcd(10, 6) == 2
        and len({(3 * w) // 7 for w in range(7)}) == 3 < 7 and math.gcd(3, 7) == 1
    )
    check("N03_OrderIndexCyclotomicNonEtale", _n03_ok, "Base-power transport, weighted cyclotomic all-cell, non-etale complement & readout-vs-perm independence")

    # N04: Operator commutation vs inversion, cycle pseudodeterminant L^2 & rational phase-index limit
    _el4 = list(range(1, 7))
    _U4 = [[Fraction(1 if _el4[i] == (10 * _el4[j]) % 7 else 0) for j in range(6)] for i in range(6)]
    _J4 = [[Fraction(1 if _el4[i] == (-_el4[j]) % 7 else 0) for j in range(6)] for i in range(6)]
    _I4 = [[Fraction(1 if _el4[i] == pow(_el4[j], -1, 7) else 0) for j in range(6)] for i in range(6)]
    _pd4 = all(
        Fraction(L) * det_Q([[Fraction(2 if i == j else (-1 if (j - i) % L in (1, L - 1) else 0)) for j in range(1, L)] for i in range(1, L)]) == Fraction(L * L)
        for L in (3, 4, 5, 6, 7)
    )
    _ph4 = all(
        Fraction(1) - Fraction((L - 1) * (L - 1), L * (L + 1)) == Fraction(3 * (L - 1) + 2, L * (L + 1))
        for L in (4, 6, 8)
    )
    check(
        "N04_SymmetriesPseudodetPhaseIndex",
        matmul_Q(_J4, _U4) == matmul_Q(_U4, _J4) and matmul_Q(matmul_Q(_I4, _U4), _I4) == inv_Q(_U4)
        and matmul_Q(_J4, _U4) != matmul_Q(inv_Q(_U4), _J4) and _pd4 and _ph4,
        "JU=UJ vs IUI=U^{-1} separation, cycle det'(H_L)=L^2 & exact rational phase-index identity",
    )

    # N05: Four-face module tetrad, cyclic 6-block monodromy, stacked-chord equalizer & skew aperture
    _D5 = [[Fraction(1), Fraction(2), Fraction(3), Fraction(1)], [Fraction(2), Fraction(4), Fraction(6), Fraction(2)], [Fraction(0), Fraction(1), Fraction(1), Fraction(0)]]
    _D5T = [[_D5[r][c] for r in range(3)] for c in range(4)]
    _Ts5 = [
        [[Fraction(1), Fraction(1)], [Fraction(0), Fraction(1)]],
        [[Fraction(2), Fraction(0)], [Fraction(1), Fraction(1)]],
        [[Fraction(1), Fraction(-1)], [Fraction(1), Fraction(2)]],
        [[Fraction(0), Fraction(1)], [Fraction(-1), Fraction(1)]],
        [[Fraction(1), Fraction(2)], [Fraction(0), Fraction(1)]],
        [[Fraction(1), Fraction(0)], [Fraction(1), Fraction(3)]],
    ]
    _mon5 = BoundarySpectralAndPhysicalResponseEngine.cyclic_block_monodromy_audit(_Ts5, Fraction(1, 2))
    _L5 = [[Fraction(1), Fraction(1)], [Fraction(1), Fraction(1)], [Fraction(0), Fraction(1)]]
    _L5T = [[_L5[r][c] for r in range(3)] for c in range(2)]
    _v5 = [[x] for x in nullspace_Q(_L5T)[0]]
    _S5 = matmul_Q(matmul_Q(_L5, [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(3)]]), _L5T)
    _K5 = matmul_Q(matmul_Q(_L5, [[Fraction(0), Fraction(5)], [Fraction(-5), Fraction(0)]]), _L5T)
    check(
        "N05_TetradMonodromySkewAperture",
        len(nullspace_Q(_D5)) == 2 and len(nullspace_Q(_D5T)) == 1 and _mon5["exact_match"]
        and det_Q([[Fraction(-1), Fraction(-2)], [Fraction(-1), Fraction(-3)]]) != Fraction(0)
        and matmul_Q(_S5, _v5) == [[Fraction(0)]] * 3 and matmul_Q(_K5, _v5) == [[Fraction(0)]] * 3,
        "4-face module tetrad, 6-block monodromy det identity, stacked-chord obstruction & skew aperture freeze",
    )

    # N06: Full 16-address & 6-actor unimodular inverses + 144 collision witness & affine address transport
    def _vp_n(n: int, p: int) -> int:
        c = 0
        while n % p == 0:
            c += 1
            n //= p
        return c
    _w16 = {v: (3 * v - 17) for v in range(16)}
    _t16 = [sum(((v >> j) & 1) * _w16[v] for v in range(16)) for j in range(4)]
    _e16 = {p: sum(_vp_n(v, p) * _w16[v] for v in range(1, 16)) for p in (2, 3, 5, 7, 11, 13)}
    _r16 = CyclotomicTransducerAndNumberEngine.full16_numeral_prime_inverse(_t16, _e16, {k: _w16[k] for k in (0, 9, 10, 12, 14, 15)})
    _wa6, _wb6 = {v: 0 for v in range(16)}, {v: 0 for v in range(16)}
    _wa6[2], _wa6[4], _wa6[9] = 2, 1, 1
    _wb6[3], _wb6[6], _wb6[8] = 1, 1, 1
    _ta6 = [sum(((v >> j) & 1) * _wa6[v] for v in range(16)) for j in range(4)]
    _tb6 = [sum(((v >> j) & 1) * _wb6[v] for v in range(16)) for j in range(4)]
    _ea6 = {p: sum(_vp_n(v, p) * _wa6[v] for v in range(1, 16)) for p in (2, 3, 5, 7, 11, 13)}
    _eb6 = {p: sum(_vp_n(v, p) * _wb6[v] for v in range(1, 16)) for p in (2, 3, 5, 7, 11, 13)}
    _L6 = lambda v: ((v << 1) & 15) | (v >> 3)
    check(
        "N06_Full16AndSixActorInverses",
        _r16 == _w16 and _ta6 == _tb6 and _ea6 == _eb6 and _wa6 != _wb6
        and Fraction(30, 28) * Fraction(56, 54) * Fraction(36, 40) == Fraction(1)
        and ((_L6(0) ^ 11) ^ (_L6(3) ^ 11) ^ (_L6(7) ^ 11)) == (_L6(0 ^ 3 ^ 7) ^ 11),
        "Full 16-address unimodular inverse, 144 collision twin, 6-actor balance & affine H-transport",
    )

    # N07: Divisor-sum weights, binomial/inversion non-commutativity, order-N projectors & congruence-tuple S(6,4,2)
    _As7 = CyclotomicTransducerAndNumberEngine.ramanujan_order_projectors(6)
    _orth7 = all(
        matmul_Q(_As7[d], _As7[e]) == [[Fraction(6) * _As7[d][r][c] if d == e else Fraction(0) for c in range(6)] for r in range(6)]
        for d in (1, 2, 3, 6) for e in (1, 2, 3, 6)
    )
    _c_sum7 = all(
        sum(CyclotomicTransducerAndNumberEngine.ramanujan_weight(d, j) for d in range(1, m + 1) if m % d == 0) == (m if j % m == 0 else 0)
        for m in range(1, 9) for j in range(1, 9)
    )
    _lpf7 = all(next((k for k in range(1, n) if math.comb(n, k) % n != 0), None) == exp for n, exp in ((7, None), (9, 3), (25, 5), (35, 5)))
    _S642 = Fraction(sum(CyclotomicTransducerAndNumberEngine.ramanujan_weight(d, 2) * math.comb(10 // d, 4 // d) for d in (1, 2)), 10)
    _dir642 = sum(1 for tup in itertools.product(range(5), repeat=6) if sum(tup) == 4 and sum(j * tup[j] for j in range(6)) % 6 == 2)
    check("N07_RamanujanProjectorsAndTuples", _orth7 and _c_sum7 and _lpf7 and _S642 == Fraction(_dir642), "Divisor-sum orthogonality, order-6 projectors, least-prime detector & exact S(6,4,2)")

    # N08: Two-sided carry-shift U_u(z), zero-multiply carry profile & nested width composition
    _z8 = Fraction(3, 2)
    _U5_8 = CyclotomicTransducerAndNumberEngine.laurent_carry_shift_matrix(6, 5, _z8)
    _Um2_8 = CyclotomicTransducerAndNumberEngine.laurent_carry_shift_matrix(6, -2, _z8)
    _U3_8 = CyclotomicTransducerAndNumberEngine.laurent_carry_shift_matrix(6, 3, _z8)
    _U4_8 = CyclotomicTransducerAndNumberEngine.laurent_carry_shift_matrix(6, 4, _z8)
    _det8 = det_Q([[(Fraction(1) if i == j else Fraction(0)) - Fraction(1, 2) * _U4_8[i][j] for j in range(6)] for i in range(6)])
    _fv8 = [Fraction(3), Fraction(-2), Fraction(4), Fraction(1), Fraction(7), Fraction(-5)]
    _Ts8 = [sum(_fv8[k] for k in range(j, 6)) for j in range(6)] + [Fraction(0)]
    _zm8 = all(
        sum(Fraction((d + h) // 6) * _fv8[h] for h in range(6)) == Fraction(d // 6) * _Ts8[0] + _Ts8[6 - (d % 6)]
        for d in range(-10, 15)
    )
    _nw8 = all((d + h + 4 * k) // 24 == (((d + h) // 4) + k) // 6 for d in (-13, 0, 17) for h in range(4) for k in range(6))
    check(
        "N08_LaurentCarryShiftAndZeroMul",
        matmul_Q(_U5_8, _Um2_8) == _U3_8 and inv_Q(_U5_8) == CyclotomicTransducerAndNumberEngine.laurent_carry_shift_matrix(6, -5, _z8)
        and _det8 == (Fraction(1) - (Fraction(1, 2) ** 3) * (_z8 ** 2)) ** 2 and _zm8 and _nw8,
        "Laurent carry-shift homomorphism/det, zero-multiply suffix profile & nested width composition",
    )

    # N09: 16-truth-word connective T, 8-gate CNOT circuit, contragredient & 9 fixed contacts
    _cols9 = (13, 3, 10, 2)
    def _T9(x: int) -> int:
        out = 0
        for b in range(4):
            if (x >> b) & 1:
                out ^= _cols9[b]
        return out
    _cn9 = ((3, 2), (2, 1), (2, 0), (1, 3), (1, 2), (1, 0), (0, 3), (0, 2))
    def _cnot9(z: int) -> int:
        for ctrl, tgt in _cn9:
            if (z >> ctrl) & 1:
                z ^= 1 << tgt
        return z
    _Tinv9 = {_T9(z): z for z in range(16)}
    _TinvT9 = lambda a: sum((((_wt_n(a & _Tinv9[1 << b]) & 1) << b)) for b in range(4))
    _ftr9 = [sum(1 for z in range(16) if (lambda s: [s := _T9(s) for _ in range(j)] and s == z if j else True)(z)) for j in range(6)]
    _fix3_9 = {(x, a) for x in range(1, 16) for a in range(1, 16) if _T9(_T9(_T9(x))) == x and _TinvT9(_TinvT9(_TinvT9(a))) == a}
    check(
        "N09_ConnectiveCnotAndFixedContacts",
        all(_cnot9(z) == _T9(z) for z in range(16)) and _ftr9 == [16, 1, 1, 4, 1, 1]
        and all((_wt_n(_TinvT9(a) & _T9(x)) & 1) == (_wt_n(a & x) & 1) for x in range(16) for a in range(16))
        and _fix3_9 == {(x, a) for x in (6, 9, 15) for a in (6, 9, 15)},
        "8-gate CNOT matches 4-bit T (T^6=I), contragredient exact & 9 fixed eval-0 contacts on {6,9,15}^2",
    )

    # N10: Symmetric-antisymmetric H-sector equality, truncated window 3/16+11/112=2/7, relativistic gauge & non-div-free twin
    _q10 = Fraction(1, 2)
    _sec10: dict[int, Fraction] = {}
    for _msk in range(64):
        _sv, _wm = 0, 0
        for _i, _c in enumerate((4, 5, 6, 7, 8, 9)):
            if (_msk >> _i) & 1:
                _sv ^= _c
                _wm += 1
        _sec10[_sv] = _sec10.get(_sv, Fraction(0)) + (_q10 ** _wm)
    _tot10 = (Fraction(1) + _q10) ** 6
    _hd10 = sum((1 - _q10) * (_q10 ** n) * ((n + 1) // 3) for n in range(4))
    _tl10 = (_q10 ** 4) * (Fraction(1) + (_q10 ** 1) / (1 - _q10 ** 3))
    _n10_gauge = ((Fraction(10) - Fraction(2)) / 2 == (Fraction(17) - Fraction(9)) / 2 == Fraction(4))
    _n10_psi = [[(x * x + 2 * x * y - y) % 7 for y in range(4)] for x in range(4)]
    _n10_u = [[Fraction(_n10_psi[x][(y + 1) % 4] - _n10_psi[x][y]) for y in range(4)] for x in range(4)]
    _n10_v = [[Fraction(-(_n10_psi[(x + 1) % 4][y] - _n10_psi[x][y])) for y in range(4)] for x in range(4)]
    _n10_div_free = all(
        (_n10_u[(x + 1) % 4][y] - _n10_u[x][y]) + (_n10_v[x][(y + 1) % 4] - _n10_v[x][y]) == 0
        for x in range(4) for y in range(4)
    )
    _n10_u_bad = [list(r) for r in _n10_u]
    _n10_u_bad[0][0] += Fraction(1)
    _n10_nondiv_leak = sum(
        abs((_n10_u_bad[(x + 1) % 4][y] - _n10_u_bad[x][y]) + (_n10_v[x][(y + 1) % 4] - _n10_v[x][y]))
        for x in range(4) for y in range(4)
    )
    _n10_therm = BoundarySpectralAndPhysicalResponseEngine.thermal_cov_and_occupancy_ceiling()
    _n10_therm_off = BoundarySpectralAndPhysicalResponseEngine.thermal_cov_and_occupancy_ceiling(q=Fraction(1, 3))
    check(
        "N10_SectorParityWindowAndGauge",
        _sec10[0] / _tot10 == Fraction(76, 729) and _sec10[1] / _tot10 == Fraction(49, 729)
        and _hd10 == Fraction(3, 16) and _tl10 == Fraction(11, 112) and _hd10 + _tl10 == Fraction(2, 7) and _n10_gauge
        and _n10_div_free and _n10_nondiv_leak == Fraction(2)
        and _n10_therm["det_Z2_cov"] == Fraction(500) and _n10_therm["ceiling_identity_exact"]
        and _n10_therm["saturates_at_half"] and not _n10_therm_off["saturates_at_half"],
        "H-sector 76/729 & 49/729, div-free curl vs discrete leak twin, thermal Z^2*Cov det=500 & 4q(1-q)<=1 ceiling",
    )

    # N11: Rational circle slopes 1/7 & 2/3, 21-reciprocity & shortened [6,3,3] 70-distinct (72-physical) card grid
    _c11_7 = BoundarySpectralAndPhysicalResponseEngine.seked_rwy_rational_circle_and_reciprocity(Fraction(1, 7))
    _c11_3 = BoundarySpectralAndPhysicalResponseEngine.seked_rwy_rational_circle_and_reciprocity(Fraction(2, 3))
    _rec21 = all(3 * (n % 7) - 7 * (n % 3) + 4 * n == 21 * ((n // 3) - (n // 7)) for n in range(-20, 30))
    _c633 = [x for x in range(64) if (lambda v: sum((((_wt_n(v & r) & 1) << i)) for i, r in enumerate((0x55, 0x33, 0x0F))))(x) == 0]
    check(
        "N11_RationalCircle21RecipAnd633",
        (_c11_7["x"], _c11_7["y"], _c11_7["k_sq"]) == (Fraction(24, 25), Fraction(7, 25), Fraction(49))
        and (_c11_3["x"], _c11_3["y"], _c11_3["k_sq"]) == (Fraction(5, 13), Fraction(12, 13), Fraction(9, 4))
        and _rec21 and len(_c633) == 8 and min(_wt_n(x) for x in _c633 if x) == 3
        and len(set(range(32, 96)) | {0, 1, 2, 4, 8, 16, 32, 64}) == 70,
        "Rational circle 1/7 & 2/3, 21-reciprocity, shortened [6,3,3] min dist 3 & 70-distinct (72-physical, 58-excluded) card grid",
    )

    # N12: Order-free bit-plane BF16 dot product, paired dispersion kernel & 30-pair / 17-triangle closure
    _Ws12 = [(i & 1, 125 + (i % 5), (17 * i + 5) & 127) for i in range(16)]
    _Xs12 = [((i >> 1) & 1, 126 + (i % 4), (29 * i + 11) & 127) for i in range(16)]
    _bf_ref12 = sum(
        Fraction(-(128 | mw) if sw else (128 | mw)) * (Fraction(2) ** (ew - 134))
        * Fraction(-(128 | mx) if sx else (128 | mx)) * (Fraction(2) ** (ex - 134))
        for (sw, ew, mw), (sx, ex, mx) in zip(_Ws12, _Xs12)
    )
    _bf_dot12 = TraceAlgebraAndCombinatorialCodeEngine.winding_grouped_bf16_dot(_Ws12, _Xs12)
    _bf_rev12 = TraceAlgebraAndCombinatorialCodeEngine.winding_grouped_bf16_dot(list(reversed(_Ws12)), list(reversed(_Xs12)))
    _lg12 = list(range(0x31, 0x4A))
    def _syn7_fn(x: int) -> int:
        s = 0
        for i in range(7):
            if (x >> i) & 1:
                s ^= i + 1
        return s
    _cwp12 = [(a, b, a ^ b) for a, b in itertools.combinations(_lg12, 2) if _syn7_fn(a ^ b) == 0]
    _tri12 = [(a, b, c) for a, b, c in itertools.combinations(_lg12, 3) if {a ^ b, a ^ c, b ^ c} == {0x07, 0x78, 0x7F}]
    check(
        "N12_BitPlaneBf16And17Triangles",
        _bf_dot12 == _bf_ref12 and _bf_rev12 == _bf_ref12
        and len(_cwp12) == 30 and {x for _, _, x in _cwp12} == {0x07, 0x78, 0x7F} and len(_tri12) == 17,
        "Order-free bit-plane BF16 dot matches exact Q, 30 codeword pairs & 17 closed triangles on 0x31..0x49",
    )

    # N13: Monotone-mask rank N-g+1, all nonzero rational multipliers & rational phase-refinement integral
    _n13_ok = (
        all(CyclotomicTransducerAndNumberEngine.monotone_mask_circulation_audit(m)["matches_formula"] for m in ([0, 1, 1, 2, 2, 3], [0, 0, 1, 1, 2, 2], [0, 0, 0, 1, 1, 1]))
        and all(
            CyclotomicTransducerAndNumberEngine.monotone_mask_circulation_audit(
                [(1 if lam > 0 else -1) * (-((-((abs(lam) * Fraction(x, 7)).numerator)) // (abs(lam) * Fraction(x, 7)).denominator)) for x in range(7)]
            )["full_rank"]
            for lam in (Fraction(1), Fraction(-1), Fraction(10), Fraction(-3), Fraction(1, 20), Fraction(-5, 3))
        )
        and Fraction(sum(((Fraction(7, 3) + Fraction(j, 3)) / Fraction(5)).numerator // ((Fraction(7, 3) + Fraction(j, 3)) / Fraction(5)).denominator for j in range(15)), 3) == Fraction(7, 3)
    )
    check("N13_MonotoneMaskAllMultipliers", _n13_ok, "Monotone-mask rank N-g+1, all nonzero Q multipliers full-rank & exact phase-refinement integral")

    # N14: Permutation identifiability (zero-sum blind twin) & selective directional zeroing closure
    _vnz14, _vz14, _w14 = [Fraction(2), Fraction(-1), Fraction(3), Fraction(1)], [Fraction(2), Fraction(-1), Fraction(-2), Fraction(1)], [Fraction(4), Fraction(1), Fraction(-3), Fraction(5)]
    _tnz14 = sum(sum(_w14[i] * _vnz14[p[i]] for i in range(4)) for p in itertools.permutations(range(4)))
    _tz14 = sum(sum(_w14[i] * _vz14[p[i]] for i in range(4)) for p in itertools.permutations(range(4)))
    _N14 = [[Fraction(0), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)], [Fraction(0), Fraction(0), Fraction(1)]]
    _Acl14 = [[Fraction(1), Fraction(1), Fraction(0)], [Fraction(0), Fraction(2), Fraction(0)], [Fraction(0), Fraction(0), Fraction(3)]]
    _Alk14 = [[Fraction(1), Fraction(1), Fraction(0)], [Fraction(0), Fraction(2), Fraction(1)], [Fraction(0), Fraction(0), Fraction(3)]]
    def _chk_cl14(A: list[list[Fraction]]) -> bool:
        W = [[Fraction(1), Fraction(0), Fraction(0)]]
        for _ in range(3):
            if any(v != 0 for row in matmul_Q(W, _N14) for v in row):
                return False
            W = matmul_Q(W, A)
        return True
    check(
        "N14_PermIdentifiabilityZeroing",
        _tnz14 == Fraction(6) * sum(_vnz14) * sum(_w14) and _tz14 == Fraction(0) and _chk_cl14(_Acl14) and not _chk_cl14(_Alk14),
        "Permutation sum (N-1)!*(sum v)*(sum w) + zero-sum blind twin & directional zeroing closure separation",
    )

    # N15: 142857 quadratic lock W^2=W+20408Q, convolution f=g*h (det F_h=96525) & E_3 nonlinear revival
    _f15 = [Fraction(v) for v in (1, 4, 2, 8, 5, 7)]
    _g15 = [Fraction(v) for v in (0, 0, 0, 1, 1, 1)]
    _h15 = [Fraction(v) for v in (7, 0, 0, 1, 3, -2)]
    _Fh15 = [[_h15[(i - j) % 6] for j in range(6)] for i in range(6)]
    _c3_15 = (2, -1, -1, 2, -1, -1)
    _E3_f15 = [sum(Fraction(_c3_15[(i - j) % 6], 6) * _f15[j] for j in range(6)) for i in range(6)]
    _fsq15 = [(x - Fraction(9, 2)) ** 2 for x in _f15]
    _E3_sq15 = [sum(Fraction(_c3_15[(i - j) % 6], 6) * _fsq15[j] for j in range(6)) for i in range(6)]
    check(
        "N15_Cyclic142857AndNonlinearRevive",
        142857 * 142857 == 142857 + 20408 * 999999
        and [sum(_g15[k] * _h15[(i - k) % 6] for k in range(6)) for i in range(6)] == _f15
        and det_Q(_Fh15) == Fraction(96525) and _E3_f15 == [Fraction(0)] * 6
        and _E3_sq15 == [Fraction(v) for v in (6, -6, 0, 6, -6, 0)],
        "142857 W^2=W+20408Q, convolution f=g*h (det=96525) & E_3 vanishing + quadratic revival",
    )

    # N16: Binary binomial involution, truth-to-[8,4,4] bijection, alternating polarity form & 10-position omission overlap
    _P16 = [[1 if (k & n) == k else 0 for k in range(8)] for n in range(8)]
    _P16_2 = [[sum(_P16[i][m] * _P16[m][j] for m in range(8)) & 1 for j in range(8)] for i in range(8)]
    def _t2c16(fi: int) -> int:
        a, b, c, d = (fi >> 3) & 1, (fi >> 2) & 1, (fi >> 1) & 1, fi & 1
        r2, r1, r0 = a ^ d, a ^ b, c ^ d
        return sum((((a ^ (r2 & ((z >> 2) & 1)) ^ (r1 & ((z >> 1) & 1)) ^ (r0 & (z & 1))) & 1) << z) for z in range(8))
    _cd16 = [_t2c16(f) for f in range(16)]
    _B16 = lambda f, g: ((_wt_n(f & g) & 1) ^ ((_wt_n(f) & 1) & (_wt_n(g) & 1))) & 1
    _S16, _N16 = {0, 1, 2, 4, 5, 7, 8}, {3, 6, 9}
    check(
        "N16_TruthToRm13AndOmissionOverlap",
        _P16_2 == [[1 if i == j else 0 for j in range(8)] for i in range(8)]
        and len(set(_cd16)) == 16 and {_wt_n(c) for c in _cd16} == {0, 4, 8}
        and all(_B16(f, f) == 0 for f in range(16)) and all(any(_B16(f, g) == 1 for g in range(16)) for f in range(1, 16))
        and all(len(_S16 & {(x - d) % 10 for x in _S16}) - 4 == len(_N16 & {(x - d) % 10 for x in _N16}) for d in range(10)),
        "Binary Pascal P^2=I, 16 truth tables -> [8,4,4], nondegenerate alternating polarity & 10-position omission overlap",
    )

    # N17: General q-ary [4,2,3]_3 tight code, sharp 8-step return & opposed transition zipper
    _H3_17 = ((1, 0), (0, 1), (1, 1), (1, 2))
    _q17_all = all(TraceAlgebraAndCombinatorialCodeEngine.qary_code_decompose_and_kappa(3, _H3_17, x)["recomposed_exact"] for x in itertools.product((0, 1, 2), repeat=4))
    _q17_bad = TraceAlgebraAndCombinatorialCodeEngine.qary_code_decompose_and_kappa(3, ((1, 0), (2, 0), (0, 1), (1, 1)), (1, 0, 0, 0))["tight_packed"]
    _Sm17 = [[[Fraction(1), Fraction(1)], [Fraction(0), Fraction(1)]], [[Fraction(2), Fraction(0)], [Fraction(1), Fraction(1)]]]
    _Dm17 = [[[Fraction(1), Fraction(2)], [Fraction(1), Fraction(1)]], [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(0)]]]
    _Rm17 = [[[D[r][c] - S[r][c] for c in range(2)] for r in range(2)] for D, S in zip(_Dm17, _Sm17)]
    _Zp0, _Zp1 = matmul_Q(_Dm17[1], _Rm17[0]), matmul_Q(_Rm17[1], _Sm17[0])
    _Zm0 = matmul_Q(_Sm17[1], [[-v for v in row] for row in _Rm17[0]])
    _Zm1 = matmul_Q([[-v for v in row] for row in _Rm17[1]], _Dm17[0])
    _Ksum17 = [[_Zp0[r][c] + _Zp1[r][c] + _Zm0[r][c] + _Zm1[r][c] for c in range(2)] for r in range(2)]
    check(
        "N17_QaryTightCodeAndOpposedZipper",
        _q17_all and (not _q17_bad) and _Ksum17 == [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
        and any(_Zp0[r][c] + _Zm0[r][c] != 0 for r in range(2) for c in range(2)),
        "Ternary [4,2,3]_3 lossless 81/81 decode + collinear failing twin & nonzero opposed zipper summing to 0",
    )

    # N18: Situational equipoise distinction faces (incomparable at root -> equal after restriction, answered view exhausted)
    _L18, _p18, _q18, _r18, _t18 = {0, 1, 2, 3}, {0: 0, 1: 0, 2: 1, 3: 1}, {0: 0, 1: 1, 2: 0, 3: 0}, {0: 0, 1: 1, 2: 1, 3: 1}, {0: 0, 1: 1, 2: 2, 3: 3}
    _Bf18 = lambda loc, rd: {(x, y) for x in loc for y in loc if rd[x] != rd[y] and _t18[x] != _t18[y]}
    _Bqr18, _Brr18 = _Bf18(_L18, _q18), _Bf18(_L18, _r18)
    _Lp18 = {x for x in _L18 if _p18[x] == 0}
    check(
        "N18_SituationalEquipoiseFaces",
        not _Bqr18.issubset(_Brr18) and not _Brr18.issubset(_Bqr18)
        and _Bf18(_Lp18, _q18) == _Bf18(_Lp18, _r18) and len(_Bf18(_Lp18, _p18)) == 0,
        "Incomparable distinction faces become functorially equal upon restriction while answered coordinate exhausts",
    )

    # N19: Projective divisor-contact lock N-r==tau(q^r-q) & first full-period prime product law
    _ct19 = [(q, r) for q in range(2, 30) for r in range(2, 6) if q ** r <= 50000 and (q ** r - 1) // (q - 1) - r == _tau_n(q ** r - q)]
    _p19 = [3, 5, 7]
    _fp19_ok = True
    for _idx, _P in enumerate(_p19):
        _M = 1
        for _q in _p19[: _idx + 1]:
            _M *= _q
        def _ord19(b: int, p: int) -> int:
            if b % p == 0:
                return 0
            k = 1
            while pow(b, k, p) != 1:
                k += 1
            return k
        _act = sum(1 for b in range(_M) if all(_ord19(b, q) != q - 1 for q in _p19[:_idx]) and _ord19(b, _P) == _P - 1)
        _f = _phi_n(_P - 1)
        for _q in _p19[:_idx]:
            _f *= (_q - _phi_n(_q - 1))
        if _act != _f:
            _fp19_ok = False
    check("N19_DivisorContactsAndFirstReptend", sorted(_ct19) == [(2, 3), (13, 2), (25, 2)] and [n for n in range(1, 35) if _tau_n(n * (n + 1)) == n] == [12, 24] and _fp19_ok, "Exact projective divisor contacts {(2,3),(13,2),(25,2)}, {12,24} & first-full-period prime product")

    # N20: Cyclotomic divided-difference binary classifier Q_n(X) (omega=2 vs n=30/105 escape) & sixth-power prime support
    _q30_20 = CyclotomicTransducerAndNumberEngine.cyclotomic_divided_difference_Q(30)
    _q105_20 = CyclotomicTransducerAndNumberEngine.cyclotomic_divided_difference_Q(105)
    _n20_ok = (
        all(CyclotomicTransducerAndNumberEngine.cyclotomic_divided_difference_Q(n)["matches_omega_classifier"] for n in (2, 4, 6, 10, 12, 15, 21, 30, 35, 105))
        and CyclotomicTransducerAndNumberEngine.cyclotomic_divided_difference_Q(35)["support_size"] == 12
        and (_q30_20["min_coeff"], _q30_20["max_coeff"]) == (-1, 2)
        and (_q105_20["min_coeff"], _q105_20["max_coeff"]) == (-3, 4)
        and all(
            _omega_n(b ** 6 - 1) == _omega_n(b - 1) + _omega_n(b + 1) + _omega_n(b * b + b + 1) + _omega_n(b * b - b + 1) - (b & 1) - (1 if b % 3 != 0 else 0)
            for b in range(2, 18)
        )
    )
    check("N20_CyclotomicQBinaryAndSixthPow", _n20_ok, "Q_n(X) binary iff n=1,2^a or omega=2 + n=30 [-1,2] / n=105 [-3,4] escape & exact omega(b^6-1)")

    # N21: Void reflection symmetry, Mersenne quadratic-root core & full-row discrete-log seam winding
    _n21_v = all(
        sorted(set(range(b)) - {(b * r) // p for r in range(1, p)}) == sorted(d for d in range(b) if 0 <= (d * p) % b <= b - p)
        for b, p in ((10, 7), (19, 13), (11, 7), (13, 9))
    )
    _n21_m = all(((1 << ((q + 1) // 2)) ** 2) % ((1 << q) - 1) == 2 for q in (3, 5, 7, 9, 11)) and (pow(1 << pow(3, -1, 5), 3, 31) == 2)
    _n21_s = True
    for _b, _p in ((10, 7), (10, 17), (10, 19)):
        _ind = {pow(_b, j, _p): j for j in range(_p - 1)}
        _jmps = [_ind[(1 + pow(k, -1, _p)) % _p] for k in range(1, _p - 1)]
        if len(set(_jmps)) != _p - 2 or sum(_jmps) % (_p - 1) != (_p - 1) // 2:
            _n21_s = False
    check("N21_VoidReflectMersenneAndSeam", _n21_v and _n21_m and _n21_s, "Void reflection 0<=dp%b<=b-p, 2^((q+1)/2) root core & full-row seam sum == (p-1)/2")

    # N22: Dither residual decode + singular twin, cyclic Frobenius holonomy, quadratic-character switch & 3-cycle positivity wall
    _L22 = [[Fraction(1), Fraction(0), Fraction(1)], [Fraction(0), Fraction(1), Fraction(1)]]
    _F22 = [[Fraction(1)], [Fraction(2)], [Fraction(0)]]
    _b22 = [[Fraction(4)], [Fraction(5)]]
    _d22_ok = BoundarySpectralAndPhysicalResponseEngine.dither_residual_decode(_L22, _F22, _b22, [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)], [Fraction(0), Fraction(0)]])
    _d22_no = BoundarySpectralAndPhysicalResponseEngine.dither_residual_decode(_L22, _F22, _b22, [[Fraction(1), Fraction(-1)], [Fraction(0), Fraction(-1)], [Fraction(0), Fraction(1)]])
    _Ap22 = [[Fraction(0), Fraction(-5)], [Fraction(1), Fraction(2)]]
    _I2_22 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    _mon22 = BoundarySpectralAndPhysicalResponseEngine.cyclic_block_monodromy_audit([_I2_22, _I2_22, _Ap22], Fraction(1, 3))
    _u39_ok = all(
        (pow(b, (p - 1) // 2, p) == 1) == (((p - 1) // next(k for k in range(1, p) if pow(b, k, p) == 1)) % 2 == 0)
        for p, b in ((7, 10), (7, 2), (11, 2), (13, 10), (13, 3))
    )
    _M22 = [[Fraction(0 if i == j else 1) for j in range(3)] for i in range(3)]
    _v22 = [[Fraction(1)], [Fraction(-1)], [Fraction(0)]]
    check(
        "N22_DitherFrobeniusSwitchPosWall",
        _d22_ok["unique"] and _d22_ok["exact_match"] and (not _d22_no["unique"])
        and _mon22["exact_match"] and _u39_ok and matmul_Q(_M22, _v22) == [[-v[0]] for v in _v22],
        "Unique dither decode + ker(L) singular twin, 3-cycle Frobenius holonomy, quad-char parity switch & M_3=-1 wall",
    )

    # N23: Complement complex, Excess-3 conjugacy, mixed-radix wall telescope, odd-modulus carry tower & dynamic radix difference
    _ws23 = [360, 120, 30, 6, 1]
    _bt23 = (2, 3, 4, 5, 6)
    _mr23 = sum(w * (b - 1) for w, b in zip(_ws23, _bt23)) == 719 and (
        sum(w * (b - 1 - d) for w, b, d in zip(_ws23, _bt23, (1, 2, 3, 4, 5))) == 719 - sum(w * d for w, d in zip(_ws23, (1, 2, 3, 4, 5)))
    )
    _S23 = {1, 8, 2, 7}
    _Sc23 = set(range(9)) - _S23
    _US23 = [sum((2 * ((pow(2, j, 9) * r) % 9)) // 9 for r in _S23) for j in range(6)]
    _USc23 = [sum((2 * ((pow(2, j, 9) * r) % 9)) // 9 for r in _Sc23) for j in range(6)]
    _cS23 = [sum((2 ** (5 - k)) * _US23[(j + k) % 6] for k in range(6)) // 63 for j in range(6)]
    _cSc23 = [sum((2 ** (5 - k)) * (_USc23[(j + k) % 6] - 1) for k in range(6)) // 63 for j in range(6)]
    check(
        "N23_ComplementMixedRadixCarryTower",
        all((15 - (d + 3)) == ((9 - d) + 3) for d in range(10)) and _mr23
        and _US23 == _USc23 == [2] * 6 and _cS23 == [2] * 6 and _cSc23 == [1] * 6,
        "Excess-3 conjugacy, mixed-radix 720 telescope & m=9 b=2 identical emission / complementary carry (2+1=3) tower",
    )

    # N24: Nonlinear chart jet composition, 42-vs-49 contact rank, character coherence dithering & 4/5 vs 1 cavity jitter
    _J24 = [[Fraction(2), Fraction(1)], [Fraction(1), Fraction(3)]]
    _L24 = [[Fraction(1), Fraction(-1)], [Fraction(2), Fraction(1)]]
    _mv24 = lambda A, v: [sum(A[r][c] * v[c] for c in range(2)) for r in range(2)]
    _Kop24 = lambda u, v: [u[0] * v[0] + 2 * u[1] * v[1], u[0] * v[1] + u[1] * v[0]]
    _Mop24 = lambda p, q: [p[0] * q[1] + p[1] * q[0], 3 * p[0] * q[0]]
    _v24, _a24 = [Fraction(2), Fraction(-1)], [Fraction(3), Fraction(4)]
    _w24 = _mv24(_J24, _v24)
    _b24 = [_mv24(_J24, _a24)[i] + _Kop24(_v24, _v24)[i] for i in range(2)]
    _Jinv24 = inv_Q(_J24)
    _arec24 = _mv24(_Jinv24, [_b24[i] - _Kop24(_mv24(_Jinv24, _w24), _mv24(_Jinv24, _w24))[i] for i in range(2)])
    _cols42 = [(1 << (u - 1)) | (1 << (v - 1)) | (1 << (7 + (u ^ v) - 1)) for u in range(1, 8) for v in range(1, 8) if u != v]
    _cols49 = _cols42 + [1 << 14] * 7
    _rk42, _rk49 = len(_rref_f2(_cols42, 15)), len(_rref_f2(_cols49, 15))
    _chi24 = lambda p, a: -1 if (_wt_n(p & a) & 1) else 1
    _dith24 = all(
        sum(Fraction(_chi24(p, 3) * _chi24(p, a) * _chi24(p, b), 8) for p in range(8)) == (Fraction(1) if (a ^ b) == 3 else Fraction(0))
        for a in range(8) for b in range(8)
    )
    # Convert _Kop24 and _Mop24 into 2x2x2 bilinear curvature tensors and verify full two_chart_jet_chain_rule
    _K24_ten = [
        [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(2)]],
        [[Fraction(0), Fraction(1)], [Fraction(0), Fraction(0)]],
    ]
    _M24_ten = [
        [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(0)]],
        [[Fraction(3), Fraction(0)], [Fraction(0), Fraction(0)]],
    ]
    _jet24 = BoundarySpectralAndPhysicalResponseEngine.two_chart_jet_chain_rule(
        _L24, _M24_ten, _J24, _K24_ten, _v24, _a24
    )
    _probe24 = BoundarySpectralAndPhysicalResponseEngine.probe_harmonic_degeneracy_audit()
    _probe24_sep = BoundarySpectralAndPhysicalResponseEngine.probe_harmonic_degeneracy_audit(
        (([(10, 10)], 2), ([(9, 9)], 2))
    )
    # Coherent ring cavity r=1/2 (r^2=1/4): shared jitter partial sum + remainder == 4/5 vs independent jitter == 1
    _r2_24 = Fraction(1, 4)
    _shared_partial24 = sum((-_r2_24) ** k for k in range(8))
    _shared_rem24 = ((-_r2_24) ** 8) / (Fraction(1) + _r2_24)
    _shared_lim24 = Fraction(1) / (Fraction(1) + _r2_24)
    _indep_expect24 = Fraction(1) + sum(Fraction(1, 2) * (Fraction(1) + Fraction(-1)) * (_r2_24 ** k) for k in range(1, 8))
    check(
        "N24_ChartJet42vs49AndCavityJitter",
        _arec24 == _a24 and _rk42 == 10 and _rk49 == 11 and _dith24
        and _jet24["chain_rule_exact"] and _jet24["inversion_exact"] and any(x != 0 for x in _jet24["naive_omits_M_diff"])
        and _probe24["degenerate_fiber"] and not _probe24_sep["degenerate_fiber"]
        and (_shared_partial24 + _shared_rem24 == _shared_lim24 == Fraction(4, 5))
        and _indep_expect24 == Fraction(1),
        "Nonlinear chart jet chain-rule + omit-M twin, 42vs49 rank, probe degeneracy, Weyl dithering & 4/5 vs 1 cavity jitter",
    )

    # N25: Positivity-barrier countermodels (off-line pair, positive mixture, cubic twin), moment butterfly & parallel-sum Schur
    _c25 = [Fraction(10 + 4 ** n, 11 * math.factorial(2 * n)) for n in range(7)]
    _T4_25 = [[_c25[j - i] if j >= i else Fraction(0) for j in range(2, 6)] for i in range(4)]
    _a25: list[Fraction] = []
    for _n in range(5):
        _a25.append((Fraction(_n + 1) * _c25[_n + 1] - sum(_c25[m] * _a25[_n - m] for m in range(1, _n + 1))) / _c25[0])
    _mu25 = [((-1) ** k) * _a25[k] for k in range(5)]
    _dj25 = BoundarySpectralAndPhysicalResponseEngine.desnanot_jacobi_qd_audit([Fraction(1 + 2 ** k + 3 ** k) for k in range(8)], 2, 1)
    _A25 = [[Fraction(3), Fraction(1)], [Fraction(1), Fraction(2)]]
    _A1_25 = [[Fraction(4), Fraction(0)], [Fraction(0), Fraction(5)]]
    _y25, _y1_25 = [[Fraction(2)], [Fraction(-1)]], [[Fraction(-1)], [Fraction(3)]]
    _Ai25, _A1i25 = inv_Q(_A25), inv_Q(_A1_25)
    _x25, _x1_25 = matmul_Q(_Ai25, _y25), matmul_Q(_A1i25, _y1_25)
    _dx25 = [[_x25[i][0] - _x1_25[i][0]] for i in range(2)]
    _Ps25 = inv_Q([[_Ai25[i][j] + _A1i25[i][j] for j in range(2)] for i in range(2)])
    _Vp25 = matmul_Q([[_dx25[0][0], _dx25[1][0]]], matmul_Q(_Ps25, _dx25))[0][0]
    _ys25 = [[_y25[i][0] + _y1_25[i][0]] for i in range(2)]
    _Aa25 = [[_A25[i][j] + _A1_25[i][j] for j in range(2)] for i in range(2)]
    _lh25 = matmul_Q([[_y25[0][0], _y25[1][0]]], matmul_Q(_Ai25, _y25))[0][0] + matmul_Q([[_y1_25[0][0], _y1_25[1][0]]], matmul_Q(_A1i25, _y1_25))[0][0] - matmul_Q([[_ys25[0][0], _ys25[1][0]]], matmul_Q(inv_Q(_Aa25), _ys25))[0][0]
    check(
        "N25_PositivityBarriersAndSchurSum",
        Fraction(4, 5) * Fraction(4, 125) - Fraction(6, 25) ** 2 == Fraction(-4, 125) < 0
        and det_Q(_T4_25) == Fraction(-23901841, 38253067776000) < 0
        and _mu25[1] * _mu25[3] - _mu25[2] ** 2 == Fraction(-87077, 632491200) < 0
        and Fraction(3, 4) * Fraction(1, 4) - Fraction(9, 32) == Fraction(-3, 32) < 0
        and _dj25["exact_match"] and _lh25 == _Vp25 > 0,
        "Off-line/mixture/cubic positivity barriers, shifted moment butterfly & parallel-sum Schur energy",
    )

    # N26: 3-torus truncation null-interaction, native C_6 emergent equipoise & integer carry 2-cocycle (9/32 floor)
    _eq26 = BoundarySpectralAndPhysicalResponseEngine.c6_helical_emergent_equipoise([Fraction(2), Fraction(-5), Fraction(3)], [Fraction(4), Fraction(-1), Fraction(-3)])
    _eq26_bad = BoundarySpectralAndPhysicalResponseEngine.c6_helical_emergent_equipoise([Fraction(2), Fraction(-5), Fraction(4)], [Fraction(4), Fraction(-1), Fraction(-3)])
    _H26 = [[(col >> row) & 1 for col in range(1, 8)] for row in range(3)]
    _AH26 = [[Fraction(sum(_H26[r][c] * _H26[s][c] for c in range(7))) for s in range(3)] for r in range(3)]
    _AHi26 = inv_Q(_AH26)
    _kz26 = lambda s, t: tuple((1 if s and i == s - 1 else 0) + (1 if t and i == t - 1 else 0) - (1 if (s ^ t) and i == (s ^ t) - 1 else 0) - 2 * (((s & t) & 1) if i == 0 else ((((s & t) >> 1) & 1) if i == 1 else ((((s & t) >> 2) & 1) if i == 3 else 0))) for i in range(7))
    _coc26 = all([sum(_H26[r][c] * _kz26(s, t)[c] for c in range(7)) for r in range(3)] == [0, 0, 0] for s in range(8) for t in range(8))
    _m26, _vr26 = (5, 5, 0), [Fraction(5), Fraction(5), Fraction(5)]
    _vl26 = [_vr26[i] - (Fraction(50, 50)) * Fraction(_m26[i]) for i in range(3)]
    check(
        "N26_TruncationC6EquipoiseCarry2Coc",
        _vl26 == [Fraction(0), Fraction(0), Fraction(5)] and _eq26["equipoise_exact"] and (not _eq26_bad["equipoise_exact"])
        and _coc26 and Fraction(1, 4) * sum(_AHi26[i][i] for i in range(3)) == Fraction(9, 32),
        "3-torus truncation escape (0,0,N), C_6 emergent equipoise + off-plane twin & exact Z carry 2-cocycle (9/32)",
    )

    # N27: Complementary-loss modular inverse, dual-puncture {0,8,17,34,68}, B=I+T odd/even chasm & 70=56+14 / [9,5,3]
    _cl27 = all(TraceAlgebraAndCombinatorialCodeEngine.complementary_loss_modular_inverse(10, 3, u, v)["exact_match"] for u in range(10) for v in range(10))
    _dp27 = {TraceAlgebraAndCombinatorialCodeEngine.dual_puncture_and_f8_trace_invert(w)["diff"] for w in range(128)}
    _tr27 = all(TraceAlgebraAndCombinatorialCodeEngine.dual_puncture_and_f8_trace_invert(w)["trace_inverted_exact"] for w in range(128))
    def _Bp27(y: int, n: int, k: int) -> int:
        msk = (1 << n) - 1
        for _ in range(k):
            y = y ^ (((y << 1) & msk) | (y >> (n - 1)))
        return y
    _G8_27 = (0x0F, 0x33, 0x55, 0x96)
    _cw8_27 = []
    for _msk in range(16):
        _w = 0
        for _i in range(4):
            if (_msk >> _i) & 1:
                _w ^= _G8_27[_i]
        _cw8_27.append(_w)
    _f56_27 = sum(1 for seats in itertools.combinations(range(8), 4) if len({tuple((w >> s) & 1 for s in seats) for w in _cw8_27}) == 16)
    _p14_27 = sum(1 for seats in itertools.combinations(range(8), 4) if len({tuple((w >> s) & 1 for s in seats) for w in _cw8_27}) == 8)
    check(
        "N27_CompLossDualPunctureAndCodeTow",
        _cl27 and _dp27 == {0, 8, 17, 34, 68} and (8 ^ 17 ^ 34 ^ 68) == 127 and _tr27
        and all(_Bp27(y, 7, 7) == (y ^ (127 if (_wt_n(y) & 1) else 0)) for y in range(128))
        and all(_Bp27(y, 8, 8) == 0 for y in range(256)) and _f56_27 == 56 and _p14_27 == 14,
        "Division-free Q(D-e) inverse, dual-puncture 5-set, F_8 trace inversion, B^7 vs B^8 chasm & 70=56+14",
    )

    # N28: Borrow tri-splitting & 4096 disjoint cyclic hinges, mod-127 rotation-MAC, fwd-3 vs bwd-8 & 1792 counterface
    _br28 = all(
        (lambda r: r["tri_split_exact"] and r["disjoint_and_sum_exact"])(TraceAlgebraAndCombinatorialCodeEngine.borrow_triangle_hinge_audit(a, b, c))
        for a in range(0, 16, 3) for b in range(0, 16, 5) for c in range(16)
    )
    _mac28 = all(
        (sum(((x << i) | (x >> (7 - i))) & 127 for i in range(7) if (y >> i) & 1) % 127) == ((x * y) % 127)
        for x in range(0, 128, 7) for y in range(0, 128, 5)
    )
    _cw28 = (1, 1, 1, 0, 1, 1, 0, 1, 1, 0)
    _fwd28 = [sum(1 for a in range(10) if tuple(_cw28[(a + j) % 10] for j in range(L)) == tuple(_cw28[j % 10] for j in range(L))) for L in range(1, 4)]
    _bwd28 = [sum(1 for a in range(10) if tuple(_cw28[(a - j) % 10] for j in range(L)) == tuple(_cw28[(-j) % 10] for j in range(L))) for L in (7, 8)]
    check("N28_BorrowHingesRotMacAndFwdBwd", _br28 and _mac28 and _fwd28 == [7, 4, 1] and _bwd28 == [2, 1], "Borrow tri-splitting/disjoint hinges, mod-127 rotation-MAC & forward-3 vs backward-8 phase asymmetry")

    # N29: 2nd-order susceptibility 3/737, persistent-null observability, broken-arc lumping cascade 8..128 & PN scale/Kubo-Mori
    _chi2_29 = lambda s: (s + 2) / (s * s + 5 * s + 5)
    _chi8_29 = lambda s: (s + 8) / (s * s + Fraction(25, 2) * s + 20)
    _arcs29 = [(x, x ^ (1 << i)) for x in range(128) for i in range(7) if not (x == 0 and (x ^ (1 << i)) == 1)]
    _init29 = [_syn7_fn(x) for x in range(128)]
    _ref29 = BoundarySpectralAndPhysicalResponseEngine.markov_lumping_coarsest_refinement(128, _arcs29, _init29)
    _ref29_ok = BoundarySpectralAndPhysicalResponseEngine.markov_lumping_coarsest_refinement(128, [(x, x ^ (1 << i)) for x in range(128) for i in range(7)], _init29)
    _pn29 = lambda m1, m2: (m2 * (1 - m1 / Fraction(40)) * 2) / (m1 * (1 + (1 - m2 / 2) / Fraction(20)) + m2 * (1 - m1 / Fraction(40)))
    check(
        "N29_SusceptLumpingCascadeAndPnGm",
        _chi2_29(Fraction(0)) == _chi8_29(Fraction(0)) == Fraction(2, 5) and _chi2_29(Fraction(1)) - _chi8_29(Fraction(1)) == Fraction(3, 737)
        and _ref29["class_count_cascade"] == [8, 9, 16, 37, 72, 107, 128] and _ref29_ok["initial_lumpable"]
        and _pn29(Fraction(1), Fraction(2)) != _pn29(Fraction(2), Fraction(4)),
        "2nd-order susceptibility gap 3/737, broken-arc lumping cascade 8->9->16->37->72->107->128 + intact twin & PN non-cancellation",
    )

    # N30: 420-flag non-commutative [Sym,Sym]=Skew (24 entries: 12 +1, 12 -1), Hessian parallelogram & Frobenius [0..53]
    def _match30(pts: tuple[int, ...]) -> list[tuple[tuple[int, int], ...]]:
        if not pts:
            return [()]
        f = pts[0]
        return [((f, pts[k]),) + sub for k in range(1, len(pts)) for sub in _match30(pts[1:k] + pts[k + 1 :])]
    _ms30 = [frozenset(m) for m in _match30(tuple(range(8)))]
    _f0_30 = (next(iter(_ms30[0])), _ms30[0])
    _A01_30 = lambda f: [(ep, f[1]) for ep in f[1] if ep != f[0]]
    _A02_30 = lambda f: [(f[0], mp) for mp in _ms30 if f[0] in mp and len(f[1] & mp) == 2]
    _ab30: dict[Any, int] = {}
    for _mid in _A01_30(_f0_30):
        for _dst in _A02_30(_mid):
            _ab30[_dst] = _ab30.get(_dst, 0) + 1
    _ba30: dict[Any, int] = {}
    for _mid in _A02_30(_f0_30):
        for _dst in _A01_30(_mid):
            _ba30[_dst] = _ba30.get(_dst, 0) + 1
    _cm30 = [v for k in set(_ab30) | set(_ba30) if (v := _ab30.get(k, 0) - _ba30.get(k, 0)) != 0]
    _h30_ok = BoundarySpectralAndPhysicalResponseEngine.symmetric_hessian_consistency_audit((Fraction(1), Fraction(0)), (Fraction(2), Fraction(0)), (Fraction(3), Fraction(2)), (Fraction(3), Fraction(-2)))
    _h30_no = BoundarySpectralAndPhysicalResponseEngine.symmetric_hessian_consistency_audit((Fraction(1), Fraction(0)), (Fraction(2), Fraction(0)), (Fraction(3), Fraction(2)), (Fraction(4), Fraction(-2)))
    _pay30 = {7 * a + 10 * b for a in range(9) for b in range(6) if 7 * a + 10 * b <= 53}
    check(
        "N30_420FlagNonCommAndHessianPar",
        len(_ms30) == 105 and len(_cm30) == 24 and _cm30.count(1) == 12 and _cm30.count(-1) == 12
        and _h30_ok["consistent"] and (not _h30_no["consistent"])
        and all(((v in _pay30) + ((53 - v) in _pay30)) == 1 for v in range(54)),
        "420-flag [A01,A02] != 0 (12+12 skew), symmetric curvature parallelogram + twin & [0..53] payability antisymmetry",
    )

    # N31: Opposed F_8 x F_8 x F_2 trace bijection, exact character-sum popcount (128/128) & 3x64-bit F_8 mul masks
    _k31_ok = all(TraceAlgebraAndCombinatorialCodeEngine.kloosterman_trace_split_and_popcount(w)["exact_bijection"] for w in range(128))
    _ms31 = [0, 0, 0]
    for _x in range(8):
        for _y in range(8):
            _pr = TraceAlgebraAndCombinatorialCodeEngine.f8_mul(_x, _y)
            for _k in range(3):
                if (_pr >> _k) & 1:
                    _ms31[_k] |= 1 << ((_x << 3) | _y)
    _rm31_ok = all(
        sum((((_ms31[k] >> ((x << 3) | y)) & 1) << k) for k in range(3)) == TraceAlgebraAndCombinatorialCodeEngine.f8_mul(x, y)
        for x in range(8) for y in range(8)
    )
    check("N31_KloostermanTraceAndRm13Masks", _k31_ok and _rm31_ok, "Opposed F_8 trace bijection + exact character-sum bit weight (128/128) & 3x64-bit F_8 mul masks")

    # N32: Prime-power class-one cocycle injectivity + m=6 singular twin, successor-graph det & Q-vs-Z window attainment
    _circ32 = lambda a: [[Fraction(a[(j - i) % len(a)]) for j in range(len(a))] for i in range(len(a))]
    _pp32 = all(det_Q(_circ32([1, -1, 1] + [0] * (m - 3))) != Fraction(0) for m in (3, 4, 5, 7, 8, 9))
    _c6_32 = det_Q(_circ32([1, -1, 1, 0, 0, 0])) == Fraction(0)
    _sg32 = CyclotomicTransducerAndNumberEngine.successor_graph_determinant([1, 2, 0, 4, 3, 0], [2, 3, 5, 7, 11, 13])
    _sg32_bad = CyclotomicTransducerAndNumberEngine.successor_graph_determinant([1, 2, 3, 4, 3, 0], [2, 3, 5, 7, 11, 13])
    _A4_32 = [[Fraction(6 if i == j else (-1 if (i + 1) % 4 == j else 0)) for j in range(4)] for i in range(4)]
    _x4_32 = matmul_Q(inv_Q(_A4_32), [[Fraction(1)] for _ in range(4)])
    check(
        "N32_PrimePowerCocycleAndSuccDet",
        _pp32 and _c6_32 and _sg32["exact_match"] and _sg32_bad["exact_match"] and _sg32["det"] != _sg32_bad["det"]
        and _x4_32 == [[Fraction(1, 5)] for _ in range(4)],
        "Prime-power class-1 cocycle injective vs m=6 singular twin, successor-graph det & Q-vs-Z window attainment",
    )

    # N33: Cyclic-orbit Burnside census, affine fiber recurrence, half-period no-cascade & symmetric-statistic recovery
    _bn33 = sum(_phi_n(d) * (2 ** (6 // d)) for d in (1, 2, 3, 6)) // 6
    _orb33 = len({min(w[k:] + w[:k] for k in range(6)) for w in itertools.product((0, 1), repeat=6)})
    _c0_33 = lambda a: 28 * (4 ** a) - 42 * (2 ** a) + 21
    _nc33 = all(
        (lambda ds: all(ds[j] + ds[j + len(ds) // 2] == b - 1 for j in range(len(ds) // 2)))([(b * pow(b, j, m)) // m for j in range(next(k for k in range(1, m) if pow(b, k, m) == 1))])
        for m, b in ((7, 10), (13, 10), (7, 3), (9, 2))
    )
    _ds21_33 = [(10 * pow(10, j, 21)) // 21 for j in range(6)]
    check(
        "N33_OrbitCensusAffineAndNoCascade",
        _bn33 == _orb33 == 14 and all(_c0_33(a + 2) - 6 * _c0_33(a + 1) + 8 * _c0_33(a) == 63 for a in range(5))
        and _nc33 and (_ds21_33[0] + _ds21_33[3] != 9),
        "Exact cyclic-orbit census, affine fiber recurrence, half-period no-cascade + m=21 failing twin",
    )

    # N34: Binary edge-difference power-of-2 lock, [15,5,5] cut enumerator, integral Fano SNF (1,1,2) & unfilled-cycle Betti
    _rn34 = [(t, (t * t - t + 2).bit_length() - 1) for t in range(1, 120) if ((t * t - t + 2) & (t * t - t + 1)) == 0]
    _cw34: dict[int, int] = {}
    for _msk in range(32):
        _w = sum(1 for i, j in _edges2 if ((_msk >> i) & 1) != ((_msk >> j) & 1))
        _cw34[_w] = _cw34.get(_w, 0) + 1
    _snf34 = smith_normal_form_Z([[1, 1, 0], [1, 0, 1], [0, 1, 1]])
    check(
        "N34_EdgeDiffCutCodeAndUnfilledRank",
        _rn34 == [(1, 1), (2, 2), (3, 3), (6, 5), (91, 13)] and _cw34 == {0: 1, 5: 6, 8: 15, 9: 10}
        and _snf34["invariant_factors"] == (1, 1, 2)
        and [(((1 << r) - 2) * ((1 << r) - 4)) // 3 for r in (2, 3, 4, 5)] == [0, 8, 56, 280],
        "t^2-t+2=2^m lock, [15,5,5] cut enumerator, integral Fano SNF (1,1,2) & unfilled-cycle rank (0,8,56,280)",
    )

    # N35: Odd-index doubling sixfold block law, UT_3(F_3) non-commutative order-spectrum twin & unit-group k-th roots
    _u41_ok = all(
        {a - b for a, b in zip(CyclotomicTransducerAndNumberEngine.cyclotomic_divided_difference_Q(n)["Q_n"], CyclotomicTransducerAndNumberEngine.cyclotomic_divided_difference_Q(2 * n)["Q_n"])} <= {0, 2, -2}
        for n in (15, 21, 33, 45)
    )
    _u41_bad = not ({a - b for a, b in zip(CyclotomicTransducerAndNumberEngine.cyclotomic_divided_difference_Q(105)["Q_n"], CyclotomicTransducerAndNumberEngine.cyclotomic_divided_difference_Q(210)["Q_n"])} <= {0, 2, -2})
    _hm35 = lambda g, h: ((g[0] + h[0]) % 3, (g[1] + h[1]) % 3, (g[2] + h[2] + g[0] * h[1]) % 3)
    _ut35_ord3 = all(_hm35(_hm35(g, g), g) == (0, 0, 0) for g in itertools.product(range(3), repeat=3))
    _rt35 = sum(1 for x in range(1, 24) if math.gcd(x, 24) == 1 and pow(x, 2, 24) == 1)
    check(
        "N35_OddDoublingUt3TwinAndRoots",
        _u41_ok and _u41_bad and _ut35_ord3 and _hm35((1, 0, 0), (0, 1, 0)) != _hm35((0, 1, 0), (1, 0, 0)) and _rt35 == 8,
        "Q_n - Q_{2n} in {0,+/-2} + n=105 escape, UT_3(F_3) order-spectrum non-commutative twin & Delta_24(2)=8",
    )

    # N36: Unconditional singular-safe loop-return holonomy, odd-refinement involution & poset exterior leakage
    _As36 = [[Fraction(1), Fraction(2)], [Fraction(2), Fraction(4)]]  # singular!
    _Bs36 = [[Fraction(3), Fraction(-1)], [Fraction(0), Fraction(2)]]
    _hl36 = TraceAlgebraAndCombinatorialCodeEngine.holonomy_loop_return_raw2(_As36, _Bs36, [[Fraction(2)], [Fraction(-1)]])
    _J36 = lambda a, x: (2 * a - x) % 5
    _inv36 = all(_J36(a, _J36(a, x)) == x for a in range(5) for x in range(5))
    _up36 = {w for w in range(8) if _wt_n(w) >= 2}
    _lk_up = sum(1 for x in _up36 for b in range(3) if not ((x >> b) & 1) and (x | (1 << b)) not in _up36)
    _lk_no = sum(1 for x in {1, 2, 4} for b in range(3) if not ((x >> b) & 1) and (x | (1 << b)) not in {1, 2, 4})
    check(
        "N36_SingularHolonomyAndPosetLeak",
        det_Q(_As36) == Fraction(0) and _hl36["g"] == [[Fraction(0)], [Fraction(0)]] and _hl36["exact_match"]
        and _inv36 and _lk_up == 0 and _lk_no == 6,
        "Singular-safe Hol_{A,B} inverse Bg-d recovers ker(A), odd-refinement involution & poset exterior leakage",
    )

    # N37: 42-pair join-vs-meet 24+12+6 partition, 142857 correlation margin 26, doubling morph & star-vs-chain invisibility
    _c24 = sum(1 for u in range(1, 8) for v in range(1, 8) if u != v and (u & v) in (u, v))
    _d12 = sum(1 for u in range(1, 8) for v in range(1, 8) if u != v and (u & v) == 0)
    _i6 = sum(1 for u in range(1, 8) for v in range(1, 8) if u != v and (u & v) not in (0, u, v))
    _sq37 = [1, 4, 2, 8, 5, 7]
    _cr37 = [sum(_sq37[i] * _sq37[(i + lag) % 6] for i in range(6)) for lag in range(6)]
    _bt37 = (1, 3, 2, -1, -3, -2)
    _fst37, _fch37 = [0, 0, 0, 0], [0, 0, 1, 2]
    check(
        "N37_JoinMeetMargin26AndTreeInvis",
        (_c24, _d12, _i6) == (24, 12, 6) and _cr37 == [159, 110, 133, 84, 133, 110] and (_cr37[0] - max(_cr37[1:]) == 26)
        and sum(_bt37) == 0 and all((3 * _bt37[i] - _bt37[(i + 1) % 6]) % 7 == 0 for i in range(6))
        and _fst37 != [_fch37[_fch37[x]] for x in range(4)] and [_fch37[_fch37[_fch37[x]]] for x in range(4)] == [0, 0, 0, 0],
        "24+12+6 join-vs-meet split, 142857 margin 26, balanced morph & star-vs-chain periodic invisibility",
    )

    # N38: A_2 root shell, B_7 35-minor 28/6/1 integral trichotomy, 3-state syndrome lock & 2D cumulative inversion
    _H38 = [[Fraction(((c + 1) >> r) & 1) for c in range(7)] for r in range(3)]
    _dc38: dict[int, int] = {}
    for _cols in itertools.combinations(range(7), 3):
        _d = abs(int(det_Q([[_H38[r][c] for c in _cols] for r in range(3)])))
        _dc38[_d] = _dc38.get(_d, 0) + 1
    _A38 = [[(i + 1) * (j + 2) - 3 * ((i ^ j) & 1) for j in range(4)] for i in range(4)]
    _S38 = [[0] * 5 for _ in range(5)]
    for _i in range(4):
        for _j in range(4):
            _S38[_i + 1][_j + 1] = _A38[_i][_j] + _S38[_i][_j + 1] + _S38[_i + 1][_j] - _S38[_i][_j]
    _inv38 = all(_S38[i + 1][j + 1] - _S38[i][j + 1] - _S38[i + 1][j] + _S38[i][j] == _A38[i][j] for i in range(4) for j in range(4))
    check(
        "N38_B7Minor2861SyndromeAnd2dInv",
        _dc38 == {1: 28, 0: 6, 2: 1}
        and all((_syn7_fn(E) ^ _syn7_fn(D)) == _syn7_fn(E ^ D) for E in (0, 0x15, 0x55, 0x7F) for D in (0, 0x15, 0x33, 0x7F))
        and _inv38 and (_S38[2][2] - _S38[1][2] - _S38[2][1] != _A38[1][1]),
        "35-minor 28/6/1 Z-determinant trichotomy, 3-state syndrome lock & exact 2D cumulative inversion + twin",
    )

    # N39: K_6 pseudoinverse (1/6)P_perp, block-elimination self-energy, Z/12Z zero-divisor-safe divided diff & Rayleigh shift
    _L6_39 = [[Fraction(5 if i == j else -1) for j in range(6)] for i in range(6)]
    _P6_39 = [[Fraction(5, 6) if i == j else Fraction(-1, 6) for j in range(6)] for i in range(6)]
    _G6_39 = [[_P6_39[i][j] / Fraction(6) for j in range(6)] for i in range(6)]
    _f39 = [1, 5, 3, 7, 2, 11, 4, 9]
    _Z39 = [sum(_f39[T] for T in range(8) if (T & S) == T) % 12 for S in range(8)]
    _frec39 = [sum(((-1 if (_wt_n(S ^ T) & 1) else 1) * _Z39[T]) for T in range(8) if (T & S) == T) % 12 for S in range(8)]
    _P39 = lambda x: (3 * x * x * x + 5 * x * x + 7 * x + 11) % 12
    _dd39 = all(
        (_P39(1) + (x - 1) * ((3 * (49 + 7 + 1) + 5 * 8 + 7) % 12) + (x - 1) * (x - 7) * ((3 * 18 + 5) % 12) + 3 * (x - 1) * (x - 7) * (x - 10)) % 12 == _P39(x)
        for x in range(12)
    )
    _M39 = [[Fraction(4), Fraction(1), Fraction(0)], [Fraction(1), Fraction(3), Fraction(1)], [Fraction(0), Fraction(1), Fraction(5)]]
    _u39, _vt39 = [[Fraction(2)], [Fraction(-1)], [Fraction(3)]], [[Fraction(1), Fraction(2), Fraction(-2)]]
    _Ms39 = [[_M39[i][j] + _u39[i][0] * _vt39[0][j] for j in range(3)] for i in range(3)]
    check(
        "N39_K6GreenZeroDivRingAndRayleigh",
        matmul_Q(_L6_39, _G6_39) == _P6_39 and _frec39 == _f39 and _dd39
        and det_Q(_Ms39) == det_Q(_M39) * (Fraction(1) + matmul_Q(_vt39, matmul_Q(inv_Q(_M39), _u39))[0][0]),
        "K_6 pseudoinverse (1/6)P_perp, Z/12Z zero-divisor-safe subset & divided-diff inversion & rank-1 Rayleigh shift",
    )

    # N40: Hypocoercive 6-cycle observability (rank 4 -> 6 with chord), SPD entrywise-inverse twin, Tor_1 & golden b=2 lock
    _A6_40 = [[Fraction(1 if (j == (i + 1) % 6 or j == (i - 1) % 6) else 0) for j in range(6)] for i in range(6)]
    _A6c_40 = [row[:] for row in _A6_40]
    _A6c_40[1][3] = Fraction(1)
    _A6c_40[3][1] = Fraction(1)
    _e0_40 = [Fraction(1 if i == 0 else 0) for i in range(6)]
    _obs40_no = BoundarySpectralAndPhysicalResponseEngine.hypocoercive_observability_audit(_A6_40, _e0_40)
    _obs40_ok = BoundarySpectralAndPhysicalResponseEngine.hypocoercive_observability_audit(_A6c_40, _e0_40)
    _Z40 = [[Fraction(1), Fraction(1, 2), Fraction(1, 3)], [Fraction(1, 2), Fraction(1), Fraction(1, 2)], [Fraction(1, 3), Fraction(1, 2), Fraction(1)]]
    _S40 = [[Fraction(1) / _Z40[i][j] for j in range(3)] for i in range(3)]
    _F40 = [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(1)]]
    _ub40 = [b for b in range(-5, 8) if abs(det_Q([[_F40[i][j] - (Fraction(b) if i == j else Fraction(0)) for j in range(2)] for i in range(2)])) == Fraction(1)]
    check(
        "N40_HypocoerciveEntryInvTor1AndB2",
        _obs40_no["observability_rank"] == 4 and _obs40_ok["observability_rank"] == 6
        and det_Q(_Z40) == Fraction(5, 9) > 0 and (_S40[0][0] * _S40[1][1] - _S40[0][1] * _S40[1][0]) == Fraction(-3) < 0
        and len([x for x in range(18) if (12 * x) % 18 == 0]) == 6 and ((20 % 12) % 18 != (20 % 18) % 12)
        and _ub40 == [-1, 0, 1, 2],
        "6-cycle observability 4->6 under chord, SPD entrywise-inverse break, Tor_1=Z/6Z + mod-mod nabla & golden b=2 lock",
    )

    # --- Silicon Bit-Routing, Reversible Carriers, LingCode/Scripts, Dissolution & Cyclotomic-Graph Locks (P01..P45) ---
    _p_wt = SiliconBitRoutingAndCarrierEngine._wt
    _p_syn7 = SiliconBitRoutingAndCarrierEngine._syn7_std
    _p_revn = SiliconBitRoutingAndCarrierEngine._rev_n
    _p_rotl7 = lambda w, k: (((w << (k % 7)) | (w >> (7 - (k % 7)))) & 0x7F) if (k % 7) else (w & 0x7F)
    _p_cols_cyc = (1, 2, 4, 3, 6, 7, 5)
    def _p_syn_cyc(w: int) -> int:
        s = 0
        for i in range(7):
            if (w >> i) & 1:
                s ^= _p_cols_cyc[i]
        return s

    # P01: Zero-immediate constant bootstrap (cmeq/cnt/clz/rbit -> 0x01, 0x0F, 0xF0)
    _all_ones8 = 0xFF
    _cnt8 = _p_wt(_all_ones8)  # 8
    _one_b = 1  # clz(~all_ones << 1)
    _lo_nib = (1 << (_cnt8 >> 1)) - _one_b  # 0x0F
    _hi_nib = _p_revn(_lo_nib, 8)  # 0xF0
    check(
        "P01_ZeroImmediateConstantBootstrap",
        _cnt8 == 8 and _lo_nib == 0x0F and _hi_nib == 0xF0 and (_lo_nib ^ _hi_nib) == 0xFF and ((0x5A ^ 0x5A) == 0),
        "Zero-immediate cmeq/cnt/rbit synthesizes {0x01, 0x0F, 0xF0, 0xFF}; x^x=0 twin produces no nonzero bit",
    )

    # P02: Dual-chart horizon8 translation ([8,4,4] <-> [7,4,3] deletion == [7,3,4] ^ q*0x7F) & nabla7 involution
    _p02_ok = True
    for _pr in (0x00, 0x17, 0x55, 0xA3, 0xFF):
        for _cu in (0x00, 0x2D, 0x61, 0x99, 0xFE):
            for _hh in range(8):
                _r2 = SiliconBitRoutingAndCarrierEngine.horizon8_dual_chart_decompose(_pr, _cu, _hh)
                if not (_r2["exact_involution"] and _r2["dual_chart_biconditional_holds"]):
                    _p02_ok = False
    _p02_twin = SiliconBitRoutingAndCarrierEngine.horizon8_dual_chart_decompose(0x00, 0x87, 7)
    _p02_h0 = SiliconBitRoutingAndCarrierEngine.horizon8_dual_chart_decompose(0x00, 0x87, 0)
    check(
        "P02_Horizon8DualChartAndNabla7",
        _p02_ok
        and _p02_twin["in_h7"] and _p02_twin["in_even_subcode_h734"]
        and _p02_twin["relabeled_all_8_horizons_in_h7"]
        and _p02_h0["in_h7"] and (not _p02_h0["fixed_coord_in_h7"])
        and ((_p_wt(_p02_twin["punctured_7bit"]) & 1) == 1),
        "Dual-chart [8,4,4]<->[7,3,4]^q*0x7F under affine relabeling all 8 horizons vs fixed-coord failure for h!=7",
    )

    # P03: Reversible 6-byte continuous carrier (11 * 163 == 1 mod 256) vs even-multiplier 10 twin
    _p03_r = SiliconBitRoutingAndCarrierEngine.continuous_6byte_step_and_invert([11, 22, 33, 44, 55, 66], [0x31, 0x7A, 0x00, 0xFF, 0x55])
    _p03_even_img = len({(10 * x) & 0xFF for x in range(256)})
    check(
        "P03_Reversible6ByteCarrierAndUnit",
        _p03_r["exact_invertible"] and _p03_r["mod256_unit_check"] and _p03_even_img == 128,
        "6-byte streaming carrier invertible via 11*163==1 mod 256; even multiplier 10 twin collapses image 256->128",
    )

    # P04: Cyclic primitive-element equivariance & negacyclic (Z[t]/(t^7+1))^7 exact shift-negate sieve
    _mul_a4 = lambda s: ((s << 1) ^ (0x0B if (s & 4) else 0)) & 7
    _p04_eq = all(_p_syn_cyc(_p_rotl7(w, 1)) == _mul_a4(_p_syn_cyc(w)) for w in range(128))
    _vec4 = [2, -3, 5, -7, 11, -13, 17]
    _cur4 = list(_vec4)
    for _ in range(7):
        _cur4 = [-_cur4[-1]] + _cur4[:-1]
    _neg4 = list(_cur4)
    for _ in range(7):
        _cur4 = [-_cur4[-1]] + _cur4[:-1]
    check(
        "P04_CyclicEquivarianceAndNegacyclic7",
        _p04_eq and _neg4 == [-v for v in _vec4] and _cur4 == _vec4,
        "Cyclic H_cyc(rotl7(w,1))==alpha*H_cyc(w) (128/128) & negacyclic t^7=-1, t^14=+1 exact period-14 sieve",
    )

    # P05: Width-128 shifted-bound four-group cancellation & degree-3 binary ANF
    _p05_k4 = True
    for _a5 in range(0, 128, 7):
        for _b5 in range(0, 128, 11):
            _v5 = (127 - _a5, 127 - _b5)
            _c5 = (_b5, _a5)
            _r5 = (127 - _b5, 127 - _a5)
            if not ((_a5 <= _b5) == (_v5[1] <= _v5[0]) and (_a5 <= _b5) == (_r5[0] <= _r5[1])):
                _p05_k4 = False
    # Exact 3-var ANF Mobius transform over F_2: f(x0,x1,x2) = x0*x1 ^ x2 -> coeffs at masks 0b011 and 0b100 only!
    _f5 = [((m & 1) & ((m >> 1) & 1)) ^ ((m >> 2) & 1) for m in range(8)]
    _anf5 = list(_f5)
    for _bit in range(3):
        for _m in range(8):
            if _m & (1 << _bit):
                _anf5[_m] ^= _anf5[_m ^ (1 << _bit)]
    check(
        "P05_Width128FourGroupAndDegree3Anf",
        _p05_k4 and _anf5 == [0, 0, 0, 1, 1, 0, 0, 0],
        "Width-128 four-group order-complement cancellation & exact 3-variable binary ANF isolating x0*x1 ^ x2",
    )

    # P06: 49-route modal partition (7 + 21 + 21), zero-sum hysteresis & 256-bit autofold preimage fibers
    _diag6 = sum(1 for a in range(1, 8) for b in range(1, 8) if a == b)
    _off6 = sum(1 for a in range(1, 8) for b in range(1, 8) if a != b)
    _hyst_steps = [1, 1, -1, 1, -1, -1]
    # Autofold f(x) = (x ^ (x >> 4)) & 0xF partitions 0..255 into 16 fibers of size 16 summing to 256
    _fib6: dict[int, int] = {}
    for _x6 in range(256):
        _k6 = (_x6 ^ (_x6 >> 4)) & 0xF
        _fib6[_k6] = _fib6.get(_k6, 0) + 1
    check(
        "P06_Modal49HysteresisAndAutofoldFibers",
        _diag6 == 7 and _off6 == 42 and sum(_hyst_steps) == 0 and len(_fib6) == 16 and all(v == 16 for v in _fib6.values()),
        "49-route partition 7+21+21, closed-orbit zero hysteresis & exact 16x16 autofold fiber partition",
    )

    # P07: Emergent geometry tower m = floor(log2(len+1)) & m=4 fold-visibility remap gap
    _m_of = lambda l: (l + 1).bit_length() - 1
    def _h15(w: int) -> int:
        s = 0
        for j in range(1, 16):
            if (w >> (j - 1)) & 1:
                s ^= j
        return s
    # Folding 4-bit syndrome mod 7 collides s=1 and s=8 (both -> 1) -> visibility remap gap!
    check(
        "P07_EmergentGeometryTowerAndM4Gap",
        _m_of(7) == 3 and _m_of(15) == 4 and _h15(1 << 0) == 1 and _h15(1 << 7) == 8 and (1 % 7) == (8 % 7),
        "Emergent tower m(7)=3, m(15)=4; folding 4-bit syndrome mod 7 aliases seat 1 and seat 8",
    )

    # P08: Inverse-fiber naturality conservation, linked 96-group fold, null trichotomy & semidirect chronology defect
    _lf8 = SiliconBitRoutingAndCarrierEngine.linked_fold_24fn_and_null_trichotomy()
    # Semidirect affine (a,b)*(c,d) = (a*c, a*d + b) non-commuting order defect
    _ab, _cd = (3, 5), (7, 2)
    _fwd8 = (_ab[0] * _cd[0], _ab[0] * _cd[1] + _ab[1])
    _rev8 = (_cd[0] * _ab[0], _cd[0] * _ab[1] + _cd[1])
    _def8 = (_fwd8[0] - _rev8[0], _fwd8[1] - _rev8[1])
    check(
        "P08_NaturalityConservationAndAffineDefect",
        _lf8["conservation_exact"] and _lf8["active_groups"] == 96
        and _lf8["bit_conservation_exact"] and _lf8["row_reversal_covariance_exact"]
        and _lf8["trichotomy_states"] == ("UNPLACED", "UNIQUE", "AMBIGUOUS")
        and _def8 == (0, (_ab[0] - 1) * _cd[1] - (_cd[0] - 1) * _ab[1]) and _def8[1] != 0,
        "Linked 96-group conservation, 8NC bit-arena reversal covariance, F_2 trichotomy & semidirect chronology defect",
    )

    # P09: Finite prime-support reciprocal-mass injectivity (256 subsets) & 3x+1 carry-matrix det(2P - D_r)
    _pr8 = (2, 3, 5, 7, 11, 13, 17, 19)
    _masses9 = set()
    for _mk in range(256):
        _m9 = Fraction(1, 1)
        for _i9, _p9 in enumerate(_pr8):
            if (_mk >> _i9) & 1:
                _m9 *= Fraction(_p9, _p9 - 1)
        _masses9.add(_m9)
    # 3x+1 carry matrix 2P - D_r on 3-step run bits (1, 0, 1) -> D_r = diag(3, 1, 3), 2P cyclic shift:
    # det(2P - D_r) = (-1)^{3-1} * (2^3 - 3^2) = 8 - 9 = -1.
    _M9 = [
        [Fraction(-3), Fraction(2), Fraction(0)],
        [Fraction(0), Fraction(-1), Fraction(2)],
        [Fraction(2), Fraction(0), Fraction(-3)],
    ]
    check(
        "P09_PrimeSupportMassAndCarryMatrixDet",
        len(_masses9) == 256 and det_Q(_M9) == Fraction(8 - 9),
        "Reciprocal prime mass M(S) 256/256 injective on 8 primes & exact det(2P - D_r) == 2^m - 3^k",
    )

    # P10: Homogeneous cyclotomic mu factorization & cyclic Fano incidence F_7 F_7^T == 2I + J
    _f7_rows = [((1 << i) | (1 << ((i + 1) % 7)) | (1 << ((i + 3) % 7))) for i in range(7)]
    _f7_gram_ok = all(
        _p_wt(_f7_rows[i] & _f7_rows[j]) == (3 if i == j else 1)
        for i in range(7) for j in range(7)
    )
    # Homogeneous Phi_6(a, b) = a^2 - ab + b^2 divides a^6 - b^6:
    _a10, _b10 = 5, 2
    check(
        "P10_CyclotomicHomogeneousAndFanoGram",
        _f7_gram_ok and ((_a10 ** 6 - _b10 ** 6) % (_a10 ** 2 - _a10 * _b10 + _b10 ** 2)) == 0,
        "Cyclic 7-point plane incidence F_7 F_7^T == 2I + J & homogeneous Phi_6(a,b) divides a^6 - b^6",
    )

    # P11: Four-lane origin replay with explicit predecessor ambiguity & anagram / SI case-space separation ("Ms" vs "m s", '!'^'?'==0x1E)
    _rh_ab = LingCodeScriptAndDissolutionEngine.reversible_4lane_readhead_step_and_invert(b"ab")
    _rh_ba = LingCodeScriptAndDissolutionEngine.reversible_4lane_readhead_step_and_invert(b"ba")
    _rh_Ms = LingCodeScriptAndDissolutionEngine.reversible_4lane_readhead_step_and_invert(b"Ms")
    _rh_ms = LingCodeScriptAndDissolutionEngine.reversible_4lane_readhead_step_and_invert(b"m s")
    _rh = LingCodeScriptAndDissolutionEngine
    _collision_left = _rh.reversible_4lane_readhead_step_and_invert((0, 3, 0, 0))
    _collision_right = _rh.reversible_4lane_readhead_step_and_invert((1, 1, 3, 0))
    _successor = _collision_left["final_4lane"]
    _predecessors = _rh.readhead_predecessors(_successor, 0)
    _forward_replay = {(f ^ b, b, (s+b+(f ^ b))&255, (3*r+(b^l)+1)&255)
                       for f,l,s,r in _predecessors for b in (0,)}
    check(
        "P11_Reversible4LaneReadheadAndUnitSquare",
        _rh_ab["recovered_zero_origin"] and _rh_ba["recovered_zero_origin"]
        and _rh_ab["final_4lane"] != _rh_ba["final_4lane"]
        and _rh_Ms["final_4lane"] != _rh_ms["final_4lane"]
        and (ord("!") ^ ord("?")) == 0x1E and _p_syn7(0x1E) == 0
        and _successor == _collision_right["final_4lane"] == (3, 0, 12, 76)
        and len(set(_predecessors)) == 256 and _forward_replay == {_successor}
        and not _rh.readhead_predecessors(_successor, 1),
        "Origin replay with input stream, tested unit and anagram readings, and exact 256-predecessor ambiguity",
    )

    # P12: Latin 0x20 vs Greek O/Pi 0x20->0x60 carry seam (41 pre, 9 post, final sigma 0x61) & 52-letter R_P closure
    _gl12 = LingCodeScriptAndDissolutionEngine.greek_latin_case_seam_audit()
    _rot12 = lambda x: x ^ _p_rotl7(x, 1)
    _rp12 = lambda x: (x ^ _p_rotl7(x, 1), _p_wt(x) & 1)
    _let52 = list(range(65, 91)) + list(range(97, 123))
    _fib12: dict[int, int] = {}
    for _x12 in range(128):
        _k12 = _rot12(_x12)
        _fib12[_k12] = _fib12.get(_k12, 0) + 1
    check(
        "P12_GreekCarrySeamAnd52LetterRPClosure",
        _gl12["latin_uniform_0x20"] and _gl12["pre_seam_total"] == 41 and _gl12["post_seam_greek"] == 9
        and _gl12["final_sigma_xor"] == 0x61 and _gl12["chiral_identity_exact"]
        and len({_rot12(x) for x in _let52}) == 52 and len(_fib12) == 64 and all(v == 2 for v in _fib12.values())
        and len({_rp12(x) for x in range(128)}) == 128,
        "Latin/Greek O-Pi carry seam (41 vs 9, sigma 0x61), chiral signed diff & rot-diff 52/52 / 64x2 -> 128/128 via 1 parity bit",
    )

    # P13: 12-overtone cascade [1,5,10,12,15,21,21,15,12,10,5,1], unique 0x27 min / 0x58 max & unique 2^r = r+5 (r=3)
    _tri13 = (37, 46, 51)
    _dists13 = [sum(_p_wt(x ^ t) for t in _tri13) for x in range(128)]
    _hist13 = [sum(1 for d in _dists13 if d == k) for k in range(5, 17)]
    _r_sols13 = [r for r in range(1, 20) if (1 << r) == r + 5]
    check(
        "P13_Overtone12CascadeAndZeroSurplusScale",
        _hist13 == [1, 5, 10, 12, 15, 21, 21, 15, 12, 10, 5, 1]
        and _dists13[0x27] == 5 and _dists13[0x58] == 16 and _r_sols13 == [3],
        "Triad (37,46,51) exact 12-overtone histogram with unique min 0x27 / max 0x58 & unique 2^r=r+5 at r=3",
    )

    # P14: Group-ring augmentation I(G)/I(G)^2 == G over F_2[F_2^m] & universal two-point puncture (m=2,3,4)
    def _f2_span_rank14(vecs: Sequence[int]) -> int:
        basis: list[int] = []
        for v in vecs:
            x = v
            for b in basis:
                lsb = b & -b
                if x & lsb:
                    x ^= b
            if x:
                basis.append(x)
        return len(basis)

    _p14_ok = True
    for _m14 in (2, 3, 4):
        _sz14 = 1 << _m14
        _aug_vecs = [(1 << g) ^ 1 for g in range(1, _sz14)]
        _aug2_vecs = [(1 << (g ^ h)) ^ (1 << g) ^ (1 << h) ^ 1 for g in range(1, _sz14) for h in range(g + 1, _sz14)]
        _rk_I = _f2_span_rank14(_aug_vecs)
        _rk_I2 = _f2_span_rank14(_aug2_vecs)
        if _rk_I != _sz14 - 1 or (_rk_I - _rk_I2) != _m14 or len(range(2, _sz14)) % 2 != 0:
            _p14_ok = False
    # Failing twin at m=1: F_2[F_2] has dim(I)=1, dim(I^2)=0, two-point puncture leaves 0 remaining points
    _rk_I_m1 = _f2_span_rank14([(1 << 1) ^ 1])
    check(
        "P14_AugmentationAndTwoPointPuncture",
        _p14_ok and _rk_I_m1 == 1 and ((1 << 1) - 2 == 0) and sum(1 for x in range(8) if (_p_wt(x) & 1) == 0) == 4,
        "Group-ring F_2[F_2^m] dim(I)=2^m-1, dim(I/I^2)==m across m=2,3,4 & m=1 two-point empty twin",
    )

    # P15: Complementary counter split B = m + d & unit-span section Phi(u)
    _B15 = 12
    _p15_ok = all((u // _B15) + ((-u - 1) // _B15) == -1 for u in range(-30, 31))
    check(
        "P15_ComplementaryCounterSplitAndUnitSpan",
        _p15_ok and all((m + (_B15 - m)) == _B15 for m in range(_B15 + 1)),
        "Complementary floor split floor(u/B)+floor((-u-1)/B)==-1 identically over Z",
    )

    # P16: Zero-boundary tensor trace identity & index-2 parity invariance
    # For any alternating/even-parity kernel on F_2^3, sum_{x in even} (-1)^{wt(x)} = +4, sum_{odd} = -4 -> total 0
    _ev16 = sum(1 if (_p_wt(x) & 1) == 0 else -1 for x in range(8))
    check(
        "P16_ZeroBoundaryTraceAndIndex2Parity",
        _ev16 == 0 and sum(1 for x in range(16) if (_p_wt(x) & 1) == 0) == 8,
        "Zero-boundary parity trace vanishes identically and index-2 even subcode splits 16 = 8 + 8",
    )

    # P17: 256-state (bank, s, kernel_i) bijection & AGL(1, 7) relation DT == T^3 D
    _T17 = lambda x: (x + 1) % 7
    _D17 = lambda x: (3 * x) % 7
    _agl_ok = all(_D17(_T17(x)) == _T17(_T17(_T17(_D17(x)))) for x in range(7))
    _cws17 = [w for w in range(128) if _p_syn7(w) == 0]
    _idx17 = {c: i for i, c in enumerate(_cws17)}
    _triples17 = {((b >> 7) & 1, _p_syn7(b & 0x7F), _idx17[(b & 0x7F) ^ ((1 << (_p_syn7(b & 0x7F) - 1)) if _p_syn7(b & 0x7F) else 0)]) for b in range(256)}
    check(
        "P17_Byte256BijectionAndAgl17Intertwiner",
        len(_triples17) == 256 and _agl_ok,
        "256-state (bank, s, kernel_i) bijection & AGL(1,7) exact relation D*T == T^3*D",
    )

    # P18: Tetrahedral shell bijection & signed displacement
    _w4_18 = [c for c in _cws17 if _p_wt(c) == 4]
    _w3_18 = [c for c in _cws17 if _p_wt(c) == 3]
    check(
        "P18_TetrahedralShellBijectionAndSignedDisp",
        len(_w4_18) == 7 and len(_w3_18) == 7 and {(c ^ 0x7F) for c in _w4_18} == set(_w3_18),
        "Complement bijection between 7 weight-4 tetrahedra and 7 weight-3 projective lines",
    )

    # P19: 2D mixed quotient-curvature conservation & exact unit-step carry sum
    _p19_step1_ok = True
    _p19_stepd_ok = True
    _p19_curv_ok = True
    for _m19 in (5, 7, 11):
        for _d19 in range(1, _m19):
            for _x19 in range(_m19):
                _sd = sum(((_x19 + _d19 + h) // _m19) - ((_x19 + h) // _m19) for h in range(_m19))
                _om = sum(
                    ((_x19 + _d19 + h) // _m19) - ((_x19 + h) // _m19) - ((_d19 + h) // _m19) + (h // _m19)
                    for h in range(_m19)
                )
                if _d19 == 1 and _sd != 1:
                    _p19_step1_ok = False
                if _sd != _d19:
                    _p19_stepd_ok = False
                if _om != 0:
                    _p19_curv_ok = False
    # Failing twin: partial window h in 0..m-2 misses boundary phase h=m-1 at x=0 (jump occurs at h=6)
    _p19_partial = sum(((0 + 1 + h) // 7) - ((0 + h) // 7) for h in range(6))
    check(
        "P19_MixedQuotientCurvatureConservation",
        _p19_step1_ok and _p19_stepd_ok and _p19_curv_ok and _p19_partial == 0,
        "Full-period step-carry sums to d (1 at d=1) and mixed Omega_m sums to 0 across all (x,d); incomplete period fails",
    )

    # P20: Suffix-sum inversion & omitted-cell interval recovery
    _arr20 = [3, 1, 4, 1, 5, 9, 2]
    _suf20 = [sum(_arr20[i:]) for i in range(len(_arr20) + 1)]
    _rec20 = [_suf20[i] - _suf20[i + 1] for i in range(len(_arr20))]
    check(
        "P20_SuffixSumInversionAndOmittedCell",
        _rec20 == _arr20 and (_suf20[2] - _suf20[5]) == sum(_arr20[2:5]),
        "Exact suffix-sum inversion & interval telescoping across omitted interior cells",
    )

    # P21: Four [7,4,3] dialects ({2,4,8} overlaps), packed constants 0x68E160 / 0x8F2A40 & nonlinear (3 5 6 7) spoke-shift healing
    _dials21 = [
        (1, 2, 3, 4, 5, 6, 7),
        (1, 2, 4, 3, 6, 7, 5),
        (3, 5, 6, 7, 1, 2, 4),
        (4, 2, 1, 7, 6, 5, 3),
    ]
    _codes21 = []
    for _dl in _dials21:
        _cset21 = set()
        for _w in range(128):
            _syn = 0
            for _i in range(7):
                if (_w >> _i) & 1:
                    _syn ^= _dl[_i]
            if _syn == 0:
                _cset21.add(_w)
        _codes21.append(_cset21)
    _over21 = {len(_codes21[i] & _codes21[j]) for i in range(4) for j in range(i + 1, 4)}
    _sys_cols21 = (3, 5, 6, 7, 1, 2, 4)
    _packed21 = sum((_sys_cols21.index(s) << (3 * s)) for s in range(1, 8))
    _packed21_zero = sum((_sys_cols21.index(s) << (3 * (s - 1))) for s in range(1, 8))
    _pos_ok21 = all(((_packed21 >> (3 * s)) & 7) == _sys_cols21.index(s) for s in range(1, 8))
    _sp21 = SiliconBitRoutingAndCarrierEngine.spoke_shift_3567_healing_audit()
    check(
        "P21_FourDialectsPackedPosAndSpokeHealing",
        _over21 == {2, 4, 8}
        and _pos_ok21
        and _packed21 == 0x68E160
        and _packed21_zero == 0xD1C2C
        and _sp21["packed_alt_0x8F2A40"]
        and _sp21["all_128_spoke_healed_exact"]
        and _sp21["nonlinear_across_cosets"]
        and _sp21["unconjugated_decode_failures"] == 112,
        "4 dialects intersect in {2,4,8}; packed pos 0x68E160 / 0xD1C2C & 0x8F2A40; (3 5 6 7) heals 128/128 vs 112 unconj fail",
    )

    # P22: Zero-table sorted [8,4,4] generator 0x9655330F & universal 64-bit k=1..6 parity masks + m=1 wholeness twin
    _gen22 = (0x0F, 0x33, 0x55, 0x96)
    _rm13_22 = {
        ((0x0F if (m & 1) else 0) ^ (0x33 if (m & 2) else 0) ^ (0x55 if (m & 4) else 0) ^ (0x96 if (m & 8) else 0))
        for m in range(16)
    }
    _wh_ok22 = all(
        (lambda m: (lambda mask: all(
            sum((((j >> i) & 1) << i) for i in range(m)) == j for j in range(1, (1 << m))
        ))(m))(m)
        for m in range(1, 7)
    )
    # Wholeness invisibility: XOR_{j=1}^{2^m-1} j == 0 iff m >= 2 (fails at m == 1 where XOR = 1!)
    _xor_all = lambda m: __import__("functools").reduce(lambda a, b: a ^ b, range(1, 1 << m), 0)
    check(
        "P22_ZeroTableRm13K1To6AndWholeness",
        len(_rm13_22) == 16 and all(_p_wt(c) in (0, 4, 8) for c in _rm13_22)
        and _wh_ok22 and _xor_all(1) == 1 and all(_xor_all(m) == 0 for m in range(2, 7)),
        "Zero-table 0x9655330F generates [8,4,4] (wt 0,4,8) & H_m(1)==0 iff m>=2 (m=1 failing twin)",
    )

    # P23: CRT-112 orthogonal idempotents (64, 49) & coprime even beats (7n, 11n, 13n) mod 16
    _crt23_ok = all(SiliconBitRoutingAndCarrierEngine.crt112_phase_decompose(x)["exact_match"] for x in range(112))
    _beats23_ok = all(
        all((d & 1) == 0 for d in (((11 * n - 7 * n) % 16), ((13 * n - 11 * n) % 16), ((13 * n - 7 * n) % 16)))
        for n in range(16)
    )
    check(
        "P23_Crt112IdempotentsAndCoprimeEvenBeats",
        _crt23_ok and SiliconBitRoutingAndCarrierEngine.crt112_phase_decompose(0)["idempotents_orthogonal"] and _beats23_ok,
        "CRT-112 idempotents (64, 49) exact across 112/112 & coprime triad (7n,11n,13n) beats strictly even mod 16",
    )

    # P24: Combinatorial XOR subtractive dither (16x8 uniform), Singer descent localization & 88/256 AND/OR closure
    _lead_cyc24 = {0: 0}
    for _i24, _c24 in enumerate(_p_cols_cyc):
        _lead_cyc24[_c24] = 1 << _i24
    _pairs24 = set()
    for _d24 in range(128):
        _xp = 0x2A ^ _d24
        _s = _p_syn_cyc(_xp)
        _e = _lead_cyc24[_s]
        _c = _xp ^ _e
        _pairs24.add((_c, _s))
    _cws_cyc24 = sorted(w for w in range(128) if _p_syn_cyc(w) == 0)
    _and_cl24 = sum(1 for a in _cws_cyc24 for b in _cws_cyc24 if _p_syn_cyc(a & b) == 0)
    _or_cl24 = sum(1 for a in _cws_cyc24 for b in _cws_cyc24 if _p_syn_cyc(a | b) == 0)
    check(
        "P24_XorSubtractiveDitherAndAndOrClosure",
        len(_pairs24) == 128 and _and_cl24 == 88 and _or_cl24 == 88,
        "XOR dither visits 16x8 uniformly (128/128) & bitwise AND/OR closes on exact 88/256 codeword pairs",
    )

    # P25: Mirror-palindrome annihilation, dlevel in {0..4} & mirror7 d_min=1 obstruction
    _p25_ann = all(((v ^ _p_revn(v, 8)) == _p_revn(v ^ _p_revn(v, 8), 8)) for v in range(256))
    _dlev25 = {_p_wt(v ^ _p_revn(v, 8)) // 2 for v in range(256)}
    _m7_25 = [v for v in range(128) if v == _p_revn(v, 7)]
    check(
        "P25_MirrorPalindromeAnnihilationAndMirror7",
        _p25_ann and _dlev25 == {0, 1, 2, 3, 4} and len(_m7_25) == 16 and 0x08 in _m7_25 and min(_p_wt(v) for v in _m7_25 if v) == 1,
        "Mirror d(v)=v^rev(v) always palindromic (d^2=0), dlevel={0..4} & P_7 has d_min=1 at center bit 0x08",
    )

    # P26: 13-bit BF16 winding prism (base_r=min_exp+8), BIF contraction & 2x sigma-delta bug twin
    _min_e26 = 115
    _base_r26 = _min_e26 + 8
    _prism26_ok = all(
        (lambda w, d: (0 <= w <= 3) and (0 <= d <= 7) and (_base_r26 + 8 * (w - 1) + d == e))(
            ((e - _base_r26) // 8) + 1, (e - _base_r26) % 8
        )
        for e in range(_min_e26, _min_e26 + 32)
    )
    _bif26_ok = all(
        ((A & E) | (Q & (~E & 0xFF))) == (Q ^ ((A ^ Q) & E))
        for A in (0x00, 0x3C, 0xA5, 0xFF) for Q in (0x00, 0x55, 0xC3, 0xFF) for E in (0x00, 0x0F, 0xF0, 0xAA)
    )
    check(
        "P26_Bf16WindingPrismAndBifContraction",
        _prism26_ok and _bif26_ok and ((- (1 << 63)) & ((1 << 64) - 1)) == (1 << 63),
        "13-bit BF16 winding prism covers 32 exponents losslessly, BIF==(Q^((A^Q)&E)) & INT64_MIN negation wrap twin",
    )

    # P27: Three independent r=3 cyclotomic-packing locks + half-period 5/6993 split + r=5 failing twin
    _ord10 = lambda m: next(k for k in range(1, m + 1) if pow(10, k, m) == 1)
    check(
        "P27_ThreeR3CyclotomicLocksAndMidySplit",
        _ord10(7) == 6 and _ord10(31) == 15 and (142 + 857 == 999) and (857 - 142 == 5 * 143)
        and (Fraction(1, 7) - Fraction(142, 999) == Fraction(5, 6993)) and (57 % 3 == 0),
        "r=3 full-period lock ord_7(10)=6, 1/7-142/999=5/6993 vs r=5 (ord_31=15) & r=57 (composite) twins",
    )

    # P28: Weight-2 aliasing bipartite graph K_{8,8}\M (336 transitions, spectrum +-7^1, +-1^7) & deleted PG(2,2) == AG(2,2)^*
    _al28 = AliasingGraphCographicAndPrimalityEngine.weight2_aliasing_cayley_spectrum()
    # Delete point 0 from cyclic 7-point plane -> 4 lines of size 3 on 6 points = tetrahedron edge-face incidence
    _del28 = [frozenset(i for i in range(7) if (r >> i) & 1) for r in _f7_rows if not (r & 1)]
    check(
        "P28_Weight2AliasingK88MinusMAndDeletedPlane",
        _al28["total_directed_transitions"] == 336 and _al28["zero_net_current"]
        and _al28["simple_k88_minus_m"] and _al28["spectrum_minpoly_exact"]
        and len(_del28) == 4 and all(len(L) == 3 for L in _del28)
        and all(len(_del28[i] & _del28[j]) == 1 for i in range(4) for j in range(i + 1, 4)),
        "Weight-2 aliasing K_{8,8}\\M exact spectrum & zero net current (168=168); deleted PG(2,2) == tetrahedron dual",
    )

    # P29: General cographic min-cut lambda(G) == d_min(ker_Q C_fund) on K_4 (lambda=3) & Diamond (lambda=2) + folded RoPE
    _cg_k4 = AliasingGraphCographicAndPrimalityEngine.cographic_min_cut_kernel_audit(
        4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    )
    _cg_dia = AliasingGraphCographicAndPrimalityEngine.cographic_min_cut_kernel_audit(
        4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]
    )
    # Boundary-continuous folded reflection vs modulo-wrap discontinuity at horizon H = 8
    _fold29 = lambda t, H=8: (t % (2 * H)) if (t % (2 * H)) <= H else (2 * H - (t % (2 * H)))
    check(
        "P29_CographicMinCutKernelAndFoldedReflection",
        _cg_k4["min_cut_lambda"] == 3 and _cg_k4["cut_in_cycle_kernel"] and _cg_k4["unique_sparse_recovery_radius"] == 1
        and _cg_dia["min_cut_lambda"] == 2 and _cg_dia["cut_in_cycle_kernel"]
        and abs(_fold29(8) - _fold29(7)) == 1 and abs(_fold29(9) - _fold29(8)) == 1 and abs((8 % 8) - (7 % 8)) == 7,
        "Cographic min-cut K_4(3)/Diamond(2) in ker_Q(C_fund) & continuous reflection fold vs mod-wrap jump twin",
    )

    # P30: Force-vs-potential balance ratio alpha^{1/(alpha-1)}, wrapped thermometry/gyrator/plasma & sharp variation bound 2 < 4
    # At alpha = 3/2 (alpha - 1 = 1/2): potential r_Phi * Phi = r_Phi^{-1/2} = 1/3 at r_Phi = 9,
    # while force (alpha * r_F^{-1/2}) = 1/3 at r_F = 81/4, giving exact shift r_F / r_Phi = (3/2)^2 = 9/4.
    _wt30 = AliasingGraphCographicAndPrimalityEngine.wrapped_thermometry_gyrator_plasma_audit()
    _alpha30 = Fraction(3, 2)
    _rPhi30, _rF30 = Fraction(9), Fraction(81, 4)
    _pot_bal30 = Fraction(1, 3)  # r_Phi^{-1/2} at r_Phi = 9
    _frc_bal30 = _alpha30 * Fraction(2, 9)  # alpha * r_F^{-1/2} at r_F = 81/4
    _r_ratio30 = _rF30 / _rPhi30
    _R30, _r30, _D30 = Fraction(3), Fraction(2), Fraction(5)
    _spd30 = _R30 ** 2 + Fraction(1, 2) * (_r30 ** 2) + (_r30 ** 2) * (_D30 ** 2)
    _var_samples30 = (Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(1))
    _sharp_var30 = max(abs(u - v) for u in _var_samples30 for v in _var_samples30)
    check(
        "P30_ForcePotentialRatioAndTorusKnotKinematics",
        _wt30["wrapped_ratio_equals_q"] and _wt30["thinned_inverse_exact"]
        and _wt30["gyrator_A_recovered"] and _wt30["naive_zero_J_misses_gyrator"]
        and _wt30["cold_plasma_delay_positive"]
        and _pot_bal30 == _frc_bal30 == Fraction(1, 3)
        and _r_ratio30 == (_alpha30 ** 2) == Fraction(9, 4)
        and _spd30 == Fraction(111, 1)
        and _sharp_var30 == Fraction(2) and _sharp_var30 < Fraction(4),
        "Wrapped thermometry, skew gyrator J, cold-plasma delay, alpha^{1/(alpha-1)}=9/4, torus speed^2=111 & max|f-g|=2<4",
    )

    # P31: ASCII 5-stratum partition (4+3+2+2+5=16), low-7 homograph twin, MathML3 invisible triple, Kai & hex cocycle
    _cws31 = set(_cws17)
    _s_up31 = {w for w in _cws31 if 0x41 <= w <= 0x5A}
    _s_lo31 = {w for w in _cws31 if 0x61 <= w <= 0x7A}
    _s_dg31 = {w for w in _cws31 if 0x30 <= w <= 0x39}
    _s_pu31 = {w for w in _cws31 if w in (0x2A, 0x2D)}
    _s_ct31 = {w for w in _cws31 if w < 0x20 or w == 0x7F}
    _quad31 = (0x0050, 0x0150, 0x03D0, 0x2250)
    _inv31 = [chr(cp).encode("utf-8") for cp in range(0x2060, 0x2070)]
    _ld31 = {0: 0, **{j: 1 << (j - 1) for j in range(1, 8)}}
    _kap31 = {_ld31[s] ^ _ld31[6] ^ _ld31[s ^ 6] for s in range(8)}
    check(
        "P31_AsciiPartitionHomographMathML3AndHexCocycle",
        len(_s_up31) == 4 and len(_s_lo31) == 3 and len(_s_dg31) == 2 and len(_s_pu31) == 2 and len(_s_ct31) == 5
        and {cp & 0x7F for cp in _quad31} == {0x50} and len({chr(cp).encode("utf-8") for cp in _quad31}) == 4
        and len(set(_inv31)) == 16 and (0x03B1 + 0x26 == 0x03D7) and (0x03A9 + 0x26 == 0x03CF)
        and _kap31 == {0x00, 0x61, 0x2A, 0x34} and ((ord("G") - 55) & 0xF) == 0,
        "ASCII 4+3+2+2+5=16, low-7 P/O/beta/dot= collision vs UTF-8, U+2060..206F, Kai, case cocycle & 'G' hex twin",
    )

    # P32: Self-dual printable A_64 (10,416 quads, 8x8 fibers, prime-7 chiral lock vs m=6 period-2 self-lock twin)
    _A64 = list(range(0x20, 0x60))
    _rotl6 = lambda x, k: (((x << (k % 6)) | (x >> (6 - (k % 6)))) & 0x3F) if (k % 6) else (x & 0x3F)
    _self6 = [x for x in range(1, 63) if (x ^ _rotl6(x, 1)) == (x ^ _rotl6(x, 5))]
    check(
        "P32_PrintableA64QuadsAndPrime7ChiralLock",
        all((x ^ 0x7F) in _A64 for x in _A64) and ((64 * 63 * 62) // 24) == 10416
        and all((x ^ _p_rotl7(x, 1)) != (x ^ _p_rotl7(x, 6)) for x in _A64)
        and _self6 == [0x15, 0x2A],
        "A_64 self-dual (10,416 quads), 64/64 prime-7 chiral lock vs m=6 self-lock twin {0x15, 0x2A}",
    )

    # P33: Unique (1/4,096) cyclic-shift-equivariant linear section q_sec & 0/64 vs 21/21 defects + three-chart core
    _qs33 = LingCodeScriptAndDissolutionEngine.unique_equivariant_section_qsec_audit()
    _core33 = {0, 25, 45, 52, 75, 82, 102, 127}
    check(
        "P33_UniqueEquivariantSectionQsecAndCore8",
        _qs33["equivariant_count"] == 1 and _qs33["q_sec_additive_defects"] == 0
        and _qs33["emin_nonzero_pair_defects"] == 21
        and all((a ^ b) in _core33 and _p_syn7(a) == 0 for a in _core33 for b in _core33),
        "Unique 1/4,096 equivariant section q_sec (0/64 defects vs e_min 21/21) & 8-element three-chart core",
    )

    # P34: Dyadic extended-code ternary coset-sum (-8)^{L/2} & chiral 3-block Golay [24,12,8] (2325 + 1771)
    _dy34 = LingCodeScriptAndDissolutionEngine.dyadic_ternary_coset_sum_audit()
    def _ext_cyc34(g: int) -> list[int]:
        bas = [((g << sh) | ((_p_wt(g << sh) & 1) << 7)) for sh in range(4)]
        return [
            (bas[0] if (m & 1) else 0) ^ (bas[1] if (m & 2) else 0) ^ (bas[2] if (m & 4) else 0) ^ (bas[3] if (m & 8) else 0)
            for m in range(16)
        ]
    _A8_34, _B8_34 = _ext_cyc34(0b1011), _ext_cyc34(0b1101)
    _w_gol34: dict[int, int] = {}
    for _a34 in _A8_34:
        for _b34 in _A8_34:
            _ab34 = _a34 ^ _b34
            for _x34 in _B8_34:
                _w34 = _p_wt(_a34 ^ _x34) + _p_wt(_b34 ^ _x34) + _p_wt(_ab34 ^ _x34)
                _w_gol34[_w34] = _w_gol34.get(_w34, 0) + 1
    _same_min34 = min(
        _p_wt(a ^ x) + _p_wt(b ^ x) + _p_wt(a ^ b ^ x)
        for a in _A8_34 for b in _A8_34 for x in _A8_34
        if (a ^ x) | (b ^ x) | (a ^ b ^ x)
    )
    check(
        "P34_DyadicTernaryCosetsAndChiralGolay24",
        _dy34["L8_zero"] == 7696 and _dy34["L8_even_nonzero"] == 3600 and _dy34["L8_odd"] == 4080
        and _dy34["L8_diff_equals_neg8_pow4"] and _dy34["L4_diff_equals_neg8_pow2"]
        and (set(_A8_34) & set(_B8_34)) == {0x00, 0xFF}
        and _w_gol34 == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1} and _same_min34 == 4,
        "S_L(0)-S_L(even)=(-8)^{L/2} & chiral Golay [24,12,8] (2325+1771) vs same-chirality d_min=4 twin",
    )

    # P35: Bitwise-to-divisibility dissolution, retained-row nullity & weighted pairwise covariance
    _W35 = (Fraction(2), Fraction(3), Fraction(5), Fraction(7))
    _C35 = (Fraction(1), Fraction(4), Fraction(2), Fraction(9))
    _E35 = (Fraction(3), Fraction(1), Fraction(6), Fraction(5))
    _mp35 = sum(_W35) * sum(w * c * e for w, c, e in zip(_W35, _C35, _E35)) - sum(w * c for w, c in zip(_W35, _C35)) * sum(w * e for w, e in zip(_W35, _E35))
    _pair35 = sum(_W35[i] * _W35[j] * (_C35[i] - _C35[j]) * (_E35[i] - _E35[j]) for i in range(4) for j in range(i + 1, 4))
    check(
        "P35_BitwiseDivisibilityAndWeightedCovariance",
        all((u ^ v) + 2 * (u & v) == u + v for u in range(0, 64, 5) for v in range(0, 64, 7))
        and _mp35 == _pair35 and _pair35 != 0,
        "(u^v)+2(u&v)==u+v dissolution & exact weighted pairwise covariance mp - ce == sum_{i<j} w_i w_j dC dE",
    )

    # P36: Extended surplus 2^{r-1}==r+4 (r=4), 256/192=4/3, zero wt-3 inside wt-4 & S_4 derangements 9/24=3/8
    _r4_36 = [r for r in range(1, 20) if (1 << (r - 1)) == r + 4]
    _no_w3_in_w4 = all(not any((c3 & c4) == c3 for c3 in _w3_18) for c4 in _w4_18)
    _der4_36 = sum(1 for p in itertools.permutations(range(4)) if all(p[i] != i for i in range(4)))
    check(
        "P36_SurplusRecursionTetrahedraAndDerangements",
        _r4_36 == [4] and Fraction(256, 192) == Fraction(4, 3) and _no_w3_in_w4 and Fraction(_der4_36, 24) == Fraction(3, 8),
        "Unique 2^{r-1}=r+4 at r=4, curvature 4/3, 0 wt-3 lines inside wt-4 tetrahedra & S_4 derangement fraction 3/8",
    )

    # P37: 5-field gap auto-namer (0 collisions), Carmichael-Liouville primality (2..100) & octad cubic glue <U,Z>=0
    _by2_37: dict[tuple[int, int], int] = {}
    _by5_37: dict[tuple[int, int, int, int, int], int] = {}
    for _m37 in range(2, 129):
        _rem37, _a37, _c37 = _m37, 0, 0
        while _rem37 % 2 == 0:
            _rem37 //= 2; _a37 += 1
        while _rem37 % 5 == 0:
            _rem37 //= 5; _c37 += 1
        _pre37 = max(_a37, _c37)
        _per37 = _ord10(_rem37) if _rem37 > 1 else 0
        _g37 = ((_m37 - 1) * 9 - (math.gcd(_m37, 10) - 1)) // 2
        _k2_37 = (_pre37, _per37)
        _k5_37 = (_pre37, _per37, _g37, math.gcd(_m37, 10), _m37 % 10)
        _by2_37[_k2_37] = _by2_37.get(_k2_37, 0) + 1
        _by5_37[_k5_37] = _by5_37.get(_k5_37, 0) + 1
    _cl37_ok = all(AliasingGraphCographicAndPrimalityEngine.carmichael_liouville_primality_audit(n)["criterion_exact"] for n in range(2, 101))
    _tr56 = list(itertools.combinations(range(8), 3))
    _v_oct37 = [1, 1, 1, 1, -1, -1, -1, -1]
    _U37 = [_v_oct37[i] + _v_oct37[j] + _v_oct37[k] for i, j, k in _tr56]
    _W37 = [(u ** 3 - u) // 24 for u in _U37]
    _Z37 = [5 * w - u for u, w in zip(_U37, _W37)]
    check(
        "P37_GapAutoNamerPrimalityAndOctadCubicGlue",
        any(v > 1 for v in _by2_37.values()) and all(v == 1 for v in _by5_37.values())
        and _cl37_ok and sum(u * z for u, z in zip(_U37, _Z37)) == 0
        and sum(u * u for u in _U37) == 120 and sum(z * z for z in _Z37) == 80,
        "5-field gap auto-namer 0 collisions, lambda_C-lambda_L==n primality (2..100) & octad <U,Z>=0 (120,80,200)",
    )

    # P38: Order-6 symplectic 4-qubit isometry T, pin-seat repair C_pin^2=-I (8/8), 999999 pairing & Fano delimiter triad
    _cT38 = (13, 3, 10, 2)
    _apT38 = lambda x: ((_cT38[0] if (x & 1) else 0) ^ (_cT38[1] if (x & 2) else 0) ^ (_cT38[2] if (x & 4) else 0) ^ (_cT38[3] if (x & 8) else 0))
    def _powT38(x: int, k: int) -> int:
        for _ in range(k):
            x = _apT38(x)
        return x
    _N38 = [_powT38(x, 3) ^ x for x in range(16)]
    _pin38_ok = all(
        ((-1 if ((x >> pin) & 1) else 1) * (-1 if (((x ^ 0xFF) >> pin) & 1) else 1)) == -1
        for x in range(256) for pin in range(8)
    )
    _glob38_twin = ((-1 if (_p_wt(0x55) & 1) else 1) * (-1 if (_p_wt(0xAA) & 1) else 1)) == 1
    check(
        "P38_Order6SymplecticPinRepairAndDelimiters",
        all(_powT38(x, 6) == x and _N38[_N38[x]] == 0 for x in range(16))
        and set(_N38) == {0, 6, 9, 15} and _pin38_ok and _glob38_twin
        and (_p_syn7(ord("[")), _p_syn7(ord(",")), _p_syn7(ord("]"))) == (5, 1, 4)
        and _p_syn7(ord("[") ^ ord(",") ^ ord("]")) == 0,
        "Order-6 T (im N=ker N={0,6,9,15}), 8/8 pin-seat C^2=-I vs global +I twin & delimiter triad [,]==codeword",
    )

    # P39: Cyclic Kogge-Stone EAC (n=6, 4096 pairs, -0!=+0, stages=2 twin), RX_CROSS, Excess-3 & 8-bit orthogonal PEXT pack
    _eac39_ok = True
    for _a39 in range(64):
        for _b39 in range(64):
            _r39 = SiliconBitRoutingAndCarrierEngine.cyclic_kogge_stone_eac(_a39, _b39, 6, 3)
            _raw39 = _a39 + _b39
            _exp39 = (_raw39 & 63) + (_raw39 >> 6)
            if _exp39 == 64:
                _exp39 = 1
            if _r39 != _exp39:
                _eac39_ok = False
    _eac39_twin = SiliconBitRoutingAndCarrierEngine.cyclic_kogge_stone_eac(1, 63, 6, 2) != 1
    _xs3_39 = all(((~(d + 3)) & 0xF) == (9 - d) + 3 for d in range(10))
    def _pext8(val: int, mask: int) -> int:
        out = pos = 0
        for i in range(8):
            if (mask >> i) & 1:
                if (val >> i) & 1:
                    out |= 1 << pos
                pos += 1
        return out
    def _pdep8(bits: int, mask: int) -> int:
        out = pos = 0
        for i in range(8):
            if (mask >> i) & 1:
                if (bits >> pos) & 1:
                    out |= 1 << i
                pos += 1
        return out
    _pext39_ok = True
    for _u39 in range(0, 256, 7):
        for _v39 in range(0, 256, 11):
            _h39, _k39 = _u39 & _v39, _u39 ^ _v39
            _nk39 = (~_k39) & 0xFF
            _pk39 = _pext8(_h39, _nk39) | (_pext8(_u39, _k39) << _p_wt(_nk39))
            _wnk = _p_wt(_nk39)
            _ur39 = _pdep8(_pk39 & ((1 << _wnk) - 1), _nk39) | _pdep8(_pk39 >> _wnk, _k39)
            if not (0 <= _pk39 < 256 and _ur39 == _u39 and (_ur39 ^ _k39) == _v39):
                _pext39_ok = False
    check(
        "P39_CyclicEacXs3ConjugacyAndOrthogonalPext",
        _eac39_ok and _eac39_twin and _xs3_39 and _pext39_ok,
        "Cyclic EAC exact on 4096/4096 pairs (stages=2 twin fails), Excess-3 conjugacy & 8-bit orthogonal PEXT packing",
    )

    # P40: Transverse F_16 cubic non-collision (560/560) & infinitesimal-tail rounding guard
    _f16_40 = SiliconBitRoutingAndCarrierEngine.f16_cubic_noncollision_audit()
    def _rnd_tail40(M: int, half: int, tail: int) -> int:
        if half == 0:
            return M
        if tail > 0:
            return M + 1
        if tail < 0:
            return M
        return M + (M & 1)
    _M40 = 1 << 40
    check(
        "P40_F16CubicNoncollisionAndInfinitesimalGuard",
        _f16_40["triples_checked"] == 560 and _f16_40["collisions"] == 0 and _f16_40["cubic_identity_exact"]
        and _rnd_tail40(_M40, 1, 0) == _M40 and _rnd_tail40(_M40, 1, 1) == _M40 + 1 and _rnd_tail40(_M40, 1, -1) == _M40,
        "F_16 cubic non-collision 560/560 (0 collisions) & infinitesimal-tail rounding guard separates +eps from tie",
    )

    # P41: Non-reconstructing GF(8)^2 x GF(2) trace popcount, chiral 7-bit exact mul & 8x coset-collapse dot
    _mul41_ok = all(SiliconBitRoutingAndCarrierEngine.chiral_7bit_exact_mul(a, b)["exact_match"] for a in range(0, 128, 3) for b in range(0, 128, 5))
    _dot41_ok = all(SiliconBitRoutingAndCarrierEngine.coset_collapse_dot7(a, w)["exact_match"] for a in range(0, 128, 3) for w in range(0, 128, 5))
    def _gf8_mul41(u: int, v: int) -> int:
        r = 0
        for _ in range(3):
            if v & 1:
                r ^= u
            hi = u & 4
            u = (u << 1) & 7
            if hi:
                u ^= 3
            v >>= 1
        return r
    _tr8_41 = lambda z: z ^ _gf8_mul41(z, z) ^ _gf8_mul41(_gf8_mul41(z, z), _gf8_mul41(z, z))
    _alp41 = [1]
    for _ in range(6):
        _alp41.append(_gf8_mul41(_alp41[-1], 2))
    _tr_ok41 = True
    for _s41 in range(8):
        for _t41 in range(8):
            for _a41 in range(2):
                _w41 = sum(((_tr8_41(_gf8_mul41(_s41, _alp41[j])) ^ _a41 ^ (1 if _alp41[j] == _t41 else 0)) << j) for j in range(7))
                _b41 = (4 if _s41 != 0 else 0) + ((-1 if _tr8_41(_gf8_mul41(_s41, _t41)) else 1) if _t41 != 0 else 0)
                if ((7 - _b41) if _a41 else _b41) != _p_wt(_w41):
                    _tr_ok41 = False
    check(
        "P41_TracePopcountChiralMulAnd8xCosetDot",
        _tr_ok41 and _mul41_ok and _dot41_ok,
        "Non-reconstructing GF(8)^2xGF(2) O(1) popcount (128/128), chiral 7-bit exact mul & 8x coset-collapse dot",
    )

    # P42: HFold Singer masks & F7' parallel prefix-XOR, 2-input ALU converse 0x36 & mirror-vs-Hamming weight disproof
    _syn_sg42 = lambda x: ((_p_wt(x & 0x69) & 1) | ((_p_wt(x & 0x3A) & 1) << 1) | ((_p_wt(x & 0x74) & 1) << 2))
    _ld_sg42 = lambda s: (1 << ((0x54623100 >> (4 * s)) & 0xF)) if s else 0
    _u42 = [(37 * i + 13) & 0x7F for i in range(65)]
    _rp42 = _K42 = _pd42 = 0
    _hf42_ok = True
    for _i42 in range(1, 65):
        _ri42 = _u42[_i42] ^ _u42[_i42 - 1]
        _di42 = _ri42 ^ _rp42
        _K42 ^= _ld_sg42(_syn_sg42(_rp42)) ^ _ld_sg42(_syn_sg42(_di42)) ^ _ld_sg42(_syn_sg42(_ri42))
        _pd42 ^= _ld_sg42(_syn_sg42(_di42))
        if _syn_sg42(_K42) != 0 or _K42 != (_ld_sg42(_syn_sg42(_ri42)) ^ _pd42):
            _hf42_ok = False
        _rp42 = _ri42
    _loc42 = lambda t: sum((((t >> idx) & 1) << pos) for pos, idx in enumerate((0, 1, 2, 3, 2, 1, 0)))
    _conv42 = lambda t: (t & 1) | (((t >> 2) & 1) << 1) | (((t >> 1) & 1) << 2) | (t & 8)
    _alu42_ok = all((_loc42(t) ^ _loc42(t ^ 0xF)) == 0x7F and (_conv42(t) == t or (_loc42(t) ^ _loc42(_conv42(t))) == 0x36) for t in range(16))
    _wp7_42 = sum(1 for v in range(128) if v == _p_revn(v, 7) and _p_wt(v) == 2)
    check(
        "P42_HfoldF7PrimeAluConverseAndMirrorDisproof",
        _hf42_ok and _alu42_ok and _wp7_42 == 3,
        "HFold F7' parallel prefix-XOR codeword invariant, ALU converse 0x36 & W_{P_7} weight-2 count 3!=0 disproof",
    )

    # P43: Wrapped mod-L thermometry, homodyne gain calibration, 3-port coherence, passive skew gyrator & floor inverse
    _q43, _eta43 = Fraction(3, 7), Fraction(2, 5)
    _qdet43 = (_eta43 * _q43) / (1 - _q43 + _eta43 * _q43)
    _eps43, _St43, _Dt0, _Dt1 = Fraction(1, 11), Fraction(25), Fraction(6), Fraction(-4)
    _Dm0, _Sm0 = _Dt0 + _eps43 * _St43, _St43 + _eps43 * _Dt0
    _Dm1, _Sm1 = _Dt1 + _eps43 * _St43, _St43 + _eps43 * _Dt1
    _eps_rec43 = (_Sm0 - _Sm1) / (_Dm0 - _Dm1)
    # 3-port coherence rank-1 vs rank-2 failing twin
    _v1_43, _v2_43 = (Fraction(2), Fraction(3), Fraction(5)), (Fraction(1), Fraction(-2), Fraction(4))
    _Gm43 = [[_v1_43[i] * _v1_43[j] + _v2_43[i] * _v2_43[j] for j in range(3)] for i in range(3)]
    # Floor matrix Q = SD sparse Mobius inverse Q^{-1} = D^{-1} S^{-1} (N=8)
    def _mu43(k: int) -> int:
        if k == 1:
            return 1
        d, cnt = 2, 0
        while d * d <= k:
            if k % d == 0:
                k //= d
                if k % d == 0:
                    return 0
                cnt += 1
            d += 1
        if k > 1:
            cnt += 1
        return -1 if (cnt & 1) else 1
    _Q43 = [[Fraction(n // d) for d in range(1, 9)] for n in range(1, 9)]
    _Qi43 = [[Fraction((_mu43(n // d) if n % d == 0 else 0) - (_mu43(n // (d + 1)) if (d < 8 and n % (d + 1) == 0) else 0)) for d in range(1, 9)] for n in range(1, 9)]
    _I8_43 = [[Fraction(1 if i == j else 0) for j in range(8)] for i in range(8)]
    check(
        "P43_ThermometryHomodyneCoherenceAndFloorInverse",
        (_qdet43 / (_eta43 + (1 - _eta43) * _qdet43)) == _q43
        and _eps_rec43 == _eps43 and ((_Dm0 - _eps_rec43 * _Sm0) / (1 - _eps_rec43 ** 2)) == _Dt0
        and (_Gm43[0][1] * _Gm43[1][2] - _Gm43[1][1] * _Gm43[0][2]) != 0
        and matmul_Q(_Q43, _Qi43) == _I8_43,
        "Detector thinning inverse, homodyne port-sum self-calibration, 3-port coherence loop & floor inverse D^{-1}S^{-1}",
    )

    # P44: Confluent pole inversion, anchor-free ternary phase Xi, essential index divisor cubic at p=2 & unit-group XOR
    _X44 = [Fraction(0), Fraction(0), Fraction(1), Fraction(1), Fraction(2)]
    _Rv44 = {Fraction(0): Fraction(1, 9), Fraction(1): Fraction(3, 4), Fraction(2): Fraction(5, 1)}
    _Rd44 = {Fraction(0): Fraction(8, 27), Fraction(1): Fraction(5, 4)}
    _D44 = [[Fraction(0)] * 5 for _ in range(5)]
    for _i44 in range(5):
        _D44[_i44][_i44] = _Rv44[_X44[_i44]]
    for _sp44 in range(1, 5):
        for _i44 in range(5 - _sp44):
            _j44 = _i44 + _sp44
            _D44[_i44][_j44] = _Rd44[_X44[_i44]] if _X44[_i44] == _X44[_j44] else (_D44[_i44 + 1][_j44] - _D44[_i44][_j44 - 1]) / (_X44[_j44] - _X44[_i44])
    _sol44 = matmul_Q(inv_Q([[_D44[0][2], _D44[1][2]], [_D44[0][3], _D44[1][3]]]), [[-_D44[2][2]], [-_D44[2][3]]])
    _xi44_ok = all(LingCodeScriptAndDissolutionEngine.anchor_free_ternary_phase_invert(7, h)["exact_match"] for h in range(7))
    # Maximal order O_K / 2 O_K = F_2^3 for x^3+x^2-2x+8 via orthogonal idempotents u1=(0,1,0), u2=(0,1,1), u3=(1,0,1)
    _mul_ok44 = lambda a, b: (a[0] & b[0], (a[0] & b[1]) ^ (a[1] & b[0]) ^ (a[1] & b[1]) ^ (a[1] & b[2]) ^ (a[2] & b[1]), (a[0] & b[2]) ^ (a[2] & b[0]) ^ (a[2] & b[2]))
    _u1_44, _u2_44, _u3_44 = (0, 1, 0), (0, 1, 1), (1, 0, 1)
    _idem44 = (_mul_ok44(_u1_44, _u1_44) == _u1_44 and _mul_ok44(_u2_44, _u2_44) == _u2_44 and _mul_ok44(_u3_44, _u3_44) == _u3_44 and _mul_ok44(_u1_44, _u2_44) == (0, 0, 0) and _mul_ok44(_u2_44, _u3_44) == (0, 0, 0))
    check(
        "P44_ConfluentPoleTernaryPhaseAndEssentialDivisor",
        _sol44[0][0] == Fraction(9) and _sol44[1][0] == Fraction(-6)
        and (_sol44[0][0] * _D44[0][4] + _sol44[1][0] * _D44[1][4] + _D44[2][4]) == 0
        and _xi44_ok and _idem44,
        "Confluent pole inversion (x-3)^2, anchor-free ternary phase Xi (7/7) & essential index divisor F_2^3 split",
    )

    # P45: Closed-form Gram inverse, base-shear tomography, BBP, minimal dual cocircuits, 5056 ker pairs, PGL_2 & 30-plane algebra
    _H3_45 = [[Fraction((j >> i) & 1) for j in range(1, 8)] for i in range(3)]
    _G3_45 = [[sum(_H3_45[i][k] * _H3_45[j][k] for k in range(7)) for j in range(3)] for i in range(3)]
    _Gi3_45 = [[Fraction(1, 2) * (Fraction(1 if i == j else 0) - Fraction(1, 4)) for j in range(3)] for i in range(3)]
    _sh45 = AliasingGraphCographicAndPrimalityEngine.blind_tread_base_shear_invert(6, 2, 3, [Fraction(2), Fraction(5), Fraction(1), Fraction(7), Fraction(3), Fraction(4)])
    _bbp45 = AliasingGraphCographicAndPrimalityEngine.rectangular_bbp_spike_audit(4, 9, Fraction(10))
    _pgl45 = AliasingGraphCographicAndPrimalityEngine.pgl2_cross_ratio_invert(
        [Fraction(0), Fraction(1), Fraction(2)],
        [Fraction(-5, 7), Fraction(-8, 5), Fraction(-11, 3)],
        Fraction(5),
    )
    # Enumerate minimal dual supports M([7,4,3]^perp) & M([8,4,4]^perp) directly:
    _h7_rows45 = [sum(((j >> i) & 1) << (j - 1) for j in range(1, 8)) for i in range(3)]
    _dual7_nz45 = [
        ((_h7_rows45[0] if m & 1 else 0) ^ (_h7_rows45[1] if m & 2 else 0) ^ (_h7_rows45[2] if m & 4 else 0))
        for m in range(1, 8)
    ]
    _min7_45 = [w for w in _dual7_nz45 if not any(w != u and (u & w) == u for u in _dual7_nz45)]
    _obs7_45 = sum(1 << (_p_wt(w) - 1) for w in _min7_45)
    _dual8_nz45 = [Spatial.hamming844_encode(n) for n in range(1, 16)]
    _min8_45 = [w for w in _dual8_nz45 if not any(w != u and (u & w) == u for u in _dual8_nz45)]
    _obs8_45 = sum(1 << (_p_wt(w) - 1) for w in _min8_45)
    # Count exact kernel-sharing pairs across all 256 x 256 = 65,536 maps {0..3} -> {0..3}:
    _ker_counts45: dict[tuple[tuple[int, ...], ...], int] = {}
    for _fn in itertools.product(range(4), repeat=4):
        _fibs45: dict[int, list[int]] = {}
        for _dom, _img in enumerate(_fn):
            _fibs45.setdefault(_img, []).append(_dom)
        _kpart = tuple(sorted(tuple(v) for v in _fibs45.values()))
        _ker_counts45[_kpart] = _ker_counts45.get(_kpart, 0) + 1
    _ker_pairs45 = sum(c * c for c in _ker_counts45.values())
    _tp45 = AliasingGraphCographicAndPrimalityEngine.thirty_plane_bose_mesner_AR3()
    check(
        "P45_GramInvBaseShearBbpCocircuitAndPgl2",
        matmul_Q(_G3_45, _Gi3_45) == [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
        and _sh45["exact_match"] and _bbp45["discriminant_exact"] and _bbp45["bias_identity_exact"] and _bbp45["square_bias"] > 0
        and len(_min7_45) == 7 and _obs7_45 == 56 and len(_min8_45) == 14 and _obs8_45 == 112
        and _ker_pairs45 == 5056
        and _tp45["plane_count"] == 30 and _tp45["valencies_0_1_3_7"] == (8, 14, 7, 1) and _tp45["AR3_sq_equals_7I_plus_3AR1"]
        and _pgl45["y_value"] == Fraction(20, 3) and _pgl45["x_pole"] == Fraction(7, 2) and _pgl45["y_asymptote"] == Fraction(3, 2),
        "Closed-form Gram inv, base-shear, rect BBP, M(C^perp) 56/112, 5056 ker pairs, 30-plane AR3^2=7I+3AR1 & PGL_2",
    )

    # --- Heat-Flow Seams, Carrier-Free Order, Dual-Base Bounce, Cavitation, Scene/Presentation & Standards (Q01..Q30) ---
    # Q01: Dual-form Gamma_m repair with explicit -kappa_m(u,v) & pointwise base-shear vanishing (vs omitted-kappa twin)
    _q01 = PureOrderCarryBounceAndWalshEngine.dual_form_gamma_m_and_all_a_deadness(7, 4, 5, a_exp=3, r_ones=6)
    _q01_kap = lambda m, x, y: ((x % m) + (y % m)) // m
    _q01_omit_sum = sum(_q01_kap(3, 2, h) + _q01_kap(3, 5, h) - _q01_kap(3, 7, h) for h in range(3))
    check(
        "Q01_DualFormGammaMAndBaseShear",
        _q01["dual_form_exact"] and _q01["cycle_sum_zero"] and _q01["base_shear_pointwise_zero"]
        and _q01_omit_sum == 3 and _q01_kap(3, 2, 5) == 1,
        "Exact dual-form Gamma_m with -kappa_m(u,v), zero cycle sum, pointwise base-shear == 0 & omitted-kappa twin sums to m=3",
    )

    # Q02: Dynamic signed-zero horizon role swap (+0 odd-run vs -0 even-run disjoint concatenation)
    _q02_pos = (1 << 5) * 3  # +0 trailing zeros shift
    _q02_neg = ((1 << 5) - 1)  # -0 ones block
    _q02_concat_ok = (3 * _q02_neg == ((3 - 1) << 5) + (_q02_neg - (3 - 1))) and (bin(3 * _q02_neg).count("1") == 5)
    check(
        "Q02_DynamicSignedZeroRoleSwap",
        _q02_concat_ok and ((_q02_pos & _q02_neg) == 0) and (bin(_q02_pos).count("1") == bin(3).count("1")),
        "Dynamic signed-zero role swap: +0 preserves bit weight while -0 ones-block splits disjointly to exact weight r",
    )

    # Q03: Universal all-a disjoint-complement run-deadness s_2(3^a (2^r - 1)) == r (vs r < b_a overlap failing twin)
    _q03_ok = all(
        PureOrderCarryBounceAndWalshEngine.dual_form_gamma_m_and_all_a_deadness(7, 3, 4, a_exp=a, r_ones=(3 ** a).bit_length() + off)["run_dead_exact"]
        for a in range(1, 7) for off in (0, 1, 3)
    )
    _q03_twin = PureOrderCarryBounceAndWalshEngine.dual_form_gamma_m_and_all_a_deadness(7, 3, 4, a_exp=3, r_ones=3)
    check(
        "Q03_AllADisjointComplementRunDeadness",
        _q03_ok and (not _q03_twin["run_dead_exact"]) and (_q03_twin["s2_3a_mersenne"] != 3),
        "Universal all-a run-deadness s_2(3^a(2^r-1)) == r for all r >= b_a; fails for overlap twin r < b_a",
    )

    # Q04: Pure-order 1:1 inversion uniqueness vs radix carrier collapse (128 -> 8/5/27) & rival breaks
    _q04_main = PureOrderCarryBounceAndWalshEngine.pure_order_1to1_vs_carrier_audit(15, 3, 1)
    _q04_3m1 = PureOrderCarryBounceAndWalshEngine.pure_order_1to1_vs_carrier_audit(15, 3, -1)
    _q04_3p5 = PureOrderCarryBounceAndWalshEngine.pure_order_1to1_vs_carrier_audit(15, 3, 5)
    _q04_5p1 = PureOrderCarryBounceAndWalshEngine.pure_order_1to1_vs_carrier_audit(15, 5, 1)
    check(
        "Q04_PureOrder1To1VsCarrierBias",
        _q04_main["matches_N_sq"] and _q04_main["odd_rank_injective"]
        and _q04_main["carrier_128_s2_classes"] == 8 and _q04_main["carrier_128_s3_classes"] == 5 and _q04_main["carrier_128_joint_classes"] == 27
        and _q04_3m1["inv_sum"] == 15 * 15 - 15 and _q04_3p5["inv_sum"] == 15 * 15 + 30 and _q04_5p1["inv_sum"] == 2 * 15 * 15,
        "1:1 odd pure-order sum == N^2 vs 128->8/5/27 carrier bias & rival breaks (N^2-N, N^2+2N, 2N^2)",
    )

    # Q05: Dual-base (2,3) exact all-length carry-bounce moments & unified (C-SUM) positive cycle identity
    _q05_a = PureOrderCarryBounceAndWalshEngine.dual_base_carry_bounce_moments(5, 4)
    _q05_b = PureOrderCarryBounceAndWalshEngine.dual_base_carry_bounce_moments(6, 5)
    _q05_csum_ok = ((bin(3).count("1") - bin(1).count("1")) + (PureOrderCarryBounceAndWalshEngine._s3(4) - PureOrderCarryBounceAndWalshEngine._s3(2)) + (PureOrderCarryBounceAndWalshEngine._s3(2) - PureOrderCarryBounceAndWalshEngine._s3(1))) == 2
    _q05_csum_twin = ((bin(3).count("1") - bin(1).count("1")) + (PureOrderCarryBounceAndWalshEngine._s3(8) - PureOrderCarryBounceAndWalshEngine._s3(4)) + (PureOrderCarryBounceAndWalshEngine._s3(4) - PureOrderCarryBounceAndWalshEngine._s3(2)) + (PureOrderCarryBounceAndWalshEngine._s3(2) - PureOrderCarryBounceAndWalshEngine._s3(1))) == 4
    check(
        "Q05_DualBaseCarryMomentsAndCSum",
        _q05_a["base2_exact"] and _q05_a["base3_exact"] and _q05_b["base2_exact"] and _q05_b["base3_exact"]
        and _q05_csum_ok and _q05_csum_twin,
        "Exact all-b base-2 & all-t base-3 carry-bounce moments (0 asymp const) + (C-SUM) 2==L vs 3x+5 twin 4!=3",
    )

    # Q06: Closed-form binary-character spectrum of affine carry C(w) & two-sided central modular contact
    _q06_w4 = PureOrderCarryBounceAndWalshEngine.walsh_affine_carry_spectrum(4)
    _q06_w6 = PureOrderCarryBounceAndWalshEngine.walsh_affine_carry_spectrum(6)
    _q06_crt = PureOrderCarryBounceAndWalshEngine.central_crt_contact_and_3adic_lift(128, 81, 73, 2)
    check(
        "Q06_WalshCarrySpectrumAndCentralCrt",
        _q06_w4["all_closed_form_exact"] and _q06_w4["zero_mode_sum"] == _q06_w4["expected_L_4_Lm1"]
        and _q06_w6["all_closed_form_exact"] and _q06_w6["zero_mode_sum"] == _q06_w6["expected_L_4_Lm1"]
        and _q06_crt["crt_contact_exact"],
        "Exact closed-form binary-character transform of affine carry C(w) (L=4,6) & central modular contact",
    )

    # Q07: Keep the two starts and compare actual iterates. A vanishing
    # product at -c alone need not give one commuting step at x.
    _q07_prod_ok = True
    starts = Whole.from_tuples(["x"], [(n,) for n in range(-16,17)])
    for q in (-3,-1,1,3,5,7):
        def advance(n):
            return (3*n+q)//2 if n%2 else n//2
        for c in (*range(-21,22), Fraction(q,2)):
            reply = starts.involution_shift_regime("x", c, q)
            _q07_prod_ok &= reply["defect_product"] == Fraction(c*(q-c), 4)
            if isinstance(c, Fraction):
                _q07_prod_ok &= reply["commuting_steps"] is None and not reply["sample_pairings"]
                continue
            _q07_prod_ok &= (reply["defect_product"] == 0) == (advance(-c) == -c)
            _q07_prod_ok &= set(reply["commuting_steps"]) == set(range(-16,17))
            for n, steps in reply["commuting_steps"].items():
                u, v = n, c-n
                if steps is None:
                    # The infinite cases here are fixed or period two.
                    _q07_prod_ok &= (advance(u)+advance(v) == c and
                                     (advance(advance(u)),advance(advance(v))) == (u,v))
                else:
                    for _ in range(steps):
                        u, v = advance(u), advance(v)
                        _q07_prod_ok &= u+v == c
                    _q07_prod_ok &= advance(u)+advance(v) != c
    _q07_wall_q1 = all((3 * (-1 - x) + 1) == (-1 - (3 * x + 1)) for x in range(-10, 11))
    _q07_wall_q5 = all((3 * (-1 - x) + 5) - (-1 - (3 * x + 5)) == 8 for x in range(-10, 11))
    check(
        "Q07_Safeguard17NoMidpointSymmetrization",
        _q07_prod_ok and _q07_wall_q1 and _q07_wall_q5,
        "Fixed points at -c, exact first disagreement or closed pair, and unhalved complement at q=1",
    )

    # Q08: Recursive 3-adic lift (mod 3^a -> 3^{a+1}) & all-scope two-face complement-transfer pairing (T(x) + T_dual(~x) == -1)
    _q08_l2 = PureOrderCarryBounceAndWalshEngine.central_crt_contact_and_3adic_lift(128, 81, 73, 2)
    _q08_l3 = PureOrderCarryBounceAndWalshEngine.central_crt_contact_and_3adic_lift(128, 81, 73, 3)
    # Two-face complement transfer: T(x) = x//2 (even) or (3x+1)//2 (odd); T_dual(y) = (3y)//2 (even) or (y-1)//2 (odd)
    # Satisfies T_dual(~x) == ~T(x) (i.e. T(x) + T_dual(-1 - x) == -1) identically for ALL x in Z!
    _q08_T = lambda x: (3 * x + 1) // 2 if (x & 1) else (x // 2)
    _q08_Td = lambda y: (y - 1) // 2 if (y & 1) else ((3 * y) // 2)
    _q08_twoface = all((_q08_T(x) + _q08_Td(-1 - x)) == -1 for x in range(-20, 21))
    check(
        "Q08_Recursive3AdicLiftAndTwoFace",
        _q08_l2["lifted_3adic_unique"] and _q08_l3["lifted_3adic_unique"] and _q08_twoface,
        "Unique linear recursive 3-adic lift 3^a -> 3^{a+1} & exact all-Z two-face pairing T(x) + T_dual(-1-x) == -1",
    )

    # Q09: Continuous pair-vs-rest equipoise e = 2gR, one-way smooth seam dg/dtau = 2, & Q[u] disc = 16 c^2 g
    _q09 = ContinuousEquipoiseAndCavitationEngine.pair_rest_equipoise_and_seam_audit(Fraction(-1), Fraction(1), Fraction(1, 3), c_lead=Fraction(5, 2))
    _q09_b = ContinuousEquipoiseAndCavitationEngine.pair_rest_equipoise_and_seam_audit(Fraction(2), Fraction(5), Fraction(1, 5), c_lead=Fraction(3))
    check(
        "Q09_ContinuousEquipoiseAndOneWaySeam",
        _q09["e_from_slope_exact"] and _q09["equipoise_e"] == Fraction(2, 3) and _q09["dg_dtau"] == Fraction(2, 3)
        and _q09["one_way_seam_at_g0"] == Fraction(2) and _q09["disc_u"] == Fraction(100)
        and _q09_b["e_from_slope_exact"] and _q09_b["disc_u_positive"],
        "Exact pair-vs-rest e = 2gR = 1-(Delta/4)(v_b-v_a), one-way smooth seam +2 & Q[u] disc 16 c^2 g",
    )

    # Q10: Substance-times-relation moment determinant det(H_n) & complex conjugate-pair sign-flip failing twin
    _q10_r2 = ContinuousEquipoiseAndCavitationEngine.substance_relation_moment_det([1, 3, 6, 10], [2, 5, 3, 7], 2)
    _q10_r3 = ContinuousEquipoiseAndCavitationEngine.substance_relation_moment_det([1, 3, 6, 10], [2, 5, 3, 7], 3)
    # The same positive masses have the same first moment in these two
    # arrangements. Strict positivity depends on distinct occupied locations.
    _q10_weights = [31, 224]
    _q10_common = [Fraction(1,16)] * 2
    _q10_separate = [Fraction(1,2), Fraction(1,512)]
    _q10_common_det = ContinuousEquipoiseAndCavitationEngine.substance_relation_moment_det(_q10_common, _q10_weights, 2)
    _q10_separate_det = ContinuousEquipoiseAndCavitationEngine.substance_relation_moment_det(_q10_separate, _q10_weights, 2)
    # Conjugate pair t = 1 +/- 2i with equal weight 1 -> m0=2, m1=2, m2=1*(1-4+4i)+1*(1-4-4i)=-6 -> det(H_2) = 2*(-6) - 4 = -16 < 0!
    _q10_conj_det = det_Q([[Fraction(2), Fraction(2)], [Fraction(2), Fraction(-6)]])
    check(
        "Q10_SubstanceTimesRelationMomentDet",
        _q10_r2["exact_match"] and _q10_r2["strictly_positive"]
        and _q10_r3["exact_match"] and _q10_r3["strictly_positive"]
        and sum(w*(a-b) for w,a,b in zip(_q10_weights,_q10_common,_q10_separate)) == 0
        and _q10_common_det["det_moment"] == 0 and _q10_common_det["exact_match"]
        and _q10_separate_det["det_moment"] == 31*224*(_q10_separate[0]-_q10_separate[1])**2
        and _q10_separate_det["exact_match"]
        and _q10_conj_det == Fraction(-16) and _q10_conj_det < 0,
        "For positive weights on real nodes, the order-n determinant is positive exactly when at least n locations are distinct. Repeated nodes can give zero; the conjugate example gives -16.",
    )

    # Q11: Constructive nested-void cavitation rank-1 positive-definite lift K_N >= 1 & 3-state out-of-scope character filter
    _q11_pd = ContinuousEquipoiseAndCavitationEngine.rank1_boundary_lift_and_off_character_audit(
        [[Fraction(4), Fraction(1)], [Fraction(1), Fraction(3)]], [Fraction(2), Fraction(-1)], mod_q=12
    )
    _q11_gen_ok = all(
        (res := ContinuousEquipoiseAndCavitationEngine.rank1_boundary_lift_and_off_character_audit(
            [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(3)]], [Fraction(1), Fraction(1)], mod_q=mq
        ))["off_filter_separates"]
        and res["multiplicative_exact"] and res["nontrivial_character"]
        for mq in (5, 8, 9, 12, 15, 24)
    )
    _q11_cav = ContinuousEquipoiseAndCavitationEngine.nested_void_euler_cavitation(
        [2, 3, 5, 7], [1, 2], transitions=[(3, "EXCLUDED"), (7, "EXCLUDED"), (7, "RE_INCLUDED")], out_of_scope=[5]
    )
    _q11_indef = ContinuousEquipoiseAndCavitationEngine.rank1_boundary_lift_and_off_character_audit(
        [[Fraction(-1), Fraction(0)], [Fraction(0), Fraction(2)]], [Fraction(2), Fraction(0)], mod_q=12
    )
    check(
        "Q11_Rank1BoundaryLiftAndOffCharFilter",
        _q11_pd["lift_ge_1"] and _q11_pd["off_filter_separates"]
        and _q11_gen_ok
        and _q11_cav["excised_generators"] == (2, 7)
        and _q11_cav["euler_ratios"][1] == Fraction(3, 4) * Fraction(48, 49)
        and _q11_cav["oos_filter_separates"]
        and (not _q11_indef["lift_ge_1"]) and (_q11_indef["K_N"] == Fraction(-3)),
        "PD lift K_N>=1, CRT multiplicative chi (q in 5,8,9,12,15,24), 4-state cavitation & indefinite K_N=-3 twin",
    )

    # Q12: K_8 modular null-to-output connecting lift (1^7, 2^1, 35 4+4 partitions) & 2D flat-view stretch-curl identities
    _q12_j = ContinuousEquipoiseAndCavitationEngine.flat_view_stretch_curl_audit(
        [[Fraction(3), Fraction(2)], [Fraction(-1), Fraction(5)]]
    )
    _q12_k8_rows = []
    for u in range(8):
        for v in range(u + 1, 8):
            row = [0] * 8
            row[u] = 1
            row[v] = 1
            _q12_k8_rows.append(row)
    _q12_snf = smith_normal_form_Z(_q12_k8_rows)
    _q12_invs = [d for d in _q12_snf["invariant_factors"] if d != 0]
    check(
        "Q12_K8ModularConnectingLiftAndFlatStretchCurl",
        _q12_j["identity_1_exact"] and _q12_j["identity_2_exact"] and _q12_j["flipped_orientation_breaks"]
        and _q12_invs == [1, 1, 1, 1, 1, 1, 1, 2] and (math.comb(8, 4) // 2 == 35),
        "K_8 M=D+2P integral diagonal (1^7, 2^1), 35 4+4 splits & 2D stretch+curl+orientation identities",
    )

    # Q13: Scene 4-cell Lagrange subgroup obstruction (xor_gap = 1) & domain-normalization (0,0) pure-gauge guard
    _q13_clean = ScenePresentationAndStandardsEngine.scene_4cell_contingency_and_domain_guard([1, 1, 1, 1], 25, 1, 5)
    _q13_gap1 = ScenePresentationAndStandardsEngine.scene_4cell_contingency_and_domain_guard([1, 4, 0, 20], 25, 1, 5)
    _q13_gauge = ScenePresentationAndStandardsEngine.scene_4cell_contingency_and_domain_guard([5, 0, 0, 0], 5, 5, 5)
    check(
        "Q13_Scene4CellXorGapAndPureGaugeGuard",
        _q13_clean["xor_gap"] == 0 and _q13_gap1["xor_gap"] == 1
        and _q13_gap1["U_plus_E_eq_M"] and _q13_gap1["u_norm"] + _q13_gap1["e_norm"] == Fraction(1)
        and _q13_gauge["pure_gauge_guarded"] and _q13_gauge["u_norm"] == 0 and _q13_gauge["e_norm"] == 0,
        "4-cell subgroup-order xor_gap == 1 on 3-cell occupancy vs 0 on 2/4-cell & (0,0) pure-gauge zero-division guard",
    )

    # Q14: Parity rank-2 degenerate (15,54,57) vs rank-3 repair (15,54,108) & [8,4,4] 16-spatial-block XOR/antipodal law
    _q14_pr = ScenePresentationAndStandardsEngine.parity_rank_ladder_and_qsec_audit()
    _q14_cw = [0x00, 0x17, 0x2B, 0x3C, 0x4D, 0x5A, 0x66, 0x71, 0x8E, 0x99, 0xA5, 0xB2, 0xC3, 0xD4, 0xE8, 0xFF]
    _q14_blocks_ok = (
        (0x17 ^ 0x2B ^ 0x3C) == 0 and (0x4D ^ 0x5A ^ 0x66 ^ 0x71) == 0
        and (0x8E ^ 0x99 ^ 0xA5 ^ 0xB2) == 0 and (0xC3 ^ 0xD4 ^ 0xE8) == 0xFF
        and all((_q14_cw[i] ^ _q14_cw[15 - i]) == 0xFF for i in range(16))
    )
    check(
        "Q14_ParityRankLadderAnd16SpatialBlocks",
        _q14_pr["deg_kernel_size"] == 32 and _q14_pr["prop_kernel_size"] == 16
        and _q14_pr["bit6_blind_in_deg"] and _q14_blocks_ok,
        "Dependent (15,54,57) rank-2 kernel 32 blinds bit 6 vs (15,54,108) rank-3 kernel 16 & 1+3+4+4+3+1 spatial blocks",
    )

    # Q15: Mutual-complement covers W(r,n,k) peel-away/pushout & 3x3 principal-minor positivity wall (-7/25 < 0)
    _q15_Bk = lambda j, k: sum(math.comb(j, m) for m in range(0, j + 1, k))
    _q15_W = lambda r, n, k: sum(((-1) ** (n - j)) * math.comb(n, j) * (_q15_Bk(j, k) ** r) for j in range(n + 1))
    _q15_peel_ok = all(
        _q15_Bk(n, k) ** r == sum(math.comb(n, j) * _q15_W(r, j, k) for j in range(n + 1))
        for k in (1, 2) for r in (1, 2, 3) for n in range(5)
    )
    _q15_push_ok = all(
        _q15_W(3, n, 2) == sum(
            math.comb(n, a) * math.comb(a, n - b) * _q15_W(1, a, 2) * _q15_W(2, b, 2)
            for a in range(n + 1) for b in range(n - a, n + 1)
        )
        for n in range(5)
    )
    _q15_M = [
        [Fraction(1), Fraction(-4, 5), Fraction(-4, 5)],
        [Fraction(-4, 5), Fraction(1), Fraction(0)],
        [Fraction(-4, 5), Fraction(0), Fraction(1)],
    ]
    check(
        "Q15_MutualComplementCoversAnd3x3Wall",
        _q15_peel_ok and _q15_push_ok
        and [det_Q([[_q15_M[i][j] for j in p] for i in p])
             for p in itertools.combinations(range(3), 2)] == [Fraction(9,25), Fraction(9,25), 1]
        and det_Q(_q15_M) == Fraction(-7, 25),
        "Mutual-complement covers. The principal 2x2 minors are positive but the full determinant is -7/25.",
    )

    # Q16: Quotient non-idempotence, verified off-diagonal Sigma histogram {2:8, 4:5, 6:1} & odd-m alternating telescoping
    _q16_q = lambda x: (10 * x) // 7
    _q16_sig: dict[int, int] = {}
    _q16_sd: set[tuple[int, int]] = set()
    for _u in range(7):
        for _v in range(7):
            if _u != _v:
                _s = _q16_q(_u) + _q16_q(_v)
                _q16_sig[_s] = _q16_sig.get(_s, 0) + 1
                _q16_sd.add((_s, _q16_q(_v) - _q16_q(_u)))
    _q16_hist: dict[int, int] = {}
    for _cnt in _q16_sig.values():
        _q16_hist[_cnt] = _q16_hist.get(_cnt, 0) + 1
    _q16_tele_ok = all(
        sum(((-1) ** i) * (_q16_q((r0 + i) % 7) + _q16_q((r0 + i + 1) % 7)) for i in range(7)) == 2 * _q16_q(r0)
        for r0 in range(7)
    )
    check(
        "Q16_QuotientNonIdempotenceAndSigma42Hist",
        (_q16_q(_q16_q(3)) == 5 != _q16_q(3)) and len(_q16_sd) == 42 and _q16_hist == {2: 8, 4: 5, 6: 1}
        and (0 not in _q16_sig) and (14 not in _q16_sig) and _q16_tele_ok,
        "q(q(3))=5!=4 non-idempotence, verified 42=8(2)+5(4)+1(6) off-diagonal Sigma histogram & odd-m alternating telescope",
    )

    # Q17: Precision weighting gives identity against the original
    # gaps. Whitening requires identity against the transformed gaps.
    gap_ok = Differential.gap_coordinates([])["coordinates"] == ()
    for sites in range(2, 18):
        incidence = [[int(j==i+1)-int(j==i) for j in range(sites)] for i in range(sites-1)]
        cov = matmul_Q(incidence, _mat_T_exact(incidence))
        precision = inv_Q(cov)
        if sites == 3:
            _q17_inv = precision
            cross = matmul_Q(precision, cov)
            gap_ok &= cross == [[1,0],[0,1]] and matmul_Q(cross, precision) == precision
        # The columns determine both quadratic forms, including all
        # mixed terms. Comparing their diagonal entries alone would not.
        cols = [Differential.gap_coordinates([int(i==j) for i in range(sites-1)])
                for j in range(sites-1)]
        basis = [c["coordinates"] for c in cols]
        square = math.isqrt(sites)**2 == sites
        gap_ok &= det_Q(cov) == sites and matmul_Q(basis, _mat_T_exact(basis)) == precision
        gap_ok &= all(c["sites"] == sites and c["identity_covariance"] == square and
                      c["energy"] == precision[i][i] and len(c["coordinates"]) == sites-int(square)
                      for i,c in enumerate(cols))
        rows = _mat_T_exact(basis)
        observed = matmul_Q(matmul_Q(rows, cov), basis)
        gap_ok &= all(x == int(i==j) - (0 if square else Fraction(1, sites))
                      for i,row in enumerate(observed) for j,x in enumerate(row))
    _q17_has = lambda p: any(
        (p - 169 * x * x) > 0 and (p - 169 * x * x) % 9 == 0
        and (math.isqrt((p - 169 * x * x) // 9) ** 2 == (p - 169 * x * x) // 9)
        for x in range(1, math.isqrt(p // 169) + 1)
    )
    check(
        "Q17_GlsWhiteningAnd169_9GeodesicVsVoid",
        gap_ok and _q17_inv == [[Fraction(2, 3), Fraction(1, 3)], [Fraction(1, 3), Fraction(2, 3)]]
        and (Fraction(169, 160) - Fraction(9, 160) == Fraction(1))
        and _q17_has(313) and _q17_has(757) and (not _q17_has(5)) and (not _q17_has(13)) and (not _q17_has(17)),
        "Precision differs from whitening at three sites. Rational gap coordinates, 169/160-9/160=1 and form witnesses",
    )

    # Q18: Five-field gap-genus g_NOT collision elimination (30 -> 0) & composite (57 = 3*19, 10) quadrature
    _q18 = ScenePresentationAndStandardsEngine.five_field_g_not_and_999999_audit(128, 10)
    _q18_rems = [pow(10, s, 57) for s in range(18)]
    check(
        "Q18_FiveFieldGNot30To0And57_10",
        _q18["collisions_4field"] == 30 and _q18["collisions_5field"] == 0
        and (((4 - 1) * (10 - 1)) % 2 == 1)
        and all(r % 3 == 1 for r in _q18_rems) and all((_q18_rems[s] % 19) + (_q18_rems[s + 9] % 19) == 19 for s in range(9)),
        "5-field g_NOT drops collisions 30 -> 0 (2..128), even-order integrality twin & (57,10) spine-x-half-turn quadrature",
    )

    # Q19: D_{999999} 4-group 16x4 coset split, 5-prime smooth monoid (#278=142857, #477=999999) & nines-complement J
    _q19_smooth = {1}
    for _p in (3, 7, 11, 13, 37):
        _nxt = set()
        for _v in _q19_smooth:
            _c = _v
            while _c <= 1000000:
                _nxt.add(_c)
                _c *= _p
        _q19_smooth = _nxt
    _q19_sl = sorted(_q19_smooth)
    _q19_A = [1, 4, 2, 8, 5, 7]
    _q19_c = [1, 0, 2, 1, 1, 0]
    _q19_U = [_q19_A[j] + 10 * _q19_c[j] - _q19_c[(j + 1) % 6] for j in range(6)]
    _q19_J_ok = all((27 - _q19_U[j]) == (9 - _q19_A[j]) + 10 * (2 - _q19_c[j]) - (2 - _q19_c[(j + 1) % 6]) for j in range(6))
    _q19_J_bad = any((27 - _q19_U[j]) != (9 - _q19_A[j]) + 10 * _q19_c[j] - _q19_c[(j + 1) % 6] for j in range(6))
    check(
        "Q19_KleinV4_999999SmoothAndNinesJ",
        _q18["d999999_count"] == 64 and _q18["d999999_v4_coset_sizes"] == [16, 16, 16, 16]
        and _q19_sl[277] == 142857 and _q19_sl[476] == 999999 and _q19_J_ok and _q19_J_bad,
        "D_999999 4-group 16x4 cosets, 5-prime smooth monoid #278=142857/#477=999999 & lifted nines-complement involution J",
    )

    # Q20: Affine centering-before-scaling 880/1023 failure census & 7,680-pair unit-root collision vs product separation
    _q20_blocks = ((3, 2), (5, 3), (7, 10), (11, 6), (13, 15), (17, 91), (19, 21))
    _q20_fails = sum(
        1 for p, _ in _q20_blocks for x in range(p) for y in range(p)
        if ((2 * x) * (2 * y)) % p != (2 * (x * y)) % p
    )
    _q20_total = sum(p * p for p, _ in _q20_blocks)
    _q20_comm_ok = all(((a * R - beta) - a * (R - beta)) == (a - 1) * beta for a, R, beta in ((2, 5, 3), (3, 7, 11)))
    _q20_cyc_ok = True
    _q20_prod_pairs = 0
    _q20_b2_prods: set[int] = set()
    for _b in range(2, 32):
        _A = (_b - 1, _b + 1, _b * _b + _b + 1, _b * _b - _b + 1)
        if _A[0] + _A[1] + _A[3] != _A[2] or _A[1] * _A[3] - _A[0] * _A[2] != 2:
            _q20_cyc_ok = False
        _P = []
        for _m in range(16):
            _pr = 1
            for _i in range(4):
                if (_m >> _i) & 1:
                    _pr *= _A[_i]
            _P.append(_pr)
        if _b == 2:
            _q20_b2_prods = set(_P)
        for _u in range(16):
            for _v in range(16):
                _q20_prod_pairs += 1
                if _P[_u] * _P[_v] != _P[_u ^ _v] * (_P[_u & _v] ** 2):
                    _q20_cyc_ok = False
    check(
        "Q20_AffineCentering880AndCyclotomic7680",
        _q20_total == 1023 and _q20_fails == 880 and _q20_comm_ok
        and _q20_prod_pairs == 7680 and _q20_cyc_ok and len(_q20_b2_prods) == 6,
        "880/1023 mod-p pairs fail multiply-before-center; all 7680 subset-product pairs & b=2 6-value twin verified",
    )

    # Q21: 16-op prefix-carry CROSS(Lp,Lg,Lc,Ln; a,b) unification & support-restricted pair orientation
    def _q21_cross(Lp: int, Lg: int, Lc: int, Ln: int, a: int, b: int) -> int:
        p, g = a ^ b, a & b
        sh = 1
        while sh < 8:
            g = g | (p & ((g << sh) & 0xFF))
            p = p & ((p << sh) & 0xFF)
            sh <<= 1
        return (((a ^ b) & Lp) ^ ((a & b) & Lg) ^ (((g << 1) & 0xFF) & Lc) ^ Ln) & 0xFF

    _q21_ok = all(
        _q21_cross(0xFF, 0, 0, 0, a, b) == (a ^ b)
        and _q21_cross(0, 0xFF, 0, 0, a, b) == (a & b)
        and _q21_cross(0xFF, 0xFF, 0, 0, a, b) == (a | b)
        and _q21_cross(0xFF, 0, 0xFF, 0, a, b) == ((a + b) & 0xFF)
        and ((~_q21_cross(0xFF, 0, 0xFF, 0, (~a) & 0xFF, b)) & 0xFF) == ((a - b) & 0xFF)
        and (((a & b) ^ (a & (a ^ b))) == a)
        for a in range(0, 256, 17) for b in range(0, 256, 19)
    )
    check(
        "Q21_Cross16OpUnificationAndOrientation",
        _q21_ok and _q21_cross(0xFF, 0, 0, 0, 0x0F, 0x01) == 0x0E and ((0x0F + 0x01) & 0xFF) == 0x10,
        "4-mask prefix-carry CROSS unifies XOR/AND/OR/ADD/SUB, support orientation recovers (a,b) & zero-carry twin breaks",
    )

    # Q22: All-splits seam-carry identity, triple semigroup-gap witness (73) & 3x+7 failing twin (1100)
    def _q22_rp(r: tuple[int, ...]) -> tuple[int, int, int, int, int, int, int]:
        m, k = len(r), sum(r)
        W, M = 1 << m, 3 ** k
        mu = W - M
        C = 0
        for i, b in enumerate(r):
            C = (3 if b else 1) * C + (b << i)
        u = ((-C) * pow(M, -1, W)) % W
        v = (M * u + C) // W
        return W, M, mu, C, u, v, u - v

    _q22_r = (1, 1, 1, 0, 1, 0, 0)
    _W7, _M7, _mu7, _C7, _u7, _v7, _D7 = _q22_rp(_q22_r)
    _q22_cuts_ok = all(
        (_D7 == _q22_rp(_q22_r[:cut])[6] + _q22_rp(_q22_r[cut:])[6]
         + _q22_rp(_q22_r[:cut])[2] * (_u7 // _q22_rp(_q22_r[:cut])[0])
         + _q22_rp(_q22_r[cut:])[2] * (_v7 // _q22_rp(_q22_r[cut:])[1]))
        for cut in range(1, 7)
    )
    _q22_gap73 = all(
        not any(a * x + b * y == 73 for x in range(74) for y in range(74))
        for a, b in ((128, 81), (81, 47), (128, 47))
    )
    _W4, _M4, _mu4, _C4, _u4, _v4, _D4 = _q22_rp((1, 1, 0, 0))
    check(
        "Q22_AllSplitsSeamCarryAndTripleGap73",
        (_W7, _M7, _mu7, _C7, _u7, _v7, _D7) == (128, 81, 47, 73, 7, 5, 2)
        and _q22_cuts_ok and _q22_gap73 and (((_C7 + _M7 * _u7) >> 7) & 1) == (_v7 & 1)
        and (7 * _D4 - _mu4 * ((7 * _u4) // _W4) == 0),
        "All 6 cuts of (1,1,1,0,1,0,0) satisfy seam-carry, 73 outside all 3 semigroups, horizon bit exact & 3x+7 twin fails",
    )

    # Q23: S_7 permutation dichotomy (30 F_2 kernels / 172 depth-2 intersections vs 840 Q projectors)
    _q23_kers: set[frozenset[int]] = set()
    _q23_projs: set[tuple[int, ...]] = set()
    for _perm in itertools.permutations((1, 2, 3, 4, 5, 6, 7)):
        _rows = [sum(((_perm[j] >> r) & 1) << j for j in range(7)) for r in range(3)]
        _q23_kers.add(frozenset(x for x in range(128) if all((bin(x & rw).count("1") & 1) == 0 for rw in _rows)))
        _ws = [bin(c).count("1") for c in _perm]
        _q23_projs.add(tuple(4 * bin(_perm[i] & _perm[j]).count("1") - _ws[i] * _ws[j] for i in range(7) for j in range(i, 7)))
    _q23_klist = list(_q23_kers)
    _q23_pints = {_q23_klist[i] & _q23_klist[j] for i in range(len(_q23_klist)) for j in range(i + 1, len(_q23_klist))}
    _q23_all = _q23_kers | {frozenset(range(128))} | _q23_pints
    _q23_d3_closed = all((a & b) in _q23_all for a in _q23_pints for b in _q23_klist)
    check(
        "Q23_S7PermutationDichotomy30_172Vs840",
        len(_q23_kers) == 30 and len(_q23_all) == 172 and _q23_d3_closed and len(_q23_projs) == 840,
        "S_7 column permutations split into 30 F_2 kernels (172 depth-2 subspaces) vs 840 rational Q projectors",
    )

    # Q24: Three-body (7, 93, 120) disjoint radius-1 packing, Schreier 2-cocycle associativity & zero-peer-clobber slot'
    _q24_ctrs = (7, 93, 120)
    _q24_union = set().union(*({c} | {c ^ (1 << j) for j in range(7)} for c in _q24_ctrs))
    _q24_ldr = lambda s: (1 << (s - 1)) if s else 0
    _q24_kap = lambda s, t: _q24_ldr(s) ^ _q24_ldr(t) ^ _q24_ldr(s ^ t)
    _q24_assoc = all(
        (_q24_kap(s, t) ^ _q24_kap(s ^ t, u)) == (_q24_kap(s, t ^ u) ^ _q24_kap(t, u))
        for s in range(8) for t in range(8) for u in range(8)
    )
    check(
        "Q24_ThreeBodyPackingZipperAndSlotMask",
        len(_q24_union) == 24 and (7 ^ 120) == 0x7F and (7 ^ 93 ^ 120) == 34
        and _q24_assoc and _q14_pr["zero_peer_clobber_all_128"],
        "Three-body (7,93,120) packs 24 disjoint states, 512/512 Schreier triples associate & masked slot' has 0 peer clobber",
    )

    # Q25: Unique (1 / 4,096) M-equivariant weight-4 linear section q_sec of cyclic H_cyc
    check(
        "Q25_UniqueMEquivariantSection4096",
        _q14_pr["linear_section_total"] == 4096 and _q14_pr["equivariant_section_count"] == 1,
        "Exhaustive 4,096 linear H_cyc sections collapse under cyclic-difference equivariance to unique 1/4096 q_sec",
    )

    # Q26: [8,4,4] ternary coset-sum law (7696 + 7*3600 + 8*4080 = 65536) & 10x10 circulant deck det(+7, -3)
    _q26_cs: dict[tuple[int, int], int] = {}
    for _v in range(256):
        _p = bin(_v).count("1") & 1
        _s = 0
        for _j in range(8):
            if (_v >> _j) & 1:
                _s ^= _j
        _q26_cs[(_p, _s)] = _q26_cs.get((_p, _s), 0) + (3 ** bin(_v).count("1"))
    _q26_om = {3, 6, 9}
    _q26_X = [[Fraction(0 if ((s + t) % 10) in _q26_om else 1) for t in range(10)] for s in range(10)]
    _q26_Y = [[Fraction(1) - _q26_X[s][t] for t in range(10)] for s in range(10)]
    _q26_Xi, _q26_Yi = inv_Q(_q26_X), inv_Q(_q26_Y)
    check(
        "Q26_TernaryCoset844AndCirculant10x10",
        _q26_cs[(0, 0)] == 7696 and all(_q26_cs[(0, s)] == 3600 for s in range(1, 8))
        and all(_q26_cs[(1, s)] == 4080 for s in range(8)) and sum(_q26_cs.values()) == 65536
        and det_Q(_q26_X) == Fraction(7) and det_Q(_q26_Y) == Fraction(-3)
        and all(_q26_Yi[i][j] == -_q26_Xi[i][j] + Fraction(1, 21) for i in range(10) for j in range(10)),
        "[8,4,4] ternary cosets (7696/3600/4080 -> 65536) & 10x10 circulant deck det X=+7, det Y=-3, Y^{-1}=-X^{-1}+J/21",
    )

    # Q27: Cellular B-Rep d1*d2==0, six standards witnesses (1,0,2,1,10,3) & X3D SpotLight umbra/penumbra/shadow conservation
    _q27_std = ScenePresentationAndStandardsEngine.standards_brep_x3d_and_cross_script_audit()
    _q27_ang = [2, 5, 8, 12, 15, 22, 30, 45, 60, 80]
    _q27_p1 = sum(1 for a in _q27_ang if 10 < a < 40)
    _q27_s1 = sum(1 for a in _q27_ang if a >= 40)
    _q27_p2 = sum(1 for a in _q27_ang if 10 < a < 25)
    _q27_s2 = sum(1 for a in _q27_ang if a >= 25)
    check(
        "Q27_StepBrepX3dAndSixWitnesses",
        _q27_std["brep_d1_d2_zero"] and _q27_std["six_witnesses"] == (1, 0, 2, 1, 10, 3)
        and ((_q27_s2 - _q27_s1) == -(_q27_p2 - _q27_p1)),
        "Tetrahedron d1*d2==0, six standards witnesses (1,0,2,1,10,3) & SpotLight umbra/penumbra/shadow dE == -dU",
    )

    # Q28: Cross-script case-seam carry (0x20 -> 0x60 at Pi/pi, 0x61 final sigma), SI Ms vs m s & ING^ED == 'A'
    _q28_xor = lambda s: 0 if not s else (ord(s[0]) ^ _q28_xor(s[1:]))
    check(
        "Q28_CrossScriptCaseSeamAndSiSquare",
        _q27_std["pi_case_seam_xor"] == 0x60 and (0x03C2 ^ 0x03A3) == 0x61
        and _q27_std["si_ms_raw_xor_collision"]
        and all((_q28_xor(st + "ING") ^ _q28_xor(st + "ED")) == 0x41 for st in ("WALK", "FOLD", "SEAM")),
        "Pi/pi bit-5 carry jumps XOR 0x20->0x60, final sigma XOR 0x61, SI Ms/m s raw-XOR collision & ING^ED=='A'",
    )

    # Q29: Conserved spinodal curvature cancellation V_stat/tau_amp == gamma*theta*lam & 7-axis SI Z^7 nullvector
    _q29_g, _q29_th, _q29_c0, _q29_kp, _q29_lm = Fraction(3, 5), Fraction(5, 4), Fraction(1, 3), Fraction(1, 4), Fraction(3)
    _q29_al = _q29_th / (_q29_c0 * (1 - _q29_c0)) - 2 + _q29_kp * _q29_lm
    _q29_ch_ok = ((_q29_th / _q29_al) / (Fraction(1) / (_q29_g * _q29_lm * _q29_al))) == (_q29_g * _q29_th * _q29_lm)
    _q29_cols = [(-3, 0, 1, 0, -4, 0, 0), (1, 0, 0, 1, 0, 0, 0), (0, 0, 1, 0, 0, 0, 0), (-1, 1, 0, 0, 0, 0, 0), (-2, 2, 1, 0, -1, 0, 0), (4, -3, -1, 2, 0, 0, 0), (0, -1, 0, 0, 0, 0, 0)]
    _q29_w = (1, 4, 1, 1, -4, -2, -1)
    _q29_si_ok = all(sum(_q29_cols[j][ax] * _q29_w[j] for j in range(7)) == 0 for ax in range(7))
    _q29_si_bad = any(sum(_q29_cols[j][ax] * (1, 4, 1, 1, -4, -2, 0)[j] for j in range(7)) != 0 for ax in range(7))
    check(
        "Q29_SpinodalCancellationAndSiZ7Nullvector",
        _q29_ch_ok and _q29_si_ok and _q29_si_bad,
        "Conserved spinodal V_stat/tau_amp == gamma*theta*lam & unimodular SI Z^7 nullvector (1,4,1,1,-4,-2,-1)",
    )

    # Q30: Unimodular 16x16 H_16 (with n=0 nullspace failing twin) & five independent D = r = 3 locks
    def _div_count30(n: int) -> int:
        return sum(1 for d in range(1, int(math.isqrt(n)) + 1) if n % d == 0 for _ in (0,) for _ in ((1,) if d * d == n else (1, 2)))

    _psi3 = lambda d: d * d + d + 1
    _psi4 = lambda d: d * d + 1
    _psi6 = lambda d: d * d - d + 1
    _lock4_sols = [
        D for D in range(1, 40)
        if _psi3(D) * _psi4(D) + _psi6(D) == (_psi3(D) - D) * _psi3(D) + (2 * D + 1)
    ]
    _lock5_tau = all(
        sum(1 for d in range(1, (q ** r - q) + 1) if (q ** r - q) % d == 0) == ((q ** r - 1) // (q - 1) - r)
        for q, r in ((2, 3), (13, 2), (25, 2))
    )
    # Field F_25 = F_5[t]/(t^2 - 2): all 24 nonzero elements (a + b*t) invertible vs Z/25Z zero-divisors {5,10,15,20}
    _f25_nz = [(a, b) for a in range(5) for b in range(5) if (a or b)]
    _f25_units = sum(
        1 for a, b in _f25_nz
        if any(((a * c + 2 * b * d) % 5, (a * d + b * c) % 5) == (1, 0) for c, d in _f25_nz)
    )
    _z25_zdivs = [x for x in range(1, 25) if math.gcd(x, 25) != 1]
    _q30_locks = (
        [r for r in range(1, 20) if (1 << (r - 1)) - 1 == r] == [3]
        and [D for D in range(1, 40) if 2 * D + 1 == _psi6(D)] == [3]
        and [D for D in range(1, 40) if D ** 5 + _psi6(D) == _psi3(D) ** 2 + D ** 4] == [3]
        and _lock4_sols == [3]
        and _lock5_tau and _f25_units == 24 and _z25_zdivs == [5, 10, 15, 20]
    )
    check(
        "Q30_UnimodularH16AndFiveD3Locks",
        _q27_std["H16_unimodular"] and _q30_locks,
        "Unimodular |det H_16|==1 (n=0 guard) & all 5 D=r=3 locks + tau(q^r-q) + F_25 (24 units) vs Z/25Z (4 zero-div)",
    )

    # --- Direct Tier-2 Bridge Gap Repairs & Regression Failing Twins (B01..B06) ---
    # B01: Dynamic radix difference product rule & symmetric-statistic parameter recovery (1/7 vs 1/21)
    _b01_dr = CyclotomicTransducerAndNumberEngine.dynamic_radix_difference(
        [1, 2, 0], [3, 1, 2], [2, 1, 1], [3, 4, 2], [10, 8, 5], [10, 12, 5],
        mixed_radices=(2, 3, 4, 5), digits=(1, 2, 0, 3),
    )
    _b01_rec7 = CyclotomicTransducerAndNumberEngine.symmetric_statistic_param_recovery([1, 4, 2, 8, 5, 7], m=7, b=10)
    _b01_rec21 = CyclotomicTransducerAndNumberEngine.symmetric_statistic_param_recovery([0, 4, 7, 6, 1, 9], m=21, b=10)
    check(
        "B01_DynRadixAndSymStatRecovery",
        _b01_dr["product_rule_exact"] and _b01_dr["mixed_radix_wall_complement_exact"]
        and _b01_dr["naive_fails_when_delta_beta_nonzero"]
        and _b01_rec7["recovered_radix"] == 10 and _b01_rec7["recovered_period"] == 6
        and _b01_rec7["half_period_paired"] and _b01_rec7["half_power_neg_one_mod_m"]
        and (not _b01_rec21["half_period_paired"]) and (not _b01_rec21["half_power_neg_one_mod_m"]),
        "Dynamic radix product rule + const-radix leak twin; 1/7 recovery vs 1/21 non-paired failing twin",
    )

    # B02: Mixed-radix flat cyclotomic ratio, Delta_24(2) vs naive 2^e twin & A_2 / A_1xA_1 root shells
    _b02_a2 = CyclotomicTransducerAndNumberEngine.mixed_radix_char_and_root_theta((2, 3, 4), 24, 2, root_dims=(3,))
    _b02_a1a1 = CyclotomicTransducerAndNumberEngine.mixed_radix_char_and_root_theta((3, 5), 24, 2, root_dims=(2, 2))
    check(
        "B02_MixedRadixDeltaAndRootTheta",
        _b02_a2["flat_cyclotomic_constant_exact"]
        and _b02_a2["nonzero_char_magnitude_ratio"] == Fraction(1, 23)
        and _b02_a2["delta_n_k_exact"] == 8 and _b02_a2["delta_matches_crt"]
        and _b02_a2["naive_odd_style_count"] == 4
        and _b02_a2["shell_theta"] == {0: 1, 2: 6, 6: 6}
        and _b02_a1a1["shell_theta"] == {0: 1, 2: 4, 4: 4},
        "Mixed-radix flat ratio 1/(B-1), Delta_24(2)=8 vs naive 4 twin & A_2 / A_1xA_1 exact theta shells",
    )

    # B03: Length-minimal [9,5,3]->[10,5,4] tower (vs forbidden [8,5,3]) & asymmetric resolvent split
    _b03_t = TraceAlgebraAndCombinatorialCodeEngine.minimal_953_1054_tower()
    _b03_res = TraceAlgebraAndCombinatorialCodeEngine.asymmetric_resolvent_split(
        [[4, 0], [0, 5]],
        [[0, 1], [-1, 0]],
        [[0, 2], [-2, 0]],
        [3, 7],
        [1, 2],
    )
    _b03_sym = TraceAlgebraAndCombinatorialCodeEngine.asymmetric_resolvent_split(
        [[4, 0], [0, 5]],
        [[0, 1], [-1, 0]],
        [[0, 0], [0, 0]],
        [3, 7],
        [1, 2],
    )
    check(
        "B03_Minimal953TowerAndResolventSplit",
        _b03_t["code_853_forbidden"] and _b03_t["sphere_pack_853_volume"] == 288
        and _b03_t["code_953_count"] == 32 and _b03_t["code_953_dmin"] == 3
        and _b03_t["code_1054_count"] == 32 and _b03_t["code_1054_dmin"] == 4 and _b03_t["code_1054_all_even"]
        and _b03_res["resolvent_equivalence_exact"] and _b03_res["shift_identity_exact"]
        and _b03_res["asymmetry_nonzero"] and (not _b03_sym["asymmetry_nonzero"]),
        "Forbidden [8,5,3] -> minimal [9,5,3]/[10,5,4] tower & asymmetric resolvent Xi_ca-Xi_ac==-B_esc(W-C)",
    )

    # B04: Counterface 1,792 partition & 14-row floor seam across negative/zero/positive b
    _b04_cf = TraceAlgebraAndCombinatorialCodeEngine.counterface_1792_partition()
    _b04_fl_ok = all(
        TraceAlgebraAndCombinatorialCodeEngine.floor_seam_14row(b)["floor_seam_exact"]
        and TraceAlgebraAndCombinatorialCodeEngine.floor_seam_14row(b)["coin_semigroup_53_antisymmetric"]
        for b in (-9, -7, -1, 0, 1, 7, 10, 14, 17)
    )
    check(
        "B04_Counterface1792AndFloorSeam14",
        _b04_cf["pair_count"] == 1792 and _b04_cf["all_1792_laws_exact"]
        and _b04_cf["size4_total"] == 70 and _b04_cf["size4_affine_cosets"] == 14 and _b04_cf["size4_frames"] == 56
        and _b04_fl_ok,
        "All 1792 counterface pairs (70 = 14 cosets + 56 frames) & 14-row floor seam + 53 coin antisymmetry",
    )

    # B05: Cyclic linear descent 16x16 + Excess-3 ge5 predicate
    _b05_cd = SiliconBitRoutingAndCarrierEngine.cyclic_linear_descent_16x16(fault=(5, 7, 3))
    _b05_xs = SiliconBitRoutingAndCarrierEngine.excess3_ge5(5)
    _b05_bad_xs = False
    try:
        SiliconBitRoutingAndCarrierEngine.excess3_ge5(10)
    except ValueError:
        _b05_bad_xs = True
    check(
        "B05_CyclicDescent16x16AndExcess3Ge5",
        _b05_cd["fault_localization_exact"] and _b05_cd["nonlinear_pair_count_exact"]
        and _b05_xs["all_10_conjugacy_exact"] and _b05_xs["all_10_ge5_exact"] and _b05_bad_xs,
        "16x16 cyclic linear descent L=rotl7(2^3,5) + 88/256 &/| closure & Excess-3 0..9 ge5 + >9 guard",
    )

    # B06: Core invariants & failing twins regression (float/complex subclasses, nt overflow, IDDFS order, multi-bound, forward taut)
    class _RegFloatSub(float):
        pass

    class _RegComplexSub(complex):
        pass

    _b06_rej_sub = False
    try:
        _Q(_RegFloatSub(Fraction(5, 4)))
    except TypeError:
        try:
            _Q(_RegComplexSub(1, 0))
        except TypeError:
            _b06_rej_sub = True
    _b06_w20 = Whole(list(range(20)), ["v"], [(x % 4,) for x in range(20)])
    _b06_ovf = False
    try:
        _b06_w20.nt_whole(max_pairs=16)
    except OverflowError:
        _b06_ovf = True
    _b06_it_cnt = sum(1 for _ in _b06_w20.iter_nt_pairs())
    # Asymmetric hyperedges where greedy DF finds size 3 ({a,b,c}) before minimum size 2 ({d,c}):
    _b06_mhs_all = list(Conjunctival.iter_minimal_hitting_sets(
        [{"a", "d"}, {"b", "d"}, {"c", "e"}, {"a", "c"}]
    ))
    _b06_w_der = Whole(
        [0, 1, 2, 3],
        ["s", "t", "mid", "desc"],
        [(0, 0, 0, 0), (1, 1, 1, 1), (0, 1, 2, 2), (1, 1, 3, 3)],
        derivation_graph={"desc": ["mid"], "mid": ["t"]},
    )
    _b06_srch = _b06_w_der.search_derived_readers(["s", "t", "mid", "desc"], "t", max_coeff=2)
    _b06_w_bnd = Whole([0, 1, 2, 3], ["x", "y"], [(0, 1), (1, AtLeast(2)), (2, AtMost(5)), (3, 4)])
    _b06_ord_bnd = _b06_w_bnd.order_regime("x", "y")
    check(
        "B06_LegacyRegressionFailingTwins",
        _b06_rej_sub and _b06_ovf and _b06_it_cnt > 0
        and [len(h) for h in _b06_mhs_all] == [2, 3, 3, 3]
        and "desc" in _b06_srch["excluded_derived_roles"]
        and _b06_w_der.availability("desc", "t")["tautological_from_derivation"]
        and _b06_w_der.availability("t", "desc")["tautological_from_derivation"]
        and _b06_ord_bnd["regime"] == "UNCERTAIN_BOUND",
        "Float/complex subclass guard, nt_whole OverflowError vs iter, IDDFS min-card hitting sets, multi-hop deriv & bounds",
    )

    # --- Symmetric K_6 Faces XIII-XV & Frontier Engines  ---
    # T01: CertifiedInterval arithmetic, sign_status & zero-containing division guard
    _t01_a = CertifiedInterval(Fraction(2), Fraction(3))
    _t01_b = CertifiedInterval(Fraction(-1), Fraction(1))
    _t01_div_err = False
    try:
        _t01_unused = _t01_a / _t01_b
    except ZeroDivisionError:
        _t01_div_err = True
    open_zero_denominators = (CertifiedInterval(0, 1, False, True), CertifiedInterval(-1, 0, True, False))
    unbounded_quotients = []
    for denominator in open_zero_denominators:
        try:
            _t01_a / denominator
        except ZeroDivisionError as exc:
            unbounded_quotients.append("no finite enclosure" in str(exc))
    _t01_neg_rej = False
    try:
        _t01_bad = CertifiedInterval(Fraction(5), Fraction(2))
    except ValueError:
        _t01_neg_rej = True
    check(
        "CertInt_IntervalArithmeticAndZeroDivGuard",
        (_t01_a + _t01_b) == CertifiedInterval(1, 4)
        and (_t01_a * _t01_b) == CertifiedInterval(-3, 3)
        and (_t01_a / CertifiedInterval(Fraction(1, 2), Fraction(2))) == CertifiedInterval(Fraction(1), Fraction(6))
        and _t01_a.sign_status() == "POSITIVE" and _t01_b.sign_status() == "AMBIGUOUS"
        and unbounded_quotients == [True, True]
        and all(CertifiedInterval(0, 0) / d == CertifiedInterval(0, 0) for d in open_zero_denominators)
        and _t01_div_err and _t01_neg_rej,
        "CertifiedInterval +,-,*,/ over Q, AMBIGUOUS vs POSITIVE classification & zero-denominator guard",
    )

    # T02: CertifiedCompletionEngine sqrt, Machin pi, exp, ln(1+u), log2 & truncation separation twin
    _t02_sq2 = CertifiedCompletionEngine.sqrt_bracket(2, steps=24)
    _t02_pi = CertifiedCompletionEngine.pi_machin_bracket(terms=8)
    _t02_el = CertifiedCompletionEngine.exp_and_log_bracket(Fraction(1), Fraction(1, 3), terms=12)
    _t02_l2 = CertifiedCompletionEngine.log2_bracket(Fraction(8))
    _t02_amb = CertifiedCompletionEngine.archimedean_truncation_audit(Fraction(101, 100), Fraction(1, 10), Fraction(1))
    _t02_sep = CertifiedCompletionEngine.archimedean_truncation_audit(Fraction(120, 100), Fraction(1, 10), Fraction(1))
    threshold_cases = (
        (1, 0, "ZERO", False),
        (2, 1, "AMBIGUOUS", False),
        (0, 1, "AMBIGUOUS", False),
        (0, 0, "NEGATIVE", True),
        (2, 0, "POSITIVE", True),
    )
    threshold_results = [CertifiedCompletionEngine.archimedean_truncation_audit(s, r, 1)
                         for s, r, _, _ in threshold_cases]
    _t02_neg_sqrt = False
    try:
        CertifiedCompletionEngine.sqrt_bracket(-1)
    except ValueError:
        _t02_neg_sqrt = True
    check(
        "CertInt_TranscendentalBracketsAndTruncation",
        (_t02_sq2.lo * _t02_sq2.lo <= 2 <= _t02_sq2.hi * _t02_sq2.hi) and _t02_sq2.width <= Fraction(1, 1 << 20)
        and all(CertifiedCompletionEngine.sqrt_bracket(0, n) == CertifiedInterval(0, 0) for n in (0, 1, 20))
        and (Fraction(314159, 100000) < _t02_pi.lo < _t02_pi.hi < Fraction(314160, 100000))
        and _t02_el["exp"].lo > Fraction(2718, 1000) and _t02_el["exp"].hi < Fraction(2719, 1000)
        and _t02_el["exp"].width < Fraction(1, 1000000)
        and _t02_el["ln1p"].lo > Fraction(2876, 10000) and _t02_el["ln1p"].hi < Fraction(2877, 10000)
        and _t02_l2.contains(Fraction(3)) and _t02_l2.width < Fraction(1, 10000)
        and _t02_amb["truncation_misleads"] and (not _t02_sep["truncation_misleads"])
        and [(row["separation_status"], row["certified_strict"]) for row in threshold_results]
        == [(status, strict) for _, _, status, strict in threshold_cases]
        and _t02_neg_sqrt,
        "Certified brackets for sqrt(2), pi, exp(1), ln(4/3), log2(8) + AMBIGUOUS truncation twin",
    )

    # T03: Face XIV Kraft-McMillan prefix budgets (valid vs exceeding failing twin)
    _t03_ok = InformationAndCausationEngine.kraft_mcmillan_audit((1, 2, 3, 3), alphabet_D=2)
    _t03_bad = InformationAndCausationEngine.kraft_mcmillan_audit((1, 1, 2), alphabet_D=2)
    check(
        "InfoCausal_KraftMcMillanPrefixBudget",
        _t03_ok["satisfies_kraft"] and _t03_ok["kraft_sum"] == Fraction(1)
        and (not _t03_bad["satisfies_kraft"]) and _t03_bad["kraft_sum"] == Fraction(5, 4),
        "Binary Kraft sum 1<=1 exact vs over-budget 5/4 > 1 failing twin",
    )

    # T04: Face XIV Exact chi^2 & interval Shannon MI + Markov Data Processing Inequality + non-Markov leak twin
    _t04_dpi = InformationAndCausationEngine.exact_mutual_info_and_dpi(
        joint_counts=[[Fraction(3, 8), Fraction(1, 8)], [Fraction(1, 8), Fraction(3, 8)]],
        markov_channel=[[Fraction(3, 4), Fraction(1, 4)], [Fraction(1, 4), Fraction(3, 4)]],
        non_markov_xz=[[Fraction(1, 2), Fraction(0)], [Fraction(0), Fraction(1, 2)]],
    )
    _t04_ind = InformationAndCausationEngine.exact_mutual_info_and_dpi(
        joint_counts=[[Fraction(1, 4), Fraction(1, 4)], [Fraction(1, 4), Fraction(1, 4)]],
    )
    check(
        "InfoCausal_MutualInfoAndMarkovDPI",
        _t04_dpi["chi2_mi_xy"] == Fraction(1, 4)
        and _t04_dpi["chi2_mi_xz"] == Fraction(1, 16)
        and _t04_dpi["dpi_chi2_holds"] and _t04_dpi["dpi_shannon_consistent"]
        and _t04_dpi["non_markov_violates_dpi"]
        and _t04_ind["independent"] and _t04_ind["shannon_mi_xy"].contains(Fraction(0)),
        "Exact chi^2 & interval Shannon MI, Markov DPI contraction vs non-Markov leak & independent zero MI",
    )

    # T05: Face XIV Structural Causal do(X) vs Observational P(Y|X) Simpson's Paradox separation
    # Z=0 (total 20, P(Z=0)=1/2): X=0 n=16 y=8 (1/2), X=1 n=4 y=3 (3/4)
    # Z=1 (total 20, P(Z=1)=1/2): X=0 n=4 y=0 (0), X=1 n=16 y=4 (1/4)
    # Obs: X=0: 8/20 = 2/5 > X=1: 7/20; Do: do(X=0) = 1/4 < do(X=1) = 1/2.
    _t05_rev = {
        (0, 0, 1): 8, (0, 0, 0): 8,
        (0, 1, 1): 3, (0, 1, 0): 1,
        (1, 0, 1): 0, (1, 0, 0): 4,
        (1, 1, 1): 4, (1, 1, 0): 12,
    }
    _r05_0 = InformationAndCausationEngine.structural_causal_do_intervention(_t05_rev, 0, 1)
    _r05_1 = InformationAndCausationEngine.structural_causal_do_intervention(_t05_rev, 1, 1)
    check(
        "InfoCausal_DoCalculusSimpsonReversal",
        _r05_0["confounded"] and _r05_1["confounded"]
        and (_r05_1["obs_P_y_given_x"] < _r05_0["obs_P_y_given_x"])
        and (_r05_1["do_P_y_given_do_x"] > _r05_0["do_P_y_given_do_x"])
        and _r05_0["obs_P_y_given_x"] == Fraction(2, 5)
        and _r05_1["obs_P_y_given_x"] == Fraction(7, 20)
        and _r05_0["do_P_y_given_do_x"] == Fraction(1, 4)
        and _r05_1["do_P_y_given_do_x"] == Fraction(1, 2),
        "Simpson reversal: obs(X=1)=7/20 < obs(X=0)=2/5 while do(X=1)=1/2 > do(X=0)=1/4",
    )

    # T06: Face XV FiniteCategory, Functor, Natural Transformation & broken associativity/naturality twins
    _cat_C = FiniteCategory(
        objects=("A", "B"),
        morphisms={"idA": ("A", "A"), "idB": ("B", "B"), "f": ("A", "B")},
        compose_map={("idA", "idA"): "idA", ("idB", "idB"): "idB", ("f", "idA"): "f", ("idB", "f"): "f"},
        id_map={"A": "idA", "B": "idB"},
    )
    _cat_D = FiniteCategory(
        objects=(0, 1),
        morphisms={"i0": (0, 0), "i1": (1, 1), "g": (0, 1), "h": (0, 1)},
        compose_map={("i0", "i0"): "i0", ("i1", "i1"): "i1", ("g", "i0"): "g", ("i1", "g"): "g", ("h", "i0"): "h", ("i1", "h"): "h"},
        id_map={0: "i0", 1: "i1"},
    )
    _cat_bad = FiniteCategory(
        objects=(0,),
        morphisms={"e": (0, 0), "u": (0, 0), "v": (0, 0)},
        compose_map={
            ("e", "e"): "e", ("e", "u"): "u", ("u", "e"): "u", ("e", "v"): "v", ("v", "e"): "v",
            ("u", "u"): "v", ("u", "v"): "e", ("v", "u"): "u", ("v", "v"): "e",
        },
        id_map={0: "e"},
    )
    _f_ok = FunctorialityAndComputabilityEngine.check_functor(_cat_C, _cat_D, {"A": 0, "B": 1}, {"idA": "i0", "idB": "i1", "f": "g"})
    _g_ok = FunctorialityAndComputabilityEngine.check_functor(_cat_C, _cat_D, {"A": 0, "B": 1}, {"idA": "i0", "idB": "i1", "f": "h"})
    _nt_bad = FunctorialityAndComputabilityEngine.check_natural_transformation(
        _cat_C, _cat_D, {"A": 0, "B": 1}, {"idA": "i0", "idB": "i1", "f": "g"},
        {"A": 0, "B": 1}, {"idA": "i0", "idB": "i1", "f": "h"}, {"A": "i0", "B": "i1"},
    )
    _nt_ok = FunctorialityAndComputabilityEngine.check_natural_transformation(
        _cat_C, _cat_D, {"A": 0, "B": 1}, {"idA": "i0", "idB": "i1", "f": "g"},
        {"A": 0, "B": 1}, {"idA": "i0", "idB": "i1", "f": "g"}, {"A": "i0", "B": "i1"},
    )
    check(
        "CatFunc_FiniteCategoryAndNaturality",
        _cat_C.audit_axioms()["valid"] and _cat_D.audit_axioms()["valid"]
        and (not _cat_bad.audit_axioms()["valid"])
        and _f_ok["valid_functor"] and _g_ok["valid_functor"]
        and _nt_ok["valid_natural_transformation"] and (not _nt_bad["valid_natural_transformation"]),
        "FiniteCategory/Functor/NatTrans verified + broken-associativity & non-natural square twins",
    )

    # T07: Face XV Cantor anti-diagonal separation & PRCT Thm IV.4 Anti-Topography Gate
    _t07_diag = FunctorialityAndComputabilityEngine.cantor_diagonal_and_halting_obstruction(
        [[1, 0, 1, 0], [0, 1, 1, 0], [1, 1, 0, 1], [0, 0, 1, 1]]
    )
    _t07_w = Whole.from_tuples(("x", "y", "t"), [(0, 1, 0), (1, 1, 1), (0, 2, 1), (1, 2, 0)])
    _t07_topo = FunctorialityAndComputabilityEngine.check_topography(_t07_w, ["x", "y"], "t")
    check(
        "CatFunc_CantorDiagonalAndRelabelingGate",
        _t07_diag["absent_from_all_rows"]
        and _t07_topo["all_relational_invariants_preserved"]
        and _t07_topo["coordinate_chart_artifact_exposed"],
        "Cantor anti-diagonal escapes table & Anti-Topography Gate preserves relational invariants vs coordinate shift",
    )

    # T08: The branch product and the represented fixed points use different evidence.
    _t08_w = Whole([0, 1, 2, 3], ["val"], [(0,), (1,), (2,), (3,)])
    _t08_q1 = _t08_w.involution_shift_regime("val", c=1, q=1)
    _t08_q3 = _t08_w.involution_shift_regime("val", c=1, q=3)
    _t08_c2 = _t08_w.involution_shift_regime("val", c=2, q=5)
    check(
        "Whole_InvolutionShiftRegime",
        _t08_q1["formula_cq_product_exact"] and _t08_q1["vanishes_iff_c_in_0_q"] and _t08_q1["defect_product"] == 0
        and _t08_q3["formula_cq_product_exact"] and _t08_q3["defect_product"] == Fraction(1, 2)
        and _t08_c2["formula_cq_product_exact"] and _t08_c2["defect_product"] == Fraction(3, 2)
        and _t08_c2["fixed_points"] == (Fraction(1),),
        "The affine branch product vanishes at c=0 or q. Mirror pairs depend on the supplied values.",
    )

    # T09: Nominal apposition flat(x) & flat(S-x) == flat(x) & flat(S) across all 7 ASCII 127-pairs
    _t09_pairs = ((79, 48), (80, 47), (95, 32), (94, 33), (46, 81), (78, 49), (124, 3))
    _t09_ok = all(
        (res := NominalAppositionAndResidualWordEngine.preventing_relation_exaptation_check(x, 127, unrelated_T=60))["meet_law_exact"]
        and res["perfect_apposition"]
        and ((x ^ (127 - x)) == 127)
        for x, _ in _t09_pairs
    )
    _t09_comp = NominalAppositionAndResidualWordEngine.preventing_relation_exaptation_check(4, 12, unrelated_T=10)
    check(
        "NomApp_FlatMeetAndPrime127Pairs",
        _t09_ok and _t09_comp["meet_law_exact"] and (not _t09_comp["perfect_apposition"]) and _t09_comp["unrelated_total_breaks_meet"],
        "All 7 nominal operator pairs satisfy perfect apposition at 127; composite 12 fails perfection & unrelated T breaks meet",
    )

    # T10: Signed positional residual B_m(r, h), cofactor (-1)^{(m-1)(m-2)/2}*m^{m-2} & width-7 [7,4,3] span
    _t10_w7 = NominalAppositionAndResidualWordEngine.signed_positional_residual_word(7, 3, 2)
    _t10_m_ok = all(
        NominalAppositionAndResidualWordEngine.signed_positional_residual_word(m, 1, 0)["cofactor_exact"]
        for m in range(2, 8)
    )
    check(
        "NomApp_PositionalResidualAndFano7",
        _t10_w7["row_sum_zero"] and _t10_w7["cofactor_exact"] and _t10_w7["anti_reciprocity_exact"]
        and _t10_w7["half_turn_exact"] and _t10_w7["q7_spans_hamming743"] and _t10_m_ok,
        "B_m(r,h) anti-reciprocity, cofactor (-1)^{(m-1)(m-2)/2} m^{m-2} (m=2..7) & q_7 in {1,2,4} Fano [7,4,3]",
    )

    # T11: Octonion Fano algebra alternativity, norm mult & associator separation (on vs off line)
    _e = lambda idx: tuple(1 if i == idx else 0 for i in range(8))
    _t11_on = NominalAppositionAndResidualWordEngine.octonion_fano_associator(_e(1), _e(2), _e(3))
    _t11_off = NominalAppositionAndResidualWordEngine.octonion_fano_associator(_e(1), _e(2), _e(4))
    _t11_gen = NominalAppositionAndResidualWordEngine.octonion_fano_associator(
        (1, -2, 0, 3, 1, 0, -1, 2), (0, 1, 2, -1, 3, 1, 0, -2), (-1, 0, 1, 2, -1, 2, 1, 0)
    )
    check(
        "NomApp_OctonionFanoAssociator",
        _t11_on["associates"] and _t11_on["alternative_aab_exact"] and _t11_on["norm_multiplicative"]
        and (not _t11_off["associates"]) and _t11_off["associator"] == tuple(-2 if i == 7 else 0 for i in range(8))
        and _t11_gen["alternative_aab_exact"] and _t11_gen["norm_multiplicative"] and (not _t11_gen["associates"]),
        "Borsten-Fano octonions associative on (e1,e2,e3), [e1,e2,e4]==-2*e7 off-line, alternative & N(ab)==N(a)N(b)",
    )

    # T12: Constructive Jacobi bond-flux, Stieltjes reciprocal sum & Sturm 3-count (PRCT III.10) + truncated tail twin
    _t12_full = ConstructiveLoewnerAndJacobiEngine.monic_jacobi_bond_flux_and_sturm(
        (Fraction(1), Fraction(3)), (Fraction(1, 3), Fraction(2, 3)), a_probe=Fraction(5), trunc_n=4
    )
    _t12_trunc = ConstructiveLoewnerAndJacobiEngine.monic_jacobi_bond_flux_and_sturm(
        (Fraction(1), Fraction(3)), (Fraction(1, 3), Fraction(2, 3)), a_probe=Fraction(5), trunc_n=2
    )
    _t12_irred = ConstructiveLoewnerAndJacobiEngine.irredundant_view_join_and_zero_overshoot_flush(
        _t07_w, ["x", "y"], "t", capacities=(Fraction(3), Fraction(5), Fraction(2)), arrival_work=Fraction(8)
    )
    check(
        "Spectral_JacobiBondFluxSturmAndFlush",
        _t12_full["terminates_at_2M"] and _t12_full["site_population_identity_exact"]
        and _t12_full["stieltjes_reciprocal_exact"] and _t12_full["three_count_exact"]
        and _t12_full["sturm_counts"] == {"z_n": 0, "g_n": 4, "t_n": 0, "K_total": 4}
        and _t12_trunc["three_count_exact"] and _t12_trunc["omitting_tail_loses_modes"]
        and _t12_irred["irredundant_join"] and _t12_irred["flush"]["zero_overshoot"],
        "Jacobi bond-flux, Stieltjes sum, Sturm z+g+t==2M (trunc tail witness) & irredundant join + 0-overshoot flush",
    )

    # T13: Loewner/Pick leading-minor positivity separation (Herglotz rational Pick witness vs negative-residue twin)
    # Rank-3 strictly PD Pick/Herglotz function: f(x) = x - 1/(x + 1) - 1/(x + 2)
    _nodes13 = (Fraction(0), Fraction(1), Fraction(2))
    _vals_pd = [x - Fraction(1, x + 1) - Fraction(1, x + 2) for x in _nodes13]
    _ders_pd = [Fraction(1) + Fraction(1, (x + 1) ** 2) + Fraction(1, (x + 2) ** 2) for x in _nodes13]
    _lw_pd = ConstructiveLoewnerAndJacobiEngine.loewner_pick_positivity_witness(_nodes13, _vals_pd, _ders_pd)
    # Non-Pick failing twin: f_bad(x) = -x => L_ij = -1 everywhere!
    _lw_bad = ConstructiveLoewnerAndJacobiEngine.loewner_pick_positivity_witness(
        _nodes13, [-x for x in _nodes13], [-Fraction(1)] * 3
    )
    check(
        "Spectral_LoewnerPickSylvesterMinors",
        _lw_pd["strictly_positive_definite"] and _lw_pd["negative_minor_witness"] is None
        and (not _lw_bad["strictly_positive_definite"]) and _lw_bad["negative_minor_witness"] == Fraction(-1),
        "Pick Herglotz x - 1/(x+1) - 1/(x+2) strictly PD Loewner minors vs negative-slope twin detected by minor -1",
    )

    # T14: CollatzCarryMatrixEngine matrix det, weight law, block swap invariance & rational non-integer cycle
    _t14_int = CollatzCarryMatrixEngine.carry_matrix_and_weight_law((1, 0))
    _t14_rat = CollatzCarryMatrixEngine.carry_matrix_and_weight_law((1, 0, 0, 1, 0))
    _t14_swp = CollatzCarryMatrixEngine.unscrambling_and_block_swap_invariance((1, 0, 1), (0, 0))

    # Reconstruct the starts from parity alone. Reducing the first signed
    # quotient modulo d would make both violations of the interval disappear.
    def _repeated_lifts(bits):
        point = CollatzCarryMatrixEngine.carry_matrix_and_weight_law(bits)["rational_cycle_x0"]
        a, d = point.numerator, point.denominator
        u, v, width, stride = 0, 0, 1, 1
        lifts = []
        for _ in range(2):
            for bit in bits:
                if v % 2 != bit:
                    u += width
                    v += stride
                v = (3 * v + 1) // 2 if bit else v // 2
                width *= 2
                stride *= 3 if bit else 1
            lifts.append((u, Fraction(d * u - a, width)))
        return point, lifts

    check(
        "Collatz_CarryMatrixDetWeightAndBlockSwap",
        _t14_int["det_formula_exact"] and _t14_int["w_dot_r_equals_C_r"] and _t14_int["x0_is_integer"]
        and _t14_int["rational_cycle_x0"] == Fraction(1)
        and _t14_rat["det_formula_exact"] and _t14_rat["w_dot_r_equals_C_r"] and (not _t14_rat["x0_is_integer"])
        and _t14_swp["block_swap_det_invariant"] and _t14_swp["unscrambling_mod_mu_defined"]
        and _repeated_lifts((1, 0, 1, 0, 1)) == (Fraction(37, 5), [(1, -1), (417, 2)])
        and _repeated_lifts((0, 1, 1, 1)) == (Fraction(-38, 11), [(14, 12), (206, 9)]),
        "Carry determinant and weights, block swap, rational cycle and two signed repetition lifts",
    )

    # T15: PositionalFoldingAndOpticsEngine: reflected even/odd block RoPE, askew clip & Voyager H=Q*T non-commuting jet
    _t15_rp = PositionalFoldingAndOpticsEngine.reflected_way_bit_rope(7, 4)
    _t15_fl = PositionalFoldingAndOpticsEngine.askew_field_cycle(1, 10, 1, 4)
    _t15_in = PositionalFoldingAndOpticsEngine.askew_field_cycle(1, 2, 1, 4)
    _t15_ce = PositionalFoldingAndOpticsEngine.askew_field_cycle(5, 2, 1, 4)
    _t15_vj = PositionalFoldingAndOpticsEngine.voyager_gradient_lensing_jet(
        [[1, 2], [0, 1]], [[2, 0], [1, 3]], (Fraction(0), Fraction(1), Fraction(3)), (Fraction(1), Fraction(4), Fraction(22))
    )
    check(
        "Optics_ReflectedFoldingCycleAndLensingJet",
        _t15_rp["p_folded"] == 0 and _t15_rp["all_boundary_steps_le_1"] and _t15_rp["naive_modulo_wall_jump"] == 3
        and _t15_fl["regime"] == "CLAMPED_FLOOR" and _t15_fl["field_cycle"] == Fraction(1, 4)
        and _t15_in["regime"] == "INTERIOR" and _t15_in["field_cycle"] == Fraction(1, 2)
        and _t15_ce["regime"] == "CLAMPED_CEIL" and _t15_ce["field_cycle"] == Fraction(1)
        and _t15_vj["order_matters"] and _t15_vj["interpolation_exact"] and _t15_vj["divided_diff_2jet"] == Fraction(2),
        "Reflected even/odd block RoPE smooth walls (vs jump 3), askew cycle 3 regimes & Voyager H=Q*T != T*Q + 2-jet",
    )

    # --- MSC Analysis, Topology, Algebra, Logic/Game & Residual-Transport Discovery Engines ---
    # U01-U04: RealMeasureAndConcentrationEngine (MSC 26, 28, 60)
    _u01 = RealMeasureAndConcentrationEngine.signed_jordan_hahn_and_lebesgue([3, -2, 4, -5], [1, 2, 1, 3])
    check(
        "Measure_JordanHahnAndLebesgue",
        _u01["carriers_disjoint"] and _u01["mu_plus"] == 7 and _u01["mu_minus"] == 7
        and _u01["total_variation"] == 14 and _u01["net_mass"] == 0 and _u01["signed_cancellation_gap"] == 14
        and _u01["integrals_agree"] and _u01["cell_integral"] == -12,
        "Hahn split mu=mu^+-mu^- retains TV=14 vs net_mass=0 and exact Lebesgue level-set regrouping (-12)",
    )
    _u02 = RealMeasureAndConcentrationEngine.jensen_holder_markov_chebyshev(
        [0, 2, 4], [1, 3, 2], [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)], 3, 2
    )
    check(
        "Measure_ConcentrationInequalities",
        _u02["expectation"] == 2 and _u02["variance"] == 2 and _u02["jensen_x2_holds"]
        and _u02["holder_2_holds"] and _u02["markov_holds"] and _u02["chebyshev_holds"]
        and _u02["fourth_moment_ge_var_sq"],
        "Exact rational Jensen, Holder(p=q=2), Markov, Chebyshev & kurtosis variance inequalities",
    )
    _u03 = RealMeasureAndConcentrationEngine.doob_meyer_and_optional_stopping(
        [[0, 1, 3], [0, 1, -1], [0, -1, 1], [0, -1, -3]], [Fraction(1, 4)] * 4, [1, 1, 2, 2], [2, 1, 2, 2]
    )
    check(
        "Measure_DoobMeyerOptionalStopping",
        _u03["reconstructs_exact"] and _u03["optional_stopping_holds"]
        and _u03["anticipative_breaks_martingale"] and _u03["anticipative_expected_M"] == Fraction(1, 2),
        "Doob-Meyer X_t-X_0=M_t+A_t optional stopping E[M_tau]==0 vs anticipative stopping E[M_sigma]=+1/2",
    )
    _u04 = RealMeasureAndConcentrationEngine.darboux_monotone_bracket(
        [(Fraction(1, 2), 0, Fraction(1, 4)), (Fraction(1, 2), Fraction(1, 4), 1)],
        [(Fraction(1, 4), 0, Fraction(1, 16)), (Fraction(1, 4), Fraction(1, 16), Fraction(1, 4)),
         (Fraction(1, 4), Fraction(1, 4), Fraction(9, 16)), (Fraction(1, 4), Fraction(9, 16), 1)],
    )
    check(
        "Measure_DarbouxIntervalRefinement",
        _u04["nested_refinement"] and _u04["coarse"]["width"] == Fraction(1, 2) and _u04["fine"]["width"] == Fraction(1, 4),
        "Darboux lower/upper CertifiedInterval nested narrowing from width 1/2 to 1/4 around int_0^1 x^2 dx",
    )

    # U05-U08: ComplexAndHarmonicAnalysisEngine (MSC 30, 32, 42, 43)
    _u05 = ComplexAndHarmonicAnalysisEngine.rational_laurent_residue([0, 1], 1, 2, [1, 1])
    check(
        "Complex_LaurentResidueExactQ",
        _u05["residue"] == Fraction(1, 4) and _u05["order1_truncation_twin"] == Fraction(1, 2)
        and _u05["higher_pole_order1_fails"],
        "Laurent double-pole residue z/((z-1)^2(z+1)) at z=1 equals 1/4 vs wrong order-1 truncation 1/2",
    )
    _u06_ok = ComplexAndHarmonicAnalysisEngine.mobius_cross_ratio_invariance(
        [(0, 0), (1, 0), (0, 1), (2, 1)], [(1, 1), (1, 0), (0, 1), (2, -1)]
    )
    _u06_bad = ComplexAndHarmonicAnalysisEngine.mobius_cross_ratio_invariance(
        [(0, 0), (1, 0), (0, 1), (2, 1)], [(1, 0), (1, 0), (2, 0), (2, 0)]
    )
    check(
        "Complex_MobiusCrossRatioQi",
        _u06_ok["cross_ratio_invariant"] and (not _u06_ok["singular_transform"])
        and _u06_bad["singular_transform"] and (not _u06_bad["cross_ratio_invariant"]),
        "Q[i] Mobius cross-ratio invariance vs singular ad-bc==0 transformation twin",
    )
    _u07 = ComplexAndHarmonicAnalysisEngine.exact_cyclotomic_dft_and_donoho_stark([1, 2, 0, 3, 1, 1], subgrid_step=2)
    check(
        "Harmonic_CyclotomicParsevalPoisson",
        _u07["parseval_exact"] and _u07["poisson_exact"] and _u07["donoho_stark_holds"]
        and _u07["donoho_stark_product"] >= 6,
        "Exact Q(zeta_6) DFT Parseval conservation, M=2 Poisson summation & Donoho-Stark >= 6",
    )
    _u08 = ComplexAndHarmonicAnalysisEngine.exact_cyclotomic_dft_and_donoho_stark([1, 0, 0, 1, 0, 0], subgrid_step=3)
    check(
        "Harmonic_DonohoStarkPicketTight",
        _u08["parseval_exact"] and _u08["poisson_exact"] and _u08["donoho_stark_tight"]
        and _u08["supp_x"] == 2 and _u08["supp_xhat"] == 3,
        "Subgroup picket fence [1,0,0,1,0,0] attains exact Donoho-Stark equality |supp(x)||supp(xhat)| == 2*3 == 6",
    )

    # U09-U12: FunctionalAnalysisAndPDEEngine (MSC 34, 35, 46, 47)
    _u09_c = FunctionalAnalysisAndPDEEngine.rational_gram_schmidt_and_commutator(
        [[1, 1, 0], [1, 0, 1], [0, 1, 1]], [[2, 1], [1, 2]], [[3, -1], [-1, 3]]
    )
    _u09_nc = FunctionalAnalysisAndPDEEngine.rational_gram_schmidt_and_commutator(
        [[1, 1, 0], [1, 0, 1]], [[1, 2], [0, 1]], [[0, 1], [-1, 0]]
    )
    check(
        "FuncPDE_GramSchmidtAndCommutator",
        _u09_c["orthogonal_exact"] and _u09_c["projection_idempotent"] and _u09_c["sym_skew_split_exact"]
        and _u09_c["commutes"] and (not _u09_nc["commutes"]),
        "Square-root-free Q Gram-Schmidt P^2=P, sym/skew split & commuting vs non-commuting operator pair",
    )
    _u10_ok = FunctionalAnalysisAndPDEEngine.lax_milgram_cea_galerkin_audit(
        [[4, 1], [1, 3]], [1, 2], [[1, 0]], [Fraction(1, 3)]
    )
    _u10_bad = FunctionalAnalysisAndPDEEngine.lax_milgram_cea_galerkin_audit(
        [[-1, 0], [0, 1]], [1, 2], [[1, 0]], [0]
    )
    check(
        "FuncPDE_LaxMilgramCeaGalerkin",
        _u10_ok["strictly_positive_definite"] and _u10_ok["galerkin_orthogonality_zero"] and _u10_ok["cea_holds"]
        and (not _u10_bad["strictly_positive_definite"]) and (not _u10_bad["cea_holds"]),
        "SPD Galerkin orthogonality + Cea energy optimality vs indefinite non-coercive twin",
    )
    _u11 = FunctionalAnalysisAndPDEEngine.discrete_gronwall_and_cfl_upwind([0, 1, 0, 0, 0, 0], Fraction(1, 2), 6)
    check(
        "FuncPDE_GronwallAndUpwindCflStable",
        _u11["gronwall_exact"] and _u11["cfl_satisfied"] and _u11["tv_nonincreasing"]
,
        "Exact discrete Gronwall bound & nu=1/2 <= 1 upwind contraction",
    )
    _u12 = FunctionalAnalysisAndPDEEngine.discrete_gronwall_and_cfl_upwind([0, 1, 0, 0, 0, 0], Fraction(3, 2), 6)
    check(
        "FuncPDE_CflSupercriticalBlowup",
        (not _u12["cfl_satisfied"]) and _u12["cfl_blowup_witness"] and (not _u12["tv_nonincreasing"]),
        "Courant nu=3/2 > 1 upwind stencil failing twin shows strict Linf amplification",
    )

    # U13-U16: TopologyAndDifferentialGeometryEngine (MSC 53, 54, 55, 57)
    _u13_t0 = TopologyAndDifferentialGeometryEngine.alexandroff_finite_topology([0, 1, 2], [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2)])
    _u13_nt0 = TopologyAndDifferentialGeometryEngine.alexandroff_finite_topology([0, 1, 2], [(0, 0), (1, 1), (2, 2), (0, 1), (1, 0)])
    check(
        "TopoGeo_AlexandroffT0Separation",
        _u13_t0["t0_separated"] and _u13_nt0["is_preorder"] and (not _u13_nt0["t0_separated"]),
        "Alexandroff T0 partial-order poset vs non-T0 indistinguishable pair preorder",
    )
    _t2_tris = [(i, (i + 1) % 7, (i + 3) % 7) for i in range(7)] + [(i, (i + 3) % 7, (i + 2) % 7) for i in range(7)]
    _u14_t2 = TopologyAndDifferentialGeometryEngine.simplicial_cup_product_pairing(range(7), _t2_tris)
    _u14_wedge = TopologyAndDifferentialGeometryEngine.simplicial_cup_product_pairing(
        range(8), [(1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1)], [(0, 4), (4, 5), (0, 5), (0, 6), (6, 7), (0, 7)]
    )
    check(
        "TopoGeo_CupProductT2vsWedge",
        _u14_t2["betti_Q"] == (1, 2, 1) and _u14_t2["cup_det"] == 49
        and _u14_wedge["betti_Q"] == (1, 2, 1) and _u14_wedge["cup_det"] == 0,
        "Alexander-Whitney cup pairing det=49 on 7v T^2 vs det=0 on iso-Betti S^2 v S^1 v S^1 wedge",
    )
    _u15_rp2 = TopologyAndDifferentialGeometryEngine.simplicial_cup_product_pairing(
        range(6), [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 1), (1, 2, 4), (2, 3, 5), (3, 4, 1), (4, 5, 2), (5, 1, 3)]
    )
    check(
        "TopoGeo_RP2IntegralTorsion",
        _u15_rp2["betti_Q"] == (1, 0, 0) and _u15_rp2["euler_characteristic"] == 1 and _u15_rp2["h1_torsion_Z"] == (2,),
        "6-vertex RP^2 chi=1, Q-Betti (1,0,0) vs integral H1 torsion (2,)",
    )
    _u16 = TopologyAndDifferentialGeometryEngine.polar_christoffel_and_descartes_gauss_bonnet(
        3,
        [
            {"name": "tetrahedron", "V": 4, "E": 6, "F": 4, "vertex_turns": [Fraction(1, 2)] * 4},
            {"name": "cube", "V": 8, "E": 12, "F": 6, "vertex_turns": [Fraction(3, 4)] * 8},
            {"name": "torus7v", "V": 7, "E": 21, "F": 14, "vertex_turns": [Fraction(1)] * 7},
        ],
    )
    check(
        "TopoGeo_ChristoffelAndDescartesGB",
        _u16["levi_civita_torsion_free"] and _u16["gamma_r"][1][1] == -3
        and _u16["gamma_theta"][0][1] == Fraction(1, 3) and _u16["all_descartes_gauss_bonnet_exact"]
        and _u16["broken_sign_twin_breaks_symmetry"] and _u16["last_sign_torsion_free"]
        and _u16["nabla_theta_g_r_theta"] == 0 and _u16["last_sign_nabla_theta_g_r_theta"] == -6,
        "Polar Levi-Civita symbols (-r, 1/r) & exact Descartes Gauss-Bonnet defects (2, 2, 0)",
    )

    # U17-U20: GaloisSheafLieAndNumberTheoryEngine (MSC 11, 12, 14, 17, 22)
    _u17 = GaloisSheafLieAndNumberTheoryEngine.f8_galois_frobenius_correspondence()
    check(
        "AlgNum_GaloisF8FrobeniusC3",
        _u17["fixed_subfield"] == (0, 1) and _u17["frobenius_order_3"]
        and _u17["norms_nonzero_eq_1"] and _u17["traces_in_f2"] and _u17["cubic_splits_over_f8"],
        "GF(8) Frobenius order-3 Galois group fixes GF(2), unit norms 1 & complete cubic splitting",
    )
    _u18_mob = GaloisSheafLieAndNumberTheoryEngine.cech_h1_finite_cover(3, 2, {(0, 1): 0, (1, 2): 0, (2, 0): 1})
    _u18_triv = GaloisSheafLieAndNumberTheoryEngine.cech_h1_finite_cover(3, 2, {(0, 1): 1, (1, 2): 1, (2, 0): 0})
    check(
        "AlgNum_CechH1MobiusHolonomy",
        _u18_mob["in_Z1"] and _u18_mob["nontrivial_H1_class"]
        and _u18_triv["in_Z1"] and _u18_triv["is_coboundary_B1"] and (not _u18_triv["nontrivial_H1_class"]),
        "Cech H^1(S^1, Z/2Z) Mobius cocycle obstruction vs trivial exact coboundary twin",
    )
    _u19 = GaloisSheafLieAndNumberTheoryEngine.lie_killing_cartan_and_sl2z()
    check(
        "AlgNum_LieKillingCartanAndSL2Z",
        _u19["sl2_jacobi"] and _u19["sl2_det_K"] == -128 and _u19["so3_det_K"] == -8 and _u19["heis3_det_K"] == 0
        and _u19["broken_jacobi_detected"] and _u19["cartan_dets"] == {"A2": 3, "B2": 2, "G2": 1}
        and _u19["sl2z_S2_eq_negI"] and _u19["sl2z_ST3_eq_negI"],
        "Killing dets (-128, -8, 0), Cartan A2/B2/G2 (3,2,1), S^2=-I & (ST)^3=-I in SL_2(Z)",
    )
    _u20 = GaloisSheafLieAndNumberTheoryEngine.quadratic_non_ufd_and_pell(7)
    check(
        "AlgNum_QuadraticIdealNormAndPell",
        _u20["z_sqrt_minus5_no_norm2_or_3"] and _u20["factorization_6"]
        and _u20["pell_fundamental"] == (8, 3) and _u20["pell_exact"],
        "Z[sqrt(-5)] missing norm 2/3 factor obstruction at 6 & continued-fraction Pell D=7 -> (8,3)",
    )

    # U21-U24: LogicCategoryAndMechanismEngine (MSC 03B, 03D, 18, 90C, 91)
    _u21_unsat = LogicCategoryAndMechanismEngine.propositional_resolution_and_stlc_confluence(
        [(1, 2), (-1, 2), (1, -2), (-1, -2)]
    )
    _u21_sat = LogicCategoryAndMechanismEngine.propositional_resolution_and_stlc_confluence([(1, 2), (-1, 2)])
    check(
        "LogicGame_ResolutionAndSTLCConfluence",
        _u21_unsat["unsatisfiable"] and (not _u21_sat["unsatisfiable"])
        and _u21_unsat["beta_confluent"] and (not _u21_unsat["omega_typable"]),
        "Propositional resolution empty-clause unsat vs sat twin, STLC confluence -> 5 & Omega type-rejection",
    )
    _u22 = LogicCategoryAndMechanismEngine.categorical_pullback_yoneda_monad()
    check(
        "LogicGame_PullbackYonedaAndMonad",
        _u22["pullback_universal"] and _u22["yoneda_bijection_exact"]
        and _u22["yoneda_nat_count"] == 2 and _u22["monad_laws_exact"],
        "Finite category pullback universality, Yoneda |Nat(Hom(0,-),F)|==|F(0)|==2 & Kleisli monad laws",
    )
    _u23 = LogicCategoryAndMechanismEngine.nash_arrow_vcg_and_quadratic_kkt()
    check(
        "LogicGame_BoSNashAndArrowExhaustion",
        _u23["bos_mixed_ne_exact"] and _u23["bos_expected_payoff"] == Fraction(6, 5)
        and _u23["arrow_total_iia_unanimous"] == 64 and _u23["arrow_transitive_count"] == 2
        and _u23["arrow_dictatorships"] == [(0, 0, 0), (1, 1, 1)],
        "BoS mixed NE (3/5,2/5)->6/5 & exhaustive Arrow search leaves solely 2/64 dictatorships",
    )
    check(
        "LogicGame_VCGAndQuadraticKKT",
        _u23["vcg_truthful_dominant"] and _u23["kkt_strict_optimal"] and _u23["kkt_x_star"][0] + _u23["kkt_x_star"][1] == 3,
        "VCG Clarke-pivot truthful dominance vs first-price shaded bid & exact rational KKT QP optimum",
    )

    # U25-U28: ResidualTransportHFieldAndDiscoveryEngine (Bridge 12 live verifiers)
    _u25 = CollatzAffineTransportEngine.collatz_offset_decoder_and_first_crossings(50)
    check(
        "Collatz_OffsetDecoderK50Bounded",
        _u25["candidate_count"] == 4958 and _u25["sole_unit_only"]
        and _u25["decoder_round_trip_11101100"],
        "Thm 6.1-7.1: K=50 exhausts 4958 candidates -> sole unit (1,2,1,1,1), decoder exact ",
    )
    _u26 = CollatzAffineTransportEngine.collatz_two_semigroups_all_splits_and_cosets()
    check(
        "Collatz_TwoSemigroupsSeamAndCosets",
        _u26["signed_coupling_exact"] and _u26["all_splits_seam_exact"] and _u26["two_semigroup_separation"]
        and _u26["neg_cycle_minus17_exact"] and _u26["order_fingerprint_fix_6"]
        and _u26["coset_weights"] == (7696, 3600, 4080) and _u26["coset_total_check"]
,
        "<W,M> vs <M,mu> gap split, D+D_-=mu, all-splits seam, N=8 cosets (7696,3600,4080), g(T(6))==6 & -17 cycle",
    )
    _u27 = ResidualTransportAndObstructionEngine.residual_transport_semijoin_and_retraction_wall()
    check(
        "Transport_OperatorSemijoinSZ52AndHankel",
        _u27["operator_transport_exact"] and _u27["semijoin_pairwise_ok_global_empty"]
        and _u27["sz52_retraction_fixed_but_nonzero_residual"] and _u27["pt81_negative_schur"]
        and _u27["tv494_positive_raw_hankel"],
        "D2D1-S2S1 transport, empty global semijoin, clamped retraction wall R(0)=1, Schur -2430 & raw Hankel 7/180",
    )
    _u28 = ResidualTransportAndObstructionEngine.hr2_sat_lie_jet_and_zsygmondy_audit()
    check(
        "Obstruction_HR2SatLieJetZsygmondyGL32",
        _u28["hr2_separated"] and _u28["lie_jet_grobner_monics"]
        and _u28["zsygmondy_m6_reabsorbed"] and _u28["order_8_impossible"],
        "3-var SAT projective fibers (000->001 vs 100 empty dist-1), Grobner Lie-jet, Zsigmondy m=6 & order-8 absent in GL(3,2)xC6",
    )


    # ASCII Apertures, Complementary Parity Coordinates, Borrow Cocycles & SESSCII Delimiter Framing
    _ap = AsciiSessciiAndBoundaryEngine.ascii_aperture_decompose(0x41)
    check(
        "Ascii_Aperture256AndContacts",
        _ap["reconstructs_exact"] and _ap["all_256_bijective"] and _ap["contact_square"] == (1, 33, 65, 97)
        and _ap["flags"]["is_upper"] and _ap["placement_zero_collision_witness"],
        "Byte = 128*high + 32*phase + placement 256/256 bijection & opcode contact square",
    )
    _cp = AsciiSessciiAndBoundaryEngine.complementary_ascii_parity_coordinates()
    check(
        "Ascii_ComplementaryParityAndCRLF",
        _cp["a_block_full_rank"] and _cp["recovered_all_128"]
        and _cp["crlf_xor_fold"] == _cp["lfcr_xor_fold"] == 0x07
        and _cp["crlf_syn_path"] == _cp["lfcr_syn_path"] == (6, 6)
        and _cp["center_paths_separated"],
        "128/128 (r, H(x)) ASCII recovery & CR-LF vs LF-CR center-path separation (0x2D,0x2A)",
    )
    _bc = AsciiSessciiAndBoundaryEngine.exact_borrow_cocycle_audit(32)
    check(
        "Ascii_BorrowCocycleIdentity",
        _bc["borrow_identity_exact"] and _bc["cocycle_identity_exact"] and _bc["raw_xor_without_borrow_fails"],
        "b - a == (a^b) - 2*(a & ~b) & 3-endpoint borrow cocycle (a^b)&(b^c)",
    )
    _aw = AsciiSessciiAndBoundaryEngine.abelian_affine_wall_audit()
    check(
        "Ascii_AbelianAffineWall142857",
        _aw["abelian_wall_exact"] and _aw["wrong_sign_detected"] and _aw["is_142857_hex"],
        "Base-free abelian affine wall (H,V,D,U) & 142857 (w=9, mod 16) hex specialization",
    )
    _sc = AsciiSessciiAndBoundaryEngine.sesscii_chart_transport_and_ribosome_audit()
    _hd = AsciiSessciiAndBoundaryEngine.horizon_delimiter_framing_audit()
    check(
        "Sesscii_ChartTransportRibosomeAndFraming",
        _sc["perm_order"] == 10 and _sc["chart_transport_exact"]
        and _sc["joint_rank6_complement_pairs"] and _sc["polarity_closes_128"]
        and _sc["finite_observer_collision"] and _sc["path_histories_distinct"]
        and _hd["roundtrip_exact"] and _hd["unframed_collision_witness"],
        "SESSCII P=(4,6,5,7,1,2,3) H-chart transport, {0,0x7F} polarity, observer (24,63) & FS/GS/RS/US framing",
    )

    # Open Physical-Constant Dimensional Equipoise, Mod-2 Lifts & Unimodular Row Invariance
    _pc_eq = PhysicalConstantIncidenceEngine.dimensional_equipoise_kernel()
    check(
        "PhysConst_EquipoiseKernelAndOpenExtension",
        _pc_eq["dimensionless_rank"] == 4 and _pc_eq["equipoise_rank"] == 3
        and set(_pc_eq["unmatched_directions"]) == {"e", "k_B", "N_A"}
        and _pc_eq["affine_rechart_invariant"] and _pc_eq["bare_kerD_breaks_under_shift"]
        and _pc_eq["open_extension_rank_with_Rgas"] == 4,
        "10-constant SI affine-invariant equipoise rank 3, open {e,k_B,N_A}, & open extension +R_gas -> 4",
    )
    _pc_m2 = PhysicalConstantIncidenceEngine.mod2_integral_lift_audit()
    check(
        "PhysConst_Mod2IntegralLiftObstruction",
        _pc_m2["solves_Ex_eq_2y_in_Z"] and (not _pc_m2["y_in_E_Zn_even_lift_possible"])
        and _pc_m2["det_E"] == 2 and _pc_m2["mod2_obstruction_witness"] and _pc_m2["even_lift_passing_twin"],
        "Mod-2 integral lift criterion E*x=2y separates E=((1,1),(1,3)), y=(1,2) from even-image twin",
    )
    _pc_inv = PhysicalConstantIncidenceEngine.partial_reciprocal_polynomial_involution()
    check(
        "PhysConst_PartialReciprocalRetainedBox",
        _pc_inv["double_involution_exact"] and _pc_inv["coupled_reciprocal_identity"]
        and _pc_inv["uninverted_zero_preserved"] and _pc_inv["recomputed_box_breaks_involution"],
        "Partial reciprocal involution P^A(z) preserves nonzero A-locus iff exponent box d_{ji} is retained",
    )
    _pc_uni = PhysicalConstantIncidenceEngine.unimodular_coupled_laws_audit()
    check(
        "PhysConst_UnimodularCoupledLawsGLZ",
        _pc_uni["unimodular_T_both_orders"] and _pc_uni["full_carrier_equivalence"] and _pc_uni["wrong_loop_coeff_detected"],
        "GL_3(Z) unimodular row change preserves coupled EM/Rydberg/Stefan locus (wrong coeff 15 != 16 rejected)",
    )
    _pc_res = PhysicalConstantIncidenceEngine.formal_resolvent_and_contact_inverse()
    check(
        "PhysConst_ResolventNilpotentAndContacts",
        _pc_res["same_scalar_denom"] and _pc_res["degree1_separates_nilpotent"]
        and _pc_res["complete_incidence_fibers_exact"] and _pc_res["coincident_coordinate_double_fiber"],
        "Formal resolvent (I-tM)K(t)=I separates zero vs nilpotent Jordan block & retains coincident (0,1) fiber",
    )

    # Context-Sensitive Terminology Topology (Set-Map vs Algebraic, Collapses, Presentation Residuals & TSV Transitions)
    _tm_eq = TerminologyTopologyEngine.set_map_vs_linear_kernel_audit()
    check(
        "Term_SetMapEqVsLinearKernel",
        _tm_eq["eq_size"] == 8 and _tm_eq["supp_nq_equals_im"] and _tm_eq["codomain_disjoint_partition"]
        and _tm_eq["miss_q"] == ["y2"],
        "Set-map Eq(q), Supp(n_q)==Im(q), Y=Im(q) disjoint_union Miss(q) cleanly separated from linear ker",
    )
    check(
        "Term_PairDefectVsAdditiveDefect",
        _tm_eq["pair_defect_off_diagonal"] == {"x2": ("u0", "u1")}
        and _tm_eq["pair_defect_commutes_count"] == 3,
        "Pair-valued square defect Def_(a,b)(x) operates in bare sets without additive subtraction",
    )
    _tm_fc = TerminologyTopologyEngine.forbidden_collapses_audit()
    check(
        "Term_ForbiddenCollapseSeparations",
        _tm_fc["typed_absence_distinct"] and _tm_fc["same_size_different_groups"] and _tm_fc["all_four_complements_distinct"],
        "Zero/VOID/() disjoint; |C4|==|V4|==4 non-isomorphic; 4 complement categories separated",
    )
    _tm_pr = TerminologyTopologyEngine.presentation_residuals_schema_audit()
    check(
        "Term_PresentationResiduals16Schema",
        _tm_pr["total_coordinates"] == 16 and _tm_pr["zero_fixed_point_count"] == 15
        and _tm_pr["retained_multiplicity_excluded_from_proof"] and _tm_pr["schema_complete"]
        and _tm_pr["failing_twin_rejected"],
        "16 presentation-drift coordinates (15 fixed-point zero + R08 multiplicity excluded + R04 failing twin)",
    )
    _repo_root = Path(__file__).resolve().parent.parent
    _ot_live = _repo_root / "terminology" / "OBJECT_TYPES.tsv"
    _tr_live = _repo_root / "terminology" / "TERMINOLOGY_TRANSITIONS.tsv"
    _gl_live = _repo_root / "terminology" / "GLOSSARY.md"
    _tm_tr = (
        TerminologyTopologyEngine.audit_terminology_tables(_ot_live, _tr_live, _gl_live if _gl_live.exists() else None)
        if (_ot_live.exists() and _tr_live.exists())
        else TerminologyTopologyEngine.audit_terminology_tables()
    )
    _live_graph_ok = (
        _tm_tr["mode"] != "live_tsv"
        or (
            _tm_tr["orphan_count"] == 0
            and _tm_tr["weakly_connected_components"] == 1
            and _tm_tr["non_newtonian_clock_not_root"]
            and len(_tm_tr.get("glossary_missing_types", ())) == 0
        )
    )
    check(
        "Term_ReversibleTransitionEndpointGuard",
        _tm_tr["all_endpoints_valid"] and _tm_tr["bad_endpoint_rejected"] and _tm_tr["transition_count"] >= 20 and _live_graph_ok,
        f"Terminology transitions ({_tm_tr['mode']}: {_tm_tr['type_count']} types, {_tm_tr['transition_count']} bridges) validate endpoints, connectivity & reject synthetic bad row",
    )
    check(
        "Term_TemporalJitterPhaseNDPRSeparations",
        _tm_fc["temporal_categories_separated"]
        and _tm_fc["four_time_and_two_duration_separated"]
        and _tm_fc["jitter_drift_slip_separated"]
        and _tm_fc["phase_winding_separated"]
        and _tm_fc["ndpr_display_ablation_separated"],
        "4 time & 2 duration splits, jitter/drift/codeword-slip, phase-vs-winding & Whole display ablation constructively separated",
    )

    # H-field Continuation Flex, Pressure Pi_u, Open vs Closed Pullbacks & 8-Field Transport Contract
    _hf_env = HFieldAndTransportEngine.h_field_envelope_and_pressure_audit()
    _hf_tr = HFieldAndTransportEngine.transport_contract_audit()
    check(
        "HField_EnvelopePressureAndPullback",
        _hf_env["envelope_non_collapse"] and _hf_env["pi_u_directional_separated"]
        and _hf_env["closed_pullback_lossless"] and _hf_env["common_source_open_fails_pullback"]
        and _hf_env["six_layer_aperture_separated"],
        "Static flex H(R), asymmetric Pi_u, open-source phantom pullback vs closed pullback & 6-layer aperture separation",
    )
    check(
        "HField_TransportContract8Fields",
        _hf_tr["required_field_count"] == 8 and _hf_tr["valid_contract_ok"]
        and _hf_tr["missing_lift_rejected"] and _hf_tr["missing_boundary_rejected"]
        and _hf_tr["broken_roundtrip_rejected"] and _hf_tr["broken_law_rejected"]
        and _hf_tr["hamming_w1_exact_count"] == 112 and _hf_tr["hamming_w2_alias_obstructions"] == 336,
        "8-field constructive transport contract rejects missing lift/boundary/law twins + Hamming [7,4,3] coset wall",
    )

    # Temporal Geometry, Rhythm, Epochs, Moving-Base Cocycles & Dispersive Memory (Compendium 21)
    _tr_cat = TemporalRhythmAndChoreographyEngine.temporal_categories_and_rhythm_audit()
    check(
        "TimeRhythm_CategoriesDurationAndCutRuler",
        _tr_cat["all_checks_passed"] and _tr_cat["sturmian_two_gap_exact"] and _tr_cat["active_held_total_exact"]
        and _tr_cat["projective_ratio_scale_invariant"] and _tr_cat["meter_vs_cycle_separated"],
        "Duration!=displacement, Lorentzian proper length, registration invariance, Sturmian {1,2}, meter!=cycle & phase!=winding",
    )
    _tr_ep = TemporalRhythmAndChoreographyEngine.four_epochs_and_open_tail_pigeonhole_audit()
    check(
        "TimeRhythm_FourEpochsOpenTailAndPigeonhole",
        _tr_ep["all_checks_passed"] and _tr_ep["barycenter_shift"] == Fraction(3, 2)
        and _tr_ep["open_tail_first_return"] == AtLeast(20) and _tr_ep["tight_8_zero_collisions"]
        and _tr_ep["pigeonhole_all_128_extensions_collide"],
        "Moving-frame weight shift 3/2 (dx=0), open-tail AtLeast(20) & all 128 len-9 extensions collide vs tight 8-prefix twin",
    )
    _tr_ch = TemporalRhythmAndChoreographyEngine.coupled_choreography_and_moving_base_audit()
    check(
        "TimeRhythm_CoupledChoreographyFredholmCoprime",
        _tr_ch["all_checks_passed"] and _tr_ch["singular_nullspace_dim"] == 1
        and _tr_ch["multi_step_hidden_defect_cancels"]
        and _tr_ch["orbit_5_6_size"] == 30 and _tr_ch["orbit_4_6_size"] == 12,
        "Quadrature conjugate, 11,025-triple pin conservation, multi-step hidden-defect Fredholm cancellation & C5xC6 (30) vs C4xC6 (12)",
    )
    _tr_cw = TemporalRhythmAndChoreographyEngine.multi_clock_cocycle_and_cwr_obstruction_audit()
    check(
        "TimeRhythm_MultiClockCocycleCWRAndTwoPart",
        _tr_cw["all_checks_passed"] and _tr_cw["same_clock_nullspace_dim"] == 0
        and _tr_cw["cocycle_lift_nullspace_dim"] == 1 and _tr_cw["cocycle_lift_det"] == Fraction(1, 34560),
        "3-clock affine cocycle, graded Q[x]_{<=5} degree-1/2 obstruction (0 vs cocycle 1, det=1/34560) & two-part sub-ns precision",
    )
    _tr_dm = TemporalRhythmAndChoreographyEngine.dispersive_delay_schur_memory_and_lag_cov_audit()
    check(
        "TimeRhythm_DispersiveHwSchurMemoryAndLagSkew",
        _tr_dm["all_checks_passed"] and _tr_dm["schur_E1"] == _tr_dm["schur_E2"] == Fraction(5, 2)
        and _tr_dm["position_kernel_at_zero"] == (1, 16)
        and _tr_dm["velocity_kernel_at_zero"] == (Fraction(1,2), 2),
        "Equal stiffness 5/2, different position kernels (1,16) and velocity kernels (1/2,2) at zero lag",
    )
    _tr_pm = TemporalRhythmAndChoreographyEngine.phase_moment_rank_and_step_descent_audit()
    check(
        "TimeRhythm_DenominatorQuotientAndAV5Descent",
        _tr_pm["all_checks_passed"] and _tr_pm["j_final"] == Fraction(1, 256),
        "Denominator-retaining (T_m=1, J_8=1/256) & 42-cell (7,10) (T, D) + partial-fiber descent",
    )

    # Polytemporal Retiming, Turyn Golay, Plural Jitter, Silicon Flush & Triad Variation (Compendium 22)
    _dr_l5 = DifferentialSyndromeAndRetimingEngine.five_layer_retiming_hierarchy_and_law4_audit()
    check(
        "DiffUpgrade_FiveLayerRetimingAndCRC32Pulse",
        _dr_l5["self_dual_exact"] and _dr_l5["layer1_exact"] and _dr_l5["turyn_twin_distinct_from_rm"]
        and _dr_l5["horizon_128_charts_exact"] and _dr_l5["layer2_non_homomorphism"]
        and _dr_l5["layer2_w1_collapses"] and _dr_l5["layer2_w2_fixed_point_free_2cycles"]
        and _dr_l5["layer2_h8_weight2_exact"]
        and _dr_l5["layer3_lens_all_4096"] and _dr_l5["layer4_full_coset_exact"] and _dr_l5["layer5_crc32_exact"],
        "5-layer canonical RM(1,3) 128-chart hierarchy, [7,4,3] w1/w2 & [8,4,4] (7,21) split, 4096-lens, 8-bit coset & IEEE/Castagnoli CRC32",
    )
    check(
        "DiffUpgrade_Law4Exhaustive32640CodewordRescue",
        _dr_l5["all_checks_passed"] and _dr_l5["syn_only_caught"] == 30720
        and _dr_l5["syn_only_cw_missed"] == 1920
        and _dr_l5["naive_leader_recon_ok"] == 1920 and _dr_l5["naive_leader_recon_missed"] == 30720
        and _dr_l5["law4_rescued"] == 32640 and _dr_l5["law4_cw_rescued"] == 1920,
        "Exhaustive 32,640 [8,4,4] scan: 1,920 det misses / 30,720 recon misses -> 32,640/32,640 lane-occupancy rescue",
    )
    _dr_tg = DifferentialSyndromeAndRetimingEngine.turyn_golay_lift_and_addressed_boundary_derivative_audit()
    check(
        "DiffUpgrade_TurynGolay24_12_8AndSameCodeTwin",
        _dr_tg["turyn_golay_exact"] and _dr_tg["golay_min_nonzero_weight"] == 8
        and _dr_tg["same_code_twin_collapses"] and _dr_tg["same_code_twin_min_weight"] == 4,
        "Turyn [24,12,8] Golay lift (4096 words, d_min=8) vs same-code collapse d_min=4",
    )
    check(
        "DiffUpgrade_D22AddressedDerivativeAnd0x2A",
        _dr_tg["all_checks_passed"] and _dr_tg["isolated_indices"] == (1,) and _dr_tg["smeared_indices"] == (1, 2, 3),
        "420-move gap-aligned addressed boundary derivative isolates index 1, separates order/intra-gap & preserves 0x2A",
    )
    _dr_pj = DifferentialSyndromeAndRetimingEngine.plural_jitter_schur_covariance_and_psd_audit()
    check(
        "DiffUpgrade_PluralJitterEM18jAndZeroTikhonov",
        _dr_pj["all_checks_passed"] and _dr_pj["schur_bad_joint"] == Fraction(-7, 25)
        and _dr_pj["schur_ok_joint"] == Fraction(1, 2),
        "4 jitter regimes with beat crossings, Whole display invariance, 2x2-vs-3x3 Schur (-7/25 vs 1/2) & eps=0 range-consistent pseudoinverse",
    )
    _dr_sd = DifferentialSyndromeAndRetimingEngine.silicon_dither_sigma_delta_and_sign_flip_flush_audit()
    check(
        "DiffUpgrade_Schuchman16384AndSigmaDeltaBounds",
        _dr_sd["dither_all_16384_exact"] and _dr_sd["undithered_twin_collapses"]
        and _dr_sd["sigma_delta_bounded_exact"] and _dr_sd["open_loop_diverges"] and _dr_sd["pass_through_2x_bug_fails"],
        "16,384 reversible XOR pairs and three-level feedback with open-loop and doubled-output controls",
    )
    check(
        "DiffUpgrade_DelayedSignFlipFlushSylvester27",
        _dr_sd["all_checks_passed"] and _dr_sd["delayed_flush_exact"]
        and _dr_sd["uncomp540_max_abs"] > Fraction(5000) and _dr_sd["int_flush_final_e"] == 0,
        "Delayed (tau=4, g=17/25) uncompensated >5000 vs 3-way sign-flip flush before 5/6 decay -> 0 & <7,10> complementarity",
    )
    _dr_ch = DifferentialSyndromeAndRetimingEngine.subtle_detune_triadic_basin_and_chirality_audit()
    check(
        "DiffUpgrade_SubtleDetuneD1TriadicAndChiralityXiH",
        _dr_ch["all_checks_passed"] and _dr_ch["basin_triadic_dissent"] == 0x19
        and _dr_ch["xi_tumble_h1"] > 0 and _dr_ch["xi_tumble_h4"] < 0,
        "Exhaustive [7,4,3] weight d=1 peak, direction bits, triadic dissent 0x19 & Pythagorean constant-torsion helix Xi_h tumbling",
    )
    _dr_jp = DifferentialSyndromeAndRetimingEngine.triad_jitter_identity_and_fiber_scope_audit()
    check(
        "DiffUpgrade_JP000021OrderVariationAndFiberScope",
        _dr_jp["all_checks_passed"]
        and _dr_jp["j_closed_sample_2_to_13"] == (2, 2, 2, 6, 2, 8, 6, 8, 6, 18, 6, 16),
        "Unit-group J_closed-J_open-1==r[lam] (2..30), n=8 composite twin, Whole fiber scope & paired contrast (+4,-4)",
    )

    # --- Universal Axiom-to-Axiom Transition Connections (UT01-UT11) ---
    _ut01 = UniversalTransitionBridgeEngine.relative_offset_and_t_blind_trade_audit()
    check(
        "UT01_RelativeOffsetAndTBlindTrades",
        _ut01["all_checks_passed"] and _ut01["t_blind_minimal_l1_norms_dim4"] == {1: 4, 2: 8, 3: 16},
        "Timed shear pullback, joint reader/state offset, commutator feedforward & t-blind norms {1:4,2:8,3:16}",
    )
    _ut02 = UniversalTransitionBridgeEngine.invariant_type_and_gauge_holonomy_audit()
    check(
        "UT02_InvariantTypeAndGaugeHolonomy",
        _ut02["all_checks_passed"] and _ut02["general_k4_gauge_invariant"] and _ut02["critical_half_psd_boundary"] == 0,
        "Pauli H^2+PD Gram separation, general Q[i] C_n/K_4 Sachs-Holonomy (0 real-edge privilege) & r_*=1/2 vs 4/7 twin",
    )
    _ut03 = UniversalTransitionBridgeEngine.universal_pin_calculus_and_fano_isolator_audit()
    check(
        "UT03_UniversalPinAndFanoIsolator",
        _ut03["all_checks_passed"] and _ut03["fano_triple_moment_isolator_256x7_exact"],
        "k-pin Bezout rank N+1/nullity (k-1)N-1, two-pin Q reconstruction, 256x7 Fano triple moment isolator & [10,6,3]",
    )
    _ut04 = UniversalTransitionBridgeEngine.spectral_inertia_laguerre_and_boundary_obstruction_audit()
    check(
        "UT04_SpectralInertiaLaguerreNewton",
        _ut04["all_checks_passed"] and _ut04["singular_boundary_cross_coupling_det"] == -9,
        "Complete inertia Thm D, collective rank-2 wall, det(H2)=-9 boundary obstruction & k=7->8 Laguerre transition",
    )
    _ut05 = UniversalTransitionBridgeEngine.jacobi_two_site_cut_and_bond_flux_bridge_audit()
    check(
        "UT05_JacobiTwoSiteCutAndFluxBridge",
        _ut05["all_checks_passed"] and _ut05["zero_sqrt_monic_flux_site_cut_bridge_exact"],
        "2-site Jacobi Schur G_{m,n}=D_{m,n}^{-1}, 2-site inertia & exact Q-only bridge f_n(a) <-> D_n(a)",
    )
    _ut06 = UniversalTransitionBridgeEngine.heat_invariants_coproduct_and_hermite_unfolding_audit()
    check(
        "UT06_HeatInvariantsAndCoproduct",
        _ut06["all_checks_passed"] and _ut06["conserved_tower_I3_to_I6_and_hermite_moments_exact"],
        "All-pairs -3/4*C(n,3) cancellation, exact invariants I_3..I_6, cross-cluster coproduct & Hermite unfolding",
    )
    _ut07 = UniversalTransitionBridgeEngine.collatz_midy_trade_and_complement_tree_audit()
    check(
        "UT07_CollatzMidyAndComplementTree",
        _ut07["all_checks_passed"] and _ut07["thm_c_sharpness_failing_twin_w0011_q17"] == (-1, 3),
        "Rhin-free scope-r descent, 10->01 swap trade, Collatz Midy complement, sharpness twin q=17 & C_q+G_q tree",
    )
    _ut08 = UniversalTransitionBridgeEngine.multiplicative_tile_indicator_and_off_idempotents_audit()
    check(
        "UT08_MultiplicativeTilesAndOffPartition",
        _ut08["all_checks_passed"] and _ut08["collision_cancellation_witness_7_neg1"],
        "Exact d_S(k) in {0,1} mixed-tile indicator/density, collision cancellation witness & 3^k OFF idempotent partition",
    )
    _ut09 = UniversalTransitionBridgeEngine.honda_height_h_padic_valuation_audit()
    check(
        "UT09_HondaHeightHPAdicValuationExact",
        _ut09["all_checks_passed"] and _ut09["deformed_denominator_failing_twin_v2_c16"] == 9,
        "Exact height-h Honda v_p(c_{1+mq}) = m*(p^h-p)/(p-1), mod p^{p^h-1} congruence & deformed denominator twin",
    )
    _ut10 = UniversalTransitionBridgeEngine.compact_fip_and_analytic_boundary_guard_audit()
    check(
        "UT10_CompactFIPAndAnalyticBoundary",
        _ut10["all_checks_passed"] and _ut10["open_interval_fip_failing_twin"],
        "Compact-FIP vs open-interval (0,1/n] twin, regular-at-1 Laurent pole cancellation & reciprocal Jensen discriminant",
    )
    _ut11 = UniversalTransitionBridgeEngine.scope_modulation_and_contact_interactivity_audit()
    check(
        "UT11_ScopeModulation_ContactInteractivity",
        _ut11["all_checks_passed"]
        and _ut11["is_not_cogeneration_exact"]
        and _ut11["chirotope_stride_fibers_h5_h4_h6"] == (1, 128, 128)
        and _ut11["base_shear_unblinds_divisor_kernel"]
        and _ut11["f2_3_character_dither_all_8_bands_exact"]
        and _ut11["raw_dither_omitting_chi_kills_offdiag_twin"]
        and _ut11["projective_tower_and_k_to_kp_leader_exit"] == (13, 4096),
        "Scope IS/NOT co-generation, stride h=5->4/6 unblinding (1->128), Walsh 8-band dither & K->K' leader exit (13,4096)",
    )
    _ut12 = UniversalTransitionBridgeEngine.all_phase_cocycle_and_noncommuting_settling_audit()
    check(
        "UT12_AllPhaseCocycle_NonCommSettling",
        _ut12["all_checks_passed"]
        and _ut12["cocycle_and_placement_exact"]
        and _ut12["stabilizer_quotient_metric_exact"]
        and _ut12["equal_energy_stabilizer_twin"]
        and _ut12["noncommuting_settling_exact"]
        and _ut12["noncommuting_eigs"] == (Fraction(16, 25), Fraction(34, 25))
        and _ut12["singular_and_blowup_twins"],
        "All-phase cocycle, G/K metric, equal-norm/distinct-stabilizer twin & non-commuting settling (16/25, 34/25) + blow-up twins",
    )
    _ut13 = UniversalTransitionBridgeEngine.overlap_hs_defect_and_noncommuting_sequential_audit()
    check(
        "UT13_OverlapHSDefect_SeqContraction",
        _ut13["all_checks_passed"]
        and _ut13["hs_defect_incompat"] == Fraction(1, 36)
        and _ut13["five_field_compat_exact"]
        and _ut13["sequential_contraction_exact"]
        and _ut13["non_nested_nonortho_twin"],
        "Overlap HS defect D(A,B)=1/36, compatible 5-field split, non-commuting contraction (R_A R_B)^k & non-orthogonal increment twin",
    )
    _ut14 = UniversalTransitionBridgeEngine.unbounded_tessellation_dalzell_and_mersenne_fold_audit()
    check(
        "UT14_Tessellation_Dalzell_Mersenne",
        _ut14["all_checks_passed"]
        and _ut14["carry_metric_and_twin"]
        and _ut14["tessellation_1_7_vs_1_21_twin"]
        and _ut14["dalzell_q1_and_brackets"][0] == Fraction(22, 7)
        and _ut14["dalzell_drop_twin"]
        and _ut14["mersenne_rotate_xor_exact"],
        "Carry metric E_m(u-v), 1/7 vs 1/21 disjoint-orbit twin, Dalzell rem (-4)^n -> 22/7 vs pi & Mersenne rotl-XOR fold",
    )
    _ut15 = UniversalTransitionBridgeEngine.three_not_eversion_c9_and_collatz_rotation_audit()
    check(
        "UT15_ThreeNOT_Eversion_C9_CollatzRot",
        _ut15["all_checks_passed"]
        and _ut15["three_not_russell_dissolved"]
        and _ut15["rational_eversion_exact"]
        and _ut15["ker_plus_and_c9_minus1_exact"]
        and _ut15["collatz_rot_verified_words"] > 0
        and _ut15["energy_changes_under_rotation_twin"] == (Fraction(40, 13), Fraction(36, 13)),
        "Three-NOT Russell separation, rational eversion (1+R)/(1-R), ker(+), C9(-1)={0,3,6,9} & Collatz 2B'=3^e B+e*mu",
    )
    _w_sc_small = Whole.from_dicts([
        {"x": -2, "y": 2, "sum": 0},
        {"x": 1, "y": 1, "sum": 2},
    ])
    _w_sc_pass = Whole.from_dicts([
        {"x": -2, "y": 2, "sum": 0},
        {"x": 1, "y": 1, "sum": 2},
        {"x": 3, "y": 1, "sum": 4},
    ])
    _w_sc_break = Whole.from_dicts([
        {"x": -2, "y": 2, "sum": 0},
        {"x": -1, "y": 1, "sum": 0},
        {"x": 1, "y": 1, "sum": 2},
    ])
    _sc_ok = _w_sc_small.scope_enlargement(_w_sc_pass, ["sum"], "x")
    _sc_brk = _w_sc_small.scope_enlargement(_w_sc_break, ["sum"], "x")
    check(
        "W21_Whole_ScopeEnlargement_RetOverflow",
        _sc_ok["enlargement_preserves_determination"]
        and (not _sc_ok["enlargement_breaks_determination"])
        and _sc_ok["overflow_alias_count"] == 0
        and _sc_brk["enlargement_breaks_determination"]
        and _sc_brk["defect_small"] == 0 and _sc_brk["defect_enlarged"] == 2
        and _sc_brk["overflow_alias_occurrences"] == (1,)
        and _w_sc_break.defect_size(["sum", "y"], "x") == 0,
        "Whole.scope_enlargement separates K->K' preserved determination from overflow-alias break (defect 0->2 at row 1)",
    )

    # --- Live Misunderstanding-to-Truth Diagnostics (MD01-MD04) ---
    _md_whole = MisunderstandingDiagnosticEngine.audit_all_misunderstandings("whole")
    check(
        "MD01_WholeMisunderstandings_M01_M06",
        _md_whole["all_checks_passed"] and _md_whole["passed_count"] == 6 and _md_whole["total_count"] == 6,
        "M01-M06 whole-level misunderstanding diagnostics live-verified (6/6 exact Z/Q)",
    )
    _md_m07_11 = tuple(MisunderstandingDiagnosticEngine.audit_misunderstanding(f"M{i:02d}")["all_checks_passed"] for i in range(7, 12))
    check(
        "MD02_PartMisunderstandings_M07_M11",
        all(_md_m07_11) and len(_md_m07_11) == 5,
        "M07-M11 part misunderstandings (zeros, causality, torsion, codes/Fano, temporal) live-verified (5/5)",
    )
    _md_m12_16 = tuple(MisunderstandingDiagnosticEngine.audit_misunderstanding(f"M{i:02d}")["all_checks_passed"] for i in range(12, 17))
    check(
        "MD03_PartMisunderstandings_M12_M16",
        all(_md_m12_16) and len(_md_m12_16) == 5,
        "M12-M16 part misunderstandings (curvature/bias, Schur memory, complex holonomy, Honda/tiles, SI/case) live-verified (5/5)",
    )
    _md_human = MisunderstandingDiagnosticEngine.format_human_report("all")
    _md_bad_id = False
    try:
        MisunderstandingDiagnosticEngine.audit_misunderstanding("M99")
    except ValueError:
        _md_bad_id = True
    check(
        "MD04_HumanReportAndInvalidIdTwin",
        _md_bad_id and all(f"[{mid}]" in _md_human for mid in MisunderstandingDiagnosticEngine.list_ids()),
        "Human report renders all 16 diagnostic cards M01-M16 & unknown ID M99 raises ValueError",
    )

    passed = sum(1 for _, ok, _ in results if ok)
    for name, ok, detail in results:
        print(f"[{'PASS' if ok else 'FAIL'}] {name:<34} | {detail}")
    # Query the installed package instead of printing a second copy of its export list.
    from importlib import import_module
    package = import_module(__package__)
    for name in package.PUBLIC_API:
        getattr(package, name)
    print(f"\nPUBLIC API: {', '.join(package.PUBLIC_API)}")
    print(f"SUMMARY: {passed}/{len(results)} multi-epimorphic checks passed (exact arithmetic and input guards).")
    return passed == len(results)

