"""Zero-dependency exact JSON/Z/Q CLI interface (`48` audit & discovery modes)."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json
import re
from pathlib import Path
import sys
from typing import Any, Mapping, Sequence

from ._primitives import *  # noqa: F401, F403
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
from .verify import run_verification

def _cli_json_sanitize(obj: Any) -> Any:
    """Convert exact Z/Q/Whole structures cleanly to JSON-serializable objects without floats."""
    if obj is VOID:
        return "VOID"
    if isinstance(obj, (AtLeast, AtMost)):
        return repr(obj)
    if isinstance(obj, CertifiedInterval):
        return _cli_json_sanitize(obj.to_dict())
    if isinstance(obj, bool) or obj is None:
        return obj
    if isinstance(obj, int):
        return obj
    if isinstance(obj, Fraction):
        return obj.numerator if obj.denominator == 1 else f"{obj.numerator}/{obj.denominator}"
    if isinstance(obj, str):
        return obj
    if isinstance(obj, (list, tuple)):
        return [_cli_json_sanitize(v) for v in obj]
    if isinstance(obj, (set, frozenset)):
        return sorted((_cli_json_sanitize(v) for v in obj), key=str)
    if isinstance(obj, Mapping):
        out: dict[str, Any] = {}
        for k, v in obj.items():
            if isinstance(k, tuple):
                ks = ",".join(str(x) for x in k)
            else:
                ks = str(k)
            out[ks] = _cli_json_sanitize(v)
        return out
    return str(obj)


def _cli_parse_scalar_Q(val: Any) -> Fraction:
    """Parse an int, Fraction, or exact rational/decimal string into Fraction with zero float creation."""
    if isinstance(val, bool):
        raise ValueError("Boolean is not a rational scalar")
    if isinstance(val, Fraction):
        return val
    if isinstance(val, int):
        return Fraction(val, 1)
    if isinstance(val, str):
        s = val.strip()
        if not s:
            raise ValueError("Empty scalar string")
        return Fraction(s)
    raise ValueError(f"Unsupported scalar type: {type(val).__name__}")


def _cli_load_json_exact(spec: str) -> Any:
    """Load JSON from a file path (if existing file) or inline JSON string with parse_float=Fraction."""
    if os.path.isfile(spec):
        with open(spec, "r", encoding="utf-8") as fh:
            text = fh.read()
    else:
        text = spec
    def distinct_members(pairs):
        members = {}
        for name, value in pairs:
            if name in members:
                raise ValueError(f"Duplicate JSON member {name!r}")
            members[name] = value
        return members

    return json.loads(text, parse_float=Fraction, object_pairs_hook=distinct_members)


def _cli_parse_cell(raw: str) -> Any:
    """Parse a CSV/TSV cell strictly without floats: empty->VOID, exact int->int, p/q->Fraction, else str."""
    s = raw.strip()
    if s == "":
        return VOID
    if s[0] in "+-":
        body = s[1:]
        if body.isdecimal():
            return int(s)
    elif s.isdecimal():
        return int(s)
    if "/" in s:
        parts = s.split("/")
        if len(parts) == 2:
            num_s, den_s = parts[0].strip(), parts[1].strip()
            num_ok = (num_s[1:] if num_s.startswith(("+", "-")) else num_s).isdecimal()
            den_ok = den_s.isdecimal() and int(den_s) > 0
            if num_ok and den_ok:
                return Fraction(int(num_s), int(den_s))
    return s


def _cli_parse_vec_Q(spec: str, expected_len: int) -> list[Fraction]:
    s = spec.strip()
    if s.startswith("[") and s.endswith("]"):
        try:
            arr = json.loads(s, parse_float=Fraction)
        except json.JSONDecodeError:
            inner = s[1:-1].strip()
            vec = [_cli_parse_scalar_Q(tok) for tok in inner.split(",")]
        else:
            if not isinstance(arr, list):
                raise ValueError("Vector JSON must be a list")
            vec = [_cli_parse_scalar_Q(v) for v in arr]
    elif s.startswith("["):
        raise ValueError("Malformed bracketed vector")
    else:
        vec = [_cli_parse_scalar_Q(tok) for tok in s.split(",")]
    if len(vec) != expected_len:
        raise ValueError(f"Expected vector of length {expected_len}, got {len(vec)}")
    return vec


def _cli_list_tools() -> None:
    catalog = {
        "Core Multi-Epimorphic Kernel": [
            "VOID, AtLeast, AtMost — typed structural absence & one-sided exact rational bounds",
            "SplitEpimorphism — exact quotient/section/residual sectioned short exact views (split-exact strictly when section s is a homomorphism)",
            "Whole — container-free multi-epimorphic relation kernel (kernel_partition, availability, defect_size, minimal_acquisition, epimorphic_regime)",
        ],
        "Ten Relational Dimensions": [
            "Nominal, Ordinal, Temporal, Spatial, Causal, Cardinal, Differential, Conditional, Conjunctival, Horizonal",
            "EpochJournal, SectionedInt, PairedEvidence, EvidenceLedger",
        ],
        "Exact Z/Q Linear Algebra & Integral Torsion": [
            "rref_Q, nullspace_Q, matmul_Q, inv_Q, det_Q — exact rational matrix algebra",
            "smith_normal_form_Z — exact unimodular U*A*V == D diagonalization preserving integral torsion",
            "solve_diophantine_Z — exact integer linear solver with rational/torsion obstruction certificates",
            "integral_homology_Z — exact Betti numbers & integral torsion factors of chain complexes",
        ],
        "Markov, Symplectic & Refinement Holonomy": [
            "ExactMarkovAnalyzer — strictly iterative Tarjan SCC, exact hitting times, absorption, stationary & cyclic currents (dense + from_sparse)",
            "RationalSymplecticStepper — drift-free symplectic stepping & automatic quadratic invariant discovery",
            "RefinementHolonomy — scale-transported cocycles, circuit-cone coercivity, Mittag-Leffler/lim^1, Hensel p-adic lift, LDL^T coercivity, discrete Hodge, central & twisted H^2(Q, A_phi), toric quadratic reciprocity, exact LP/Farkas, Sturm root isolation, Lagrange 2D reduction",
            "ArtifactStripper — redisplay deduplication, chart-artifact detection, circularity blocking, next_coordinate emission & GF(2) packet coloop audit",
        ],
        "Exact Finitary Algebraic, Geometric & Stochastic Solvers": [
            "AlgebraicStructures — circulant_row_sum_invert, graded_algebra_socle_dim, free_bracket_necklace_dimensions, grothendieck_k0_audit, minimize_dfa_congruence, verify_prefix_separation, impartial_game_nim_and_beatty, linear_system_reachability_duality",
            "FormalAnalysisAndGeometry — formal_ode_and_inverse_pde, polynomial_pullback_degree_escape, polyhedral_lattice_reciprocity, connected_sum_chiral_separation, subdivision_loop_holonomy, formal_laurent_residue_and_discrete_cr, discrete_harmonic_greens_kernel, volterra_neumann_vs_fredholm, discrete_variational_noether, cellular_morse_inequalities",
            "StochasticAndMetricSystems — martingale_ruin_and_stopping, transfer_matrix_1d_correlation, four_point_tree_metric_audit",
        ],
        "Foundational Constructs, Operators & Negative-Field Bridges": [
            "QuotientPhaseAndDirichletEngine — quotient_k_step_phase_recovery, sparse_quotient_inverse, unit_group_order_census, block_mahalanobis_split, parity_run_params, dirichlet_green_unit_trace",
            "OperatorsAndNegativeField — operator_7bit_mirrors, prefix_carry_add, horn_and_closure, polarized_horn_audit, cayley_so3, gibbs_from_so3",
        ],
        "Deep Frontier & Automated Symbolic Discovery Engines": [
            "HomologyStabilizerAndIdealEngine — simplicial_hodge_and_torsion, persistent_homology_Q, audit_quantum_stabilizer, graph_tutte_polynomial, tropical_max_cycle_mean, grobner_basis_Q, mp_reduce_Q, lll_reduce_Z, hensel_lift_root, max_flow_min_cut_Q, audit_character_table, rewrite_to_normal_form, audit_rewrite_confluence",
            "SymbolicDiscoveryEngine — discover_minimal_recurrence_Q, discover_polynomial_relation_Q, synthesize_blind_fiber_separator",
            "RationalJet — exact Q[eps]/(eps^k) ring with multiplicative & compositional reversion",
            "EllipticCurveFp — exact cubic group law over F_p with float-free Hasse bound",
        ],
        "Finite Geometry, Cyclic Transfers & Spectral/Routing Engines": [
            "FiniteGeometryAndCyclicTransfers — centered_greens_kernel, cyclic_norm_defect_obstruction, exact_subset_mirror_lift, palindrome_alu_converse_group, klein_quadric_section_torsion, source_circulation_audit, wieferich_lift_decoupling, symplectic_3360_and_petersen_f2, pasch_trade_tight_frame_char5",
            "SpectralResponseAndRoutingEngine — bare_metal_flex_transfer_audit, gram_leverage_and_directed_cover, affine_formation_compatibility, markov_lumping_audit, euler_mode_multiplicity_recovery, pack_prime_powers, unpack_prime_powers, causal_spectral_action",
            "CyclotomicTransducerAndNumberEngine — monotone_mask_circulation_audit, order_index_power_transport, cyclotomic_poly, cyclotomic_divided_difference_Q, weighted_cyclotomic_all_cell, nonetale_terminal_kernel_complement, full16_numeral_prime_inverse, ramanujan_weight, ramanujan_order_projectors, laurent_carry_shift_matrix, successor_graph_determinant, dynamic_radix_difference, symmetric_statistic_param_recovery, mixed_radix_char_and_root_theta",
            "TraceAlgebraAndCombinatorialCodeEngine — kloosterman_trace_split_and_popcount, qary_code_decompose_and_kappa, dual_puncture_and_f8_trace_invert, borrow_triangle_hinge_audit, complementary_loss_modular_inverse, winding_grouped_bf16_dot, holonomy_loop_return_raw2, minimal_953_1054_tower, asymmetric_resolvent_split, counterface_1792_partition, floor_seam_14row",
            "BoundarySpectralAndPhysicalResponseEngine — dither_residual_decode, cyclic_block_monodromy_audit, desnanot_jacobi_qd_audit, hypocoercive_observability_audit, markov_lumping_coarsest_refinement, c6_helical_emergent_equipoise, symmetric_hessian_consistency_audit, seked_rwy_rational_circle_and_reciprocity, probe_harmonic_degeneracy_audit, thermal_cov_and_occupancy_ceiling, two_chart_jet_chain_rule",
        ],
        "Silicon Bit-Routing, Grammars & Cyclotomic-Graph Engines": [
            "SiliconBitRoutingAndCarrierEngine — horizon8_dual_chart_decompose, continuous_6byte_step_and_invert, crt112_phase_decompose, cyclic_kogge_stone_eac, f16_cubic_noncollision_audit, chiral_7bit_exact_mul, coset_collapse_dot7, spoke_shift_3567_healing_audit, linked_fold_24fn_and_null_trichotomy, cyclic_linear_descent_16x16, excess3_ge5",
            "LingCodeScriptAndDissolutionEngine — reversible_4lane_readhead_step_and_invert, greek_latin_case_seam_audit, unique_equivariant_section_qsec_audit, dyadic_ternary_coset_sum_audit, anchor_free_ternary_phase_invert",
            "AliasingGraphCographicAndPrimalityEngine — weight2_aliasing_cayley_spectrum, cographic_min_cut_kernel_audit, carmichael_liouville_primality_audit, blind_tread_base_shear_invert, rectangular_bbp_spike_audit, pgl2_cross_ratio_invert, thirty_plane_bose_mesner_AR3, wrapped_thermometry_gyrator_plasma_audit",
        ],
        "Heat-Flow Seams, Carrier-Free Order, Cavitation & Standards Engines": [
            "ContinuousEquipoiseAndCavitationEngine — pair_rest_equipoise_and_seam_audit, substance_relation_moment_det, rank1_boundary_lift_and_off_character_audit, flat_view_stretch_curl_audit, nested_void_euler_cavitation",
            "PureOrderCarryBounceAndWalshEngine — pure_order_1to1_vs_carrier_audit, dual_base_carry_bounce_moments, walsh_affine_carry_spectrum, dual_form_gamma_m_and_all_a_deadness, central_crt_contact_and_3adic_lift",
            "ScenePresentationAndStandardsEngine — scene_4cell_contingency_and_domain_guard, parity_rank_ladder_and_qsec_audit, five_field_g_not_and_999999_audit, standards_brep_x3d_and_cross_script_audit",
        ],
        "Completion, Information/Causation & Functoriality (Faces XIII-XV)": [
            "CertifiedInterval, CertifiedCompletionEngine — sqrt_bracket, pi_machin_bracket, exp_and_log_bracket, log2_bracket, archimedean_truncation_audit",
            "InformationAndCausationEngine — kraft_mcmillan_audit, exact_mutual_info_and_dpi, structural_causal_do_intervention",
            "FiniteCategory, FunctorialityAndComputabilityEngine — check_functor, check_natural_transformation, cantor_diagonal_and_halting_obstruction, check_topography",
        ],
        "Nominal Apposition, Spectral Positivity & Collatz Carry Matrices": [
            "Whole.involution_shift_regime — shifted involution fixed/mirror/defect analysis",
            "NominalAppositionAndResidualWordEngine — preventing_relation_exaptation_check, signed_positional_residual_word, octonion_fano_associator",
            "ConstructiveLoewnerAndJacobiEngine — monic_jacobi_bond_flux_and_sturm, loewner_pick_positivity_witness, irredundant_view_join_and_zero_overshoot_flush",
            "CollatzCarryMatrixEngine — carry_matrix_and_weight_law, unscrambling_and_block_swap_invariance",
            "PositionalFoldingAndOpticsEngine — reflected_way_bit_rope, askew_field_cycle, voyager_gradient_lensing_jet",
        ],
        "Measure, Harmonic, PDE, Topology, Galois/Lie & Decision Engines": [
            "RealMeasureAndConcentrationEngine — signed_jordan_hahn_and_lebesgue, jensen_holder_markov_chebyshev, doob_meyer_and_optional_stopping, darboux_monotone_bracket",
            "ComplexAndHarmonicAnalysisEngine — rational_laurent_residue, mobius_cross_ratio_invariance, exact_cyclotomic_dft_and_donoho_stark",
            "FunctionalAnalysisAndPDEEngine — rational_gram_schmidt_and_commutator, lax_milgram_cea_galerkin_audit, discrete_gronwall_and_cfl_upwind",
            "TopologyAndDifferentialGeometryEngine — alexandroff_finite_topology, simplicial_cup_product_pairing, polar_christoffel_and_descartes_gauss_bonnet",
            "GaloisSheafLieAndNumberTheoryEngine — f8_galois_frobenius_correspondence, cech_h1_finite_cover, lie_killing_cartan_and_sl2z, quadratic_non_ufd_and_pell",
            "LogicCategoryAndMechanismEngine — propositional_resolution_and_stlc_confluence, categorical_pullback_yoneda_monad, nash_arrow_vcg_and_quadratic_kkt",
        ],
        "Collatz Affine Transport & Obstruction Separation Engines": [
            "CollatzAffineTransportEngine — collatz_offset_decoder_and_first_crossings, collatz_two_semigroups_all_splits_and_cosets",
            "ResidualTransportAndObstructionEngine — residual_transport_semijoin_and_retraction_wall, hr2_sat_lie_jet_and_zsygmondy_audit",
            "HFieldAndTransportEngine — h_field_envelope_and_pressure_audit, transport_contract_audit, validate_transport_contract",
        ],
        "ASCII/SESSCII Boundaries, Physical Constants & Terminology Topology": [
            "AsciiSessciiAndBoundaryEngine — ascii_aperture_decompose, complementary_ascii_parity_coordinates, exact_borrow_cocycle_audit, abelian_affine_wall_audit, sesscii_chart_transport_and_ribosome_audit, horizon_delimiter_framing_audit",
            "PhysicalConstantIncidenceEngine — dimensional_equipoise_kernel, mod2_integral_lift_audit, partial_reciprocal_polynomial_involution, unimodular_coupled_laws_audit, formal_resolvent_and_contact_inverse",
            "TerminologyTopologyEngine — set_map_vs_linear_kernel_audit, forbidden_collapses_audit, presentation_residuals_schema_audit, audit_terminology_tables",
        ],
        "Temporal Geometry, Choreography & Differential Syndrome Upgrades": [
            "TemporalRhythmAndChoreographyEngine — temporal_categories_and_rhythm_audit, four_epochs_and_open_tail_pigeonhole_audit, coupled_choreography_and_moving_base_audit, multi_clock_cocycle_and_cwr_obstruction_audit, dispersive_delay_schur_memory_and_lag_cov_audit, phase_moment_rank_and_step_descent_audit",
            "DifferentialSyndromeAndRetimingEngine — five_layer_retiming_hierarchy_and_law4_audit, turyn_golay_lift_and_addressed_boundary_derivative_audit, plural_jitter_schur_covariance_and_psd_audit, silicon_dither_sigma_delta_and_sign_flip_flush_audit, subtle_detune_triadic_basin_and_chirality_audit, triad_jitter_identity_and_fiber_scope_audit",
        ],
        "Universal Axiom-to-Axiom Transition Connections": [
            "UniversalTransitionBridgeEngine — relative_offset_and_t_blind_trade_audit, invariant_type_and_gauge_holonomy_audit, universal_pin_calculus_and_fano_isolator_audit, spectral_inertia_laguerre_and_boundary_obstruction_audit, jacobi_two_site_cut_and_bond_flux_bridge_audit, heat_invariants_coproduct_and_hermite_unfolding_audit, collatz_midy_trade_and_complement_tree_audit, multiplicative_tile_indicator_and_off_idempotents_audit, honda_height_h_padic_valuation_audit, compact_fip_and_analytic_boundary_guard_audit, full_universal_transitions_audit",
        ],
        "Human Misunderstanding-to-Truth Diagnostics (M01-M16)": [
            "MisunderstandingDiagnosticEngine — list_ids, audit_misunderstanding, audit_all_misunderstandings, format_human_report (--audit-misunderstandings, --explain-misunderstandings)",
        ],
    }
    print("pure_relations — Exact Zero-Float Mathematical & Relational Instrument Catalog\n")
    for group, items in catalog.items():
        print(f"[{group}]")
        for item in items:
            print(f"  - {item}")
        print()


def _cli_audit_table(
    path: str,
    target: str,
    delimiter: str | None = None,
    known_spec: str | None = None,
    max_rows: int | None = None,
) -> dict[str, Any]:
    if not os.path.isfile(path):
        raise FileNotFoundError(f"Table file not found: {path}")
    if delimiter is None:
        delim = "\t" if path.lower().endswith(".tsv") else ","
    elif delimiter.lower() == "tab":
        delim = "\t"
    elif delimiter.lower() == "comma":
        delim = ","
    elif len(delimiter) == 1:
        delim = delimiter
    else:
        raise ValueError("delimiter must be 'tab', 'comma', or a single character")

    if max_rows is not None:
        max_rows = _exact_int(max_rows)
        if max_rows < 1:
            raise ValueError("max_rows must be >= 1")

    rows: list[dict[str, Any]] = []
    # The text decoder may buffer bytes from later records. Validate UTF-8
    # when a field participates so --max-rows also bounds input errors.
    invalid_byte = re.compile(r"[\udc80-\udcff]")
    with open(path, "r", encoding="utf-8", errors="surrogateescape", newline="") as fh:
        reader = csv.DictReader(fh, delimiter=delim)
        if not reader.fieldnames:
            raise ValueError("Table file has no header row")
        fieldnames = list(reader.fieldnames)
        if any(invalid_byte.search(h) for h in fieldnames):
            raise ValueError("Table header contains invalid UTF-8")
        if any(h is None or str(h).strip() == "" for h in fieldnames):
            raise ValueError("Table header contains an empty column name")
        if len(set(fieldnames)) != len(fieldnames):
            seen_h: set[str] = set()
            dups = sorted({h for h in fieldnames if h in seen_h or seen_h.add(h)})
            raise ValueError(f"Table header contains duplicate column names: {dups}")
        if target not in fieldnames:
            raise ValueError(f"Target column '{target}' not found in headers: {fieldnames}")
        while max_rows is None or len(rows) < max_rows:
            raw_row = next(reader, None)
            if raw_row is None:
                break
            if None in raw_row:
                raise ValueError(f"Record ending on line {reader.line_num} has extra columns beyond the {len(fieldnames)} headers")
            if any(raw_row[col] is None for col in fieldnames):
                raise ValueError(f"Record ending on line {reader.line_num} has fewer columns than the {len(fieldnames)} headers")
            if any(invalid_byte.search(v) for v in raw_row.values()):
                raise ValueError(f"Record ending on line {reader.line_num} contains invalid UTF-8")
            rows.append({col: _cli_parse_cell(raw_row[col]) for col in fieldnames})
    if not rows:
        raise ValueError("Table contains zero data rows")

    whole = Whole.from_dicts(rows)
    stripper = ArtifactStripper(whole)
    dedup = stripper.deduplicate_views()
    if known_spec:
        known_roles = [c if c in fieldnames else c.strip()
                       for c in next(csv.reader([known_spec])) if c.strip()]
        for c in known_roles:
            if c not in fieldnames:
                raise ValueError(f"Known column '{c}' not found in headers")
    else:
        known_roles = [c for c in fieldnames if c != target]

    avail = whole.availability(known_roles, target)
    defect_n = whole.defect_size(known_roles, target)
    domain = whole.joint_domain_rows(known_roles, target)
    if defect_n:
        scope = "contradicted"
    elif not domain["both"]:
        scope = "no_joint_rows"
    elif len(domain["both"]) < len(rows):
        scope = "holds_on_joint_rows"
    else:
        scope = "holds_on_all_rows"

    # Exact O(n)-per-subset minimal determining basis discovery over canonical non-target columns
    # Choose one observed input per class. A class represented by the target
    # can still contain a distinct input column with the same partition.
    cand_cols = []
    for members in dedup["redisplay_classes"].values():
        inputs = [col for col in members if col != target]
        if inputs:
            cand_cols.append(inputs[0])
    empty_determines = whole.defect_size([], target) == 0
    all_cands_determine = empty_determines or (bool(cand_cols) and whole.defect_size(cand_cols, target) == 0)
    minimal_bases: list[tuple[str, ...]] = []
    minimal_bases_exhaustive = True
    if empty_determines:
        minimal_bases.append(())
    elif all_cands_determine:
        singletons = [c for c in cand_cols if whole.defect_size([c], target) == 0]
        for s in singletons:
            minimal_bases.append((s,))
        rem = [c for c in cand_cols if c not in singletons]
        if rem and whole.defect_size(rem, target) == 0:
            found_sets: list[frozenset[str]] = [frozenset(b) for b in minimal_bases]
            max_k = min(len(rem), 6)
            hit_cap = len(rem) > 6
            for k in range(2, max_k + 1):
                if len(minimal_bases) >= 16:
                    hit_cap = True
                    break
                for comb in itertools.combinations(rem, k):
                    cset = frozenset(comb)
                    if any(fb.issubset(cset) for fb in found_sets):
                        continue
                    if whole.defect_size(comb, target) == 0:
                        minimal_bases.append(comb)
                        found_sets.append(cset)
                        if len(minimal_bases) >= 16:
                            hit_cap = True
                            break
            if hit_cap:
                minimal_bases_exhaustive = False
                if not minimal_bases:
                    # Exact O(|rem|) backward pruning guarantees at least one true minimal basis of any order > 6
                    pruned = list(rem)
                    for col in list(rem):
                        trial = [c for c in pruned if c != col]
                        if whole.defect_size(trial, target) == 0:
                            pruned = trial
                    minimal_bases.append(tuple(pruned))

    redundant_columns = [
        {"canonical": rep, "redundant_aliases": list(members[1:])}
        for rep, members in dedup["redisplay_classes"].items()
        if len(members) > 1
    ]
    next_coord_summary: dict[str, Any] | None = None
    if defect_n > 0:
        nc = stripper.emit_next_coordinate(known_roles, target)
        next_coord_summary = {
            "new_role_name": nc["new_role_name"],
            "unresolved_fiber_count": nc["unresolved_fiber_count"],
            "minimal_separator_cardinality": nc["minimal_separator_cardinality"],
            "defect_before": nc["defect_before"],
            "defect_after": nc["defect_after"],
        }

    return {
        "file": path,
        "rows_audited": len(rows),
        "columns": fieldnames,
        "target": target,
        "known_roles": known_roles,
        "canonical_roles": list(dedup["canonical_roles"]),
        "duplicate_redisplay_count": dedup["duplicate_redisplay_count"],
        "redundant_columns": redundant_columns,
        "target_determined_by_known": avail["available"],
        "known_target_scope": scope,
        "known_target_rows": {
            "both": domain["both"], "known_only": domain["a_only"],
            "target_only": domain["b_only"], "neither": domain["neither"],
        },
        "partial_comparisons": [
            {"columns": [left, right], **comparison}
            for (left, right), comparison in dedup["partial_comparisons"].items()
        ],
        "defect_pair_count": defect_n,
        "obstruction_witness": avail.get("obstruction_pair"),
        "target_determined_by_all_columns": all_cands_determine,
        "basis_candidate_columns": cand_cols,
        "all_candidate_joint_rows": whole.joint_domain_rows(cand_cols, target)["both"],
        "minimal_determining_bases": [list(b) for b in minimal_bases],
        "minimal_basis_domains": [
            {"columns": list(b), "joint_rows": whole.joint_domain_rows(b, target)["both"]}
            for b in minimal_bases
        ],
        "minimal_bases_exhaustive": minimal_bases_exhaustive,
        "minimal_basis_count_bound": (
            len(minimal_bases) if minimal_bases_exhaustive else AtLeast(len(minimal_bases))
        ),
        "next_coordinate_synthesis": next_coord_summary,
    }


def _cli_audit_snf(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    mat_raw = raw["matrix"] if isinstance(raw, Mapping) and "matrix" in raw else raw
    if not isinstance(mat_raw, list) or any(not isinstance(row, list) for row in mat_raw):
        raise ValueError("SNF input must be a 2D JSON matrix or {'matrix': [[...]]}")
    A = [[_exact_int(v) for v in row] for row in mat_raw]
    return smith_normal_form_Z(A)


def _cli_audit_symplectic(
    spec: str,
    steps: int = 10,
    dt_spec: str | None = None,
    q0_spec: str | None = None,
    p0_spec: str | None = None,
) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    mat_raw = raw["matrix"] if isinstance(raw, Mapping) and "matrix" in raw else raw
    if not isinstance(mat_raw, list) or not mat_raw or any(not isinstance(row, list) for row in mat_raw):
        raise ValueError("Symplectic input must be a non-empty 2D JSON matrix or {'matrix': [[...]]}")
    M_in = [[_cli_parse_scalar_Q(v) for v in row] for row in mat_raw]
    if dt_spec is not None:
        # Build exact 2d x 2d symplectic Euler step matrix from d x d stiffness matrix K
        d = len(M_in)
        if any(len(row) != d for row in M_in):
            raise ValueError("Stiffness matrix K must be square when --dt is supplied")
        dt = _cli_parse_scalar_Q(dt_spec)
        dt2 = dt * dt
        step_mat: list[list[Fraction]] = [[Fraction(0)] * (2 * d) for _ in range(2 * d)]
        for i in range(d):
            step_mat[i][i] = Fraction(1)
            step_mat[i][d + i] = dt
            for j in range(d):
                step_mat[d + i][j] = -dt * M_in[i][j]
                step_mat[d + i][d + j] = (Fraction(1) if i == j else Fraction(0)) - dt2 * M_in[i][j]
    else:
        step_mat = M_in

    stepper = RationalSymplecticStepper(step_mat)
    d = stepper.d
    q0 = _cli_parse_vec_Q(q0_spec, d) if q0_spec is not None else [Fraction(1)] + [Fraction(0)] * (d - 1)
    p0 = _cli_parse_vec_Q(p0_spec, d) if p0_spec is not None else [Fraction(0)] * d
    state0 = tuple(q0 + p0)
    stateN = stepper.step(state0, steps)
    forms = stepper.conserved_quadratic_forms()
    vals0 = tuple(RationalSymplecticStepper.eval_quadratic(Q_m, state0) for Q_m in forms)
    valsN = tuple(RationalSymplecticStepper.eval_quadratic(Q_m, stateN) for Q_m in forms)
    return {
        "phase_dim": stepper.dim,
        "steps": _exact_int(steps),
        "dt": _cli_parse_scalar_Q(dt_spec) if dt_spec is not None else None,
        "is_symplectic": stepper.is_symplectic,
        "determinant": stepper.determinant,
        "initial_state": state0,
        "final_state": stateN,
        "conserved_quadratic_form_count": len(forms),
        "invariant_values_initial": vals0,
        "invariant_values_final": valsN,
        "invariants_preserved_exact": bool(forms) and (vals0 == valsN),
        "symplectic_defect": stepper.symplectic_defect,
    }


def _cli_audit_markov(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    if isinstance(raw, Mapping) and "transitions" in raw and "n" in raw:
        n_s = _exact_int(raw["n"])
        tr_raw = raw["transitions"]
        tr_list: list[tuple[int, int, Fraction]] = []
        if isinstance(tr_raw, Mapping):
            for u_s, targets in tr_raw.items():
                if not isinstance(targets, Mapping):
                    raise ValueError(f"Transition targets for state {u_s!r} must be a JSON object")
                u_i = int(u_s)
                if not 0 <= u_i < n_s:
                    raise ValueError(f"State {u_s!r} out of range 0..{n_s - 1}")
                tr_list.extend((u_i, int(v_s), _cli_parse_scalar_Q(p_s))
                               for v_s, p_s in targets.items())
        elif isinstance(tr_raw, list):
            for edge in tr_raw:
                if not isinstance(edge, list) or len(edge) != 3:
                    raise ValueError("Each sparse transition entry must be a 3-element list [u, v, p]")
                tr_list.append((_exact_int(edge[0]), _exact_int(edge[1]), _cli_parse_scalar_Q(edge[2])))
        else:
            raise ValueError("Sparse 'transitions' must be a JSON object or list of [u, v, p] triples")
        analyzer = ExactMarkovAnalyzer.from_sparse(n_s, tr_list)
    else:
        mat_raw = raw["matrix"] if isinstance(raw, Mapping) and "matrix" in raw else raw
        if not isinstance(mat_raw, list) or not mat_raw or any(not isinstance(row, list) for row in mat_raw):
            raise ValueError("Markov input must be a 2D JSON matrix or {'n': N, 'transitions': ...}")
        P = [[_cli_parse_scalar_Q(v) for v in row] for row in mat_raw]
        analyzer = ExactMarkovAnalyzer(P)
    res = analyzer.analyze()
    out: dict[str, Any] = {
        "state_count": analyzer.n,
        "closed_classes": res["closed_classes"],
        "absorbing_states": res["absorbing_states"],
        "transient_states": res["transient_states"],
        "stationary_dim": res["stationary_dim"],
        "stationary": res["stationary"],
        "all_closed_classes_reversible": res["all_closed_classes_reversible"],
        "detailed_balance_reversible": res["detailed_balance_reversible"],
        "current_divergence_free_and_skew": res["current_divergence_free_and_skew"],
        "current_J_sparse": res["current_J_sparse"],
    }
    if res["absorbing_analysis"] is not None:
        ab = res["absorbing_analysis"]
        out["hitting_times"] = ab["hitting_times"]
        out["class_absorption_probabilities"] = ab["class_absorption_probabilities"]
        if ab["absorption_probabilities"] is not None:
            out["absorption_probabilities"] = ab["absorption_probabilities"]
    return out


def _cli_discover_recurrence(spec: str, min_over: int = 1) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    seq_raw = raw["sequence"] if isinstance(raw, Mapping) and "sequence" in raw else raw
    if not isinstance(seq_raw, list) or len(seq_raw) < 3:
        raise ValueError("Recurrence input must be a JSON list of >= 3 exact numbers or {'sequence': [...]}")
    seq = [_cli_parse_scalar_Q(v) for v in seq_raw]
    res = SymbolicDiscoveryEngine.discover_minimal_recurrence_Q(seq, min_overdetermination=min_over)
    return {"length": len(seq), "min_overdetermination": min_over, "found": res is not None, "recurrence": res}


def _cli_discover_lll(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    mat_raw = raw["basis"] if isinstance(raw, Mapping) and "basis" in raw else raw
    if not isinstance(mat_raw, list) or not mat_raw or any(not isinstance(row, list) for row in mat_raw):
        raise ValueError("LLL input must be a non-empty 2D integer JSON matrix or {'basis': [[...]]}")
    basis = [[_exact_int(v) for v in row] for row in mat_raw]
    return HomologyStabilizerAndIdealEngine.lll_reduce_Z(basis)


def _cli_audit_hodge(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    if not isinstance(raw, Mapping) or "vertices" not in raw or "triangles" not in raw:
        raise ValueError("Hodge input must be a JSON object {'vertices': [...], 'triangles': [...], 'cochain': [...]}")
    verts = [_exact_int(v) for v in raw["vertices"]]
    tris = [[_exact_int(v) for v in t] for t in raw["triangles"]]
    cochain = [_cli_parse_scalar_Q(v) for v in raw["cochain"]] if "cochain" in raw and raw["cochain"] is not None else None
    res = HomologyStabilizerAndIdealEngine.simplicial_hodge_and_torsion(verts, tris, cochain)
    res.pop("d0", None)
    res.pop("d1", None)
    return res


def _cli_audit_stabilizer(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    gens = raw["generators"] if isinstance(raw, Mapping) and "generators" in raw else raw
    if not isinstance(gens, list) or not gens:
        raise ValueError("Stabilizer input must be a JSON list of Pauli strings or {'generators': [...]}")
    return HomologyStabilizerAndIdealEngine.audit_quantum_stabilizer(gens)


def _cli_audit_grobner(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    polys_raw = raw["generators"] if isinstance(raw, Mapping) and "generators" in raw else raw
    if not isinstance(polys_raw, list) or not polys_raw:
        raise ValueError("Grobner input must be a JSON list of sparse polynomials [[[exp], coeff], ...]")
    gens: list[dict[tuple[int, ...], Fraction]] = []
    for p_raw in polys_raw:
        if not isinstance(p_raw, list):
            raise ValueError("Each polynomial must be a list of [[exp...], coeff] pairs")
        poly: dict[tuple[int, ...], Fraction] = {}
        for term in p_raw:
            if not isinstance(term, list) or len(term) != 2 or not isinstance(term[0], list):
                raise ValueError("Each term must be [[exp_0, ...], coeff]")
            exp = tuple(_exact_int(e) for e in term[0])
            poly[exp] = poly.get(exp, Fraction(0)) + _cli_parse_scalar_Q(term[1])
        gens.append(poly)
    G = HomologyStabilizerAndIdealEngine.grobner_basis_Q(gens)
    return {
        "input_generator_count": len(gens),
        "reduced_basis_size": len(G),
        "reduced_basis": [[[list(e), c] for e, c in sorted(p.items())] for p in G],
    }


def _cli_audit_tree(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    mat_raw = raw["matrix"] if isinstance(raw, Mapping) and "matrix" in raw else raw
    if not isinstance(mat_raw, list) or not mat_raw or any(not isinstance(row, list) for row in mat_raw):
        raise ValueError("Tree-metric input must be a 2D distance matrix or {'matrix': [[...]]}")
    D = [[_cli_parse_scalar_Q(v) for v in row] for row in mat_raw]
    return StochasticAndMetricSystems.four_point_tree_metric_audit(D)


def _cli_audit_greens(side_spec: str) -> dict[str, Any]:
    s = _exact_int(int(side_spec))
    res = FiniteGeometryAndCyclicTransfers.centered_greens_kernel(s)
    return {
        "s": res["s"],
        "active_inverse_exact": res["active_inverse_exact"],
        "active_inverse_trace": res["active_inverse_trace"],
        "active_det": res["active_det"],
        "row_distinct_counts": res["row_distinct_counts"],
        "collision_sum": res["collision_sum"],
        "pillai_gcd_sum": res["pillai_gcd_sum"],
        "sym_antisym_energy_ratio": res["sym_antisym_energy_ratio"],
        "total_T_sq": res["total_T_sq"],
    }


def _cli_audit_gram_leverage(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    vecs = raw["vectors"] if isinstance(raw, Mapping) and "vectors" in raw else raw
    if not isinstance(vecs, list) or not vecs or any(not isinstance(row, list) for row in vecs):
        raise ValueError("Gram-leverage input must be a 2D list of vectors or {'vectors': [[...]]}")
    return SpectralResponseAndRoutingEngine.gram_leverage_and_directed_cover(
        [[_cli_parse_scalar_Q(v) for v in row] for row in vecs]
    )


def _cli_audit_formation(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    if not isinstance(raw, Mapping) or "positions" not in raw or "velocities" not in raw:
        raise ValueError("Formation input must be a JSON object {'positions': [[...]], 'velocities': [[...]]}")
    pos = [[_cli_parse_scalar_Q(v) for v in row] for row in raw["positions"]]
    vel = [[_cli_parse_scalar_Q(v) for v in row] for row in raw["velocities"]]
    return SpectralResponseAndRoutingEngine.affine_formation_compatibility(pos, vel)


def _cli_audit_lumping(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    if not isinstance(raw, Mapping) or "Q" not in raw or "P" not in raw or "B" not in raw:
        raise ValueError("Lumping input must be a JSON object {'Q': [[...]], 'P': [[...]], 'B': [[...]]}")
    Qm = [[_cli_parse_scalar_Q(v) for v in row] for row in raw["Q"]]
    Pm = [[_cli_parse_scalar_Q(v) for v in row] for row in raw["P"]]
    Bm = [[_cli_parse_scalar_Q(v) for v in row] for row in raw["B"]]
    return SpectralResponseAndRoutingEngine.markov_lumping_audit(Qm, Pm, Bm)


def _cli_audit_monotone_mask(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    mask_raw = raw["mask"] if isinstance(raw, Mapping) and "mask" in raw else raw
    if not isinstance(mask_raw, list) or not mask_raw:
        raise ValueError("Monotone-mask input must be a non-empty JSON list or {'mask': [...]}")
    return CyclotomicTransducerAndNumberEngine.monotone_mask_circulation_audit([_cli_parse_scalar_Q(v) for v in mask_raw])


def _cli_audit_cyclotomic(n_spec: str) -> dict[str, Any]:
    n = _exact_int(int(n_spec))
    return CyclotomicTransducerAndNumberEngine.cyclotomic_divided_difference_Q(n)


def _cli_audit_qary_code(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    if not isinstance(raw, Mapping) or "q" not in raw or "H_cols" not in raw or "x" not in raw:
        raise ValueError("q-ary code input must be a JSON object {'q': int, 'H_cols': [[...]], 'x': [...]}")
    q = _exact_int(raw["q"])
    H_cols = [[_exact_int(v) for v in col] for col in raw["H_cols"]]
    x = [_exact_int(v) for v in raw["x"]]
    return TraceAlgebraAndCombinatorialCodeEngine.qary_code_decompose_and_kappa(q, H_cols, x)


def _cli_audit_lumping_refine(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    if not isinstance(raw, Mapping) or "n" not in raw or "arcs" not in raw or "init_part" not in raw:
        raise ValueError("Lumping-refine input must be {'n': int, 'arcs': [[u,v],...], 'init_part': [...]}")
    n_s = _exact_int(raw["n"])
    arcs = [(_exact_int(e[0]), _exact_int(e[1])) for e in raw["arcs"]]
    init_p = [_exact_int(c) for c in raw["init_part"]]
    return BoundarySpectralAndPhysicalResponseEngine.markov_lumping_coarsest_refinement(n_s, arcs, init_p)


def _cli_audit_horizon8(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    if not isinstance(raw, Mapping) or "prior" not in raw or "current" not in raw or "horizon" not in raw:
        raise ValueError("Horizon8 input must be {'prior': int, 'current': int, 'horizon': int}")
    return SiliconBitRoutingAndCarrierEngine.horizon8_dual_chart_decompose(
        _exact_int(raw["prior"]), _exact_int(raw["current"]), _exact_int(raw["horizon"])
    )


def _cli_audit_readhead(spec: str) -> dict[str, Any]:
    # Accepts either raw text string or JSON list of bytes
    try:
        raw = _cli_load_json_exact(spec)
        if isinstance(raw, list):
            data = [_exact_int(b) for b in raw]
        elif isinstance(raw, str):
            data = list(raw.encode("utf-8"))
        elif isinstance(raw, Mapping) and "text" in raw:
            data = list(str(raw["text"]).encode("utf-8"))
        else:
            data = list(spec.encode("utf-8"))
    except Exception:
        data = list(spec.encode("utf-8"))
    return LingCodeScriptAndDissolutionEngine.reversible_4lane_readhead_step_and_invert(data)


def _cli_audit_cographic_cut(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    if not isinstance(raw, Mapping) or "n" not in raw or "edges" not in raw:
        raise ValueError("Cographic-cut input must be {'n': int, 'edges': [[u,v],...]}")
    n_v = _exact_int(raw["n"])
    edges = [(_exact_int(e[0]), _exact_int(e[1])) for e in raw["edges"]]
    return AliasingGraphCographicAndPrimalityEngine.cographic_min_cut_kernel_audit(n_v, edges)


def _cli_audit_primality_cl(n_spec: str) -> dict[str, Any]:
    return AliasingGraphCographicAndPrimalityEngine.carmichael_liouville_primality_audit(_exact_int(int(n_spec)))


def _cli_audit_equipoise(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    if not isinstance(raw, Mapping) or "a" not in raw or "b" not in raw or "R" not in raw:
        raise ValueError("Equipoise input must be {'a': val, 'b': val, 'R': val, 'c': val?}")
    return ContinuousEquipoiseAndCavitationEngine.pair_rest_equipoise_and_seam_audit(
        _cli_parse_scalar_Q(raw["a"]),
        _cli_parse_scalar_Q(raw["b"]),
        _cli_parse_scalar_Q(raw["R"]),
        _cli_parse_scalar_Q(raw.get("c", 1)),
    )


def _cli_audit_pure_order(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    if isinstance(raw, int):
        return PureOrderCarryBounceAndWalshEngine.pure_order_1to1_vs_carrier_audit(_exact_int(raw))
    if not isinstance(raw, Mapping) or "N" not in raw:
        raise ValueError("Pure-order input must be N or {'N': int, 'mult': int?, 'shift': int?}")
    return PureOrderCarryBounceAndWalshEngine.pure_order_1to1_vs_carrier_audit(
        _exact_int(raw["N"]), _exact_int(raw.get("mult", 3)), _exact_int(raw.get("shift", 1))
    )


def _cli_audit_walsh_carry(l_spec: str) -> dict[str, Any]:
    return PureOrderCarryBounceAndWalshEngine.walsh_affine_carry_spectrum(_exact_int(int(l_spec)))


def _cli_audit_scene_contingency(spec: str) -> dict[str, Any]:
    raw = _cli_load_json_exact(spec)
    if not isinstance(raw, Mapping) or "cells" not in raw or "K" not in raw or "H_om" not in raw or "H_J" not in raw:
        raise ValueError("Scene-contingency input must be {'cells': [c0,c1,c2,c3], 'K': int, 'H_om': int, 'H_J': int}")
    return ScenePresentationAndStandardsEngine.scene_4cell_contingency_and_domain_guard(
        [_exact_int(c) for c in raw["cells"]],
        _exact_int(raw["K"]),
        _exact_int(raw["H_om"]),
        _exact_int(raw["H_J"]),
    )


def _cli_audit_interval(spec: str) -> dict[str, Any]:
    if spec == "default":
        return {
            "sqrt_2": CertifiedCompletionEngine.sqrt_bracket(2, steps=20),
            "pi": CertifiedCompletionEngine.pi_machin_bracket(terms=8),
            "log2_8": CertifiedCompletionEngine.log2_bracket(8),
            "truncation_ambiguous": CertifiedCompletionEngine.archimedean_truncation_audit(
                Fraction(101, 100), Fraction(1, 10), Fraction(1)
            ),
        }
    raw = _cli_load_json_exact(spec)
    if not isinstance(raw, Mapping):
        raise ValueError("Interval audit expects JSON object or omitted spec for default brackets")
    return {
        "sqrt": CertifiedCompletionEngine.sqrt_bracket(_cli_parse_scalar_Q(raw.get("radicand", 2)), _exact_int(raw.get("steps", 20))),
        "pi": CertifiedCompletionEngine.pi_machin_bracket(_exact_int(raw.get("terms", 8))),
        "log2": CertifiedCompletionEngine.log2_bracket(_cli_parse_scalar_Q(raw.get("log2_arg", 8))),
    }


def _cli_audit_info_causal(spec: str) -> dict[str, Any]:
    if spec == "default":
        return {
            "kraft": InformationAndCausationEngine.kraft_mcmillan_audit((1, 2, 3, 3), 2),
            "dpi": InformationAndCausationEngine.exact_mutual_info_and_dpi(
                [[Fraction(3, 8), Fraction(1, 8)], [Fraction(1, 8), Fraction(3, 8)]],
                markov_channel=[[Fraction(3, 4), Fraction(1, 4)], [Fraction(1, 4), Fraction(3, 4)]],
            ),
            "do_simpson": InformationAndCausationEngine.structural_causal_do_intervention(
                {(0, 0, 1): 8, (0, 0, 0): 8, (0, 1, 1): 3, (0, 1, 0): 1, (1, 0, 1): 0, (1, 0, 0): 4, (1, 1, 1): 4, (1, 1, 0): 12},
                intervene_x=1,
                target_y=1,
            ),
        }
    raw = _cli_load_json_exact(spec)
    if not isinstance(raw, Mapping) or "joint_counts" not in raw:
        raise ValueError("Info-causal audit requires {'joint_counts': [[...]], 'markov_channel'?: [[...]]} or omitted spec")
    return InformationAndCausationEngine.exact_mutual_info_and_dpi(
        raw["joint_counts"], raw.get("markov_channel")
    )


def _cli_audit_category_topo(spec: str) -> dict[str, Any]:
    if spec == "default":
        w = Whole.from_tuples(("x", "y", "t"), [(0, 1, 0), (1, 1, 1), (0, 2, 1), (1, 2, 0)])
        return {
            "cantor_anti_diag": FunctorialityAndComputabilityEngine.cantor_diagonal_and_halting_obstruction(
                [[1, 0, 1], [0, 1, 0], [1, 1, 0]]
            ),
            "anti_topography": FunctorialityAndComputabilityEngine.check_topography(w, ["x", "y"], "t"),
        }
    raw = _cli_load_json_exact(spec)
    if isinstance(raw, Mapping) and "table_bits" in raw:
        return FunctorialityAndComputabilityEngine.cantor_diagonal_and_halting_obstruction(raw["table_bits"])
    raise ValueError("Category-topo audit expects {'table_bits': [[0,1],...]} or omitted spec")


def _cli_audit_loewner_jacobi(spec: str) -> dict[str, Any]:
    if spec == "default":
        xs = (Fraction(0), Fraction(1), Fraction(2))
        return {
            "jacobi_sturm": ConstructiveLoewnerAndJacobiEngine.monic_jacobi_bond_flux_and_sturm(
                (Fraction(1), Fraction(3)), (Fraction(1, 3), Fraction(2, 3)), Fraction(5), trunc_n=4
            ),
            "loewner_pick": ConstructiveLoewnerAndJacobiEngine.loewner_pick_positivity_witness(
                xs,
                [x - Fraction(1, x + 1) - Fraction(1, x + 2) for x in xs],
                [Fraction(1) + Fraction(1, (x + 1) ** 2) + Fraction(1, (x + 2) ** 2) for x in xs],
            ),
        }
    raw = _cli_load_json_exact(spec)
    if not isinstance(raw, Mapping) or "atoms" not in raw or "weights" not in raw:
        raise ValueError("Loewner-Jacobi audit expects {'atoms': [...], 'weights': [...], 'a_probe'?: val} or omitted spec")
    return ConstructiveLoewnerAndJacobiEngine.monic_jacobi_bond_flux_and_sturm(
        [_cli_parse_scalar_Q(v) for v in raw["atoms"]],
        [_cli_parse_scalar_Q(v) for v in raw["weights"]],
        _cli_parse_scalar_Q(raw.get("a_probe", 5)),
        raw.get("trunc_n"),
    )


def _cli_audit_collatz_matrix(spec: str) -> dict[str, Any]:
    if spec == "default":
        return {
            "integer_cycle_1_0": CollatzCarryMatrixEngine.carry_matrix_and_weight_law((1, 0)),
            "non_integer_1_0_0_1_0": CollatzCarryMatrixEngine.carry_matrix_and_weight_law((1, 0, 0, 1, 0)),
            "block_swap": CollatzCarryMatrixEngine.unscrambling_and_block_swap_invariance((1, 0, 1), (0, 0)),
        }
    raw = _cli_load_json_exact(spec)
    if isinstance(raw, list):
        return CollatzCarryMatrixEngine.carry_matrix_and_weight_law([_exact_int(b) for b in raw])
    if isinstance(raw, Mapping) and "run_bits" in raw:
        return CollatzCarryMatrixEngine.carry_matrix_and_weight_law([_exact_int(b) for b in raw["run_bits"]])
    raise ValueError("Collatz-matrix audit expects JSON list [1,0,...], {'run_bits': [...]}, or omitted spec")


def _cli_audit_analysis_and_pde(spec: str) -> dict[str, Any]:
    k_spec = 1 if spec == "default" else _exact_int(_cli_load_json_exact(spec).get("pole_order", 2))
    return {
        "signed_hahn_lebesgue": RealMeasureAndConcentrationEngine.signed_jordan_hahn_and_lebesgue(
            [3, -2, 4, -5], [1, 2, 1, 3]
        ),
        "concentration": RealMeasureAndConcentrationEngine.jensen_holder_markov_chebyshev(
            [0, 2, 4], [1, 3, 2], [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)], 3, 2
        ),
        "doob_optional_stopping": RealMeasureAndConcentrationEngine.doob_meyer_and_optional_stopping(
            [[0, 1, 3], [0, 1, -1], [0, -1, 1], [0, -1, -3]], [Fraction(1, 4)] * 4, [1, 1, 2, 2], [2, 1, 2, 2]
        ),
        "laurent_residue": ComplexAndHarmonicAnalysisEngine.rational_laurent_residue([0, 1], 1, max(2, k_spec), [1, 1]),
        "donoho_stark": ComplexAndHarmonicAnalysisEngine.exact_cyclotomic_dft_and_donoho_stark(
            [1, 0, 0, 1, 0, 0], subgrid_step=3
        ),
        "galerkin_cea": FunctionalAnalysisAndPDEEngine.lax_milgram_cea_galerkin_audit(
            [[4, 1], [1, 3]], [1, 2], [[1, 0]], [Fraction(1, 3)]
        ),
        "cfl_stable": FunctionalAnalysisAndPDEEngine.discrete_gronwall_and_cfl_upwind(
            [0, 1, 0, 0, 0, 0], Fraction(1, 2), 6
        ),
    }


def _cli_audit_topology_and_curvature(spec: str) -> dict[str, Any]:
    r_val = Fraction(3) if spec == "default" else _cli_parse_scalar_Q(_cli_load_json_exact(spec).get("r", 3))
    t2_tris = [(i, (i + 1) % 7, (i + 3) % 7) for i in range(7)] + [(i, (i + 3) % 7, (i + 2) % 7) for i in range(7)]
    return {
        "alexandroff_t0": TopologyAndDifferentialGeometryEngine.alexandroff_finite_topology(
            [0, 1, 2], [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2)]
        ),
        "torus_7v_cup": TopologyAndDifferentialGeometryEngine.simplicial_cup_product_pairing(range(7), t2_tris),
        "rp2_6v_torsion": TopologyAndDifferentialGeometryEngine.simplicial_cup_product_pairing(
            range(6),
            [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 1), (1, 2, 4), (2, 3, 5), (3, 4, 1), (4, 5, 2), (5, 1, 3)],
        ),
        "christoffel_gauss_bonnet": TopologyAndDifferentialGeometryEngine.polar_christoffel_and_descartes_gauss_bonnet(
            r_val,
            [
                {"name": "tetrahedron", "V": 4, "E": 6, "F": 4, "vertex_turns": [Fraction(1, 2)] * 4},
                {"name": "cube", "V": 8, "E": 12, "F": 6, "vertex_turns": [Fraction(3, 4)] * 8},
                {"name": "torus7v", "V": 7, "E": 21, "F": 14, "vertex_turns": [Fraction(1)] * 7},
            ],
        ),
    }


def _cli_audit_galois_lie_and_rings(spec: str) -> dict[str, Any]:
    d_pell = 7 if spec == "default" else _exact_int(_cli_load_json_exact(spec).get("D", 7))
    return {
        "f8_galois": GaloisSheafLieAndNumberTheoryEngine.f8_galois_frobenius_correspondence(),
        "cech_mobius_h1": GaloisSheafLieAndNumberTheoryEngine.cech_h1_finite_cover(
            3, 2, {(0, 1): 0, (1, 2): 0, (2, 0): 1}
        ),
        "lie_killing_cartan_sl2z": GaloisSheafLieAndNumberTheoryEngine.lie_killing_cartan_and_sl2z(),
        "quadratic_pell": GaloisSheafLieAndNumberTheoryEngine.quadratic_non_ufd_and_pell(d_pell),
    }


def _cli_audit_logic_and_mechanisms(spec: str) -> dict[str, Any]:
    _ = spec
    return {
        "resolution_stlc": LogicCategoryAndMechanismEngine.propositional_resolution_and_stlc_confluence(
            [(1, 2), (-1, 2), (1, -2), (-1, -2)]
        ),
        "category_yoneda_monad": LogicCategoryAndMechanismEngine.categorical_pullback_yoneda_monad(),
        "nash_arrow_vcg_kkt": LogicCategoryAndMechanismEngine.nash_arrow_vcg_and_quadratic_kkt(),
    }


def _cli_audit_collatz_transport(spec: str) -> dict[str, Any]:
    k_lim = 50 if spec == "default" else _exact_int(_cli_load_json_exact(spec).get("K", 50))
    return {
        "collatz_offset_decoder": CollatzAffineTransportEngine.collatz_offset_decoder_and_first_crossings(k_lim),
        "collatz_semigroups_cosets": CollatzAffineTransportEngine.collatz_two_semigroups_all_splits_and_cosets(),
        "transport_semijoin_retraction": ResidualTransportAndObstructionEngine.residual_transport_semijoin_and_retraction_wall(),
    }


def _cli_audit_obstructions_and_fibers(spec: str) -> dict[str, Any]:
    _ = spec
    return {
        "hr2_lie_jet_zsygmondy": ResidualTransportAndObstructionEngine.hr2_sat_lie_jet_and_zsygmondy_audit(),
        "semijoin_and_rh_nogo": ResidualTransportAndObstructionEngine.residual_transport_semijoin_and_retraction_wall(),
    }



def _cli_audit_terminology(spec: str) -> dict[str, Any]:
    _ = spec
    repo_root = Path(__file__).resolve().parent.parent
    ot = repo_root / "terminology" / "OBJECT_TYPES.tsv"
    tr = repo_root / "terminology" / "TERMINOLOGY_TRANSITIONS.tsv"
    gl = repo_root / "terminology" / "GLOSSARY.md"
    if ot.exists() and tr.exists():
        tbl = TerminologyTopologyEngine.audit_terminology_tables(ot, tr, gl if gl.exists() else None)
        live_metrics = {
            "orphan_count": tbl.get("orphan_count", 0),
            "missing_endpoints": len(tbl.get("missing_endpoints", ())),
            "glossary_missing": len(tbl.get("glossary_missing_types", ())),
        }
    else:
        tbl = TerminologyTopologyEngine.audit_terminology_tables()
        live_metrics = None
    return {
        "set_map_vs_kernel": TerminologyTopologyEngine.set_map_vs_linear_kernel_audit(),
        "forbidden_collapses": TerminologyTopologyEngine.forbidden_collapses_audit(),
        "presentation_residuals": TerminologyTopologyEngine.presentation_residuals_schema_audit(live_metrics=live_metrics),
        "transitions_table": tbl,
    }


def _cli_audit_ascii_sesscii(spec: str) -> dict[str, Any]:
    byte_val = 0x41 if spec == "default" else _exact_int(_cli_load_json_exact(spec).get("byte", 0x41))
    return {
        "aperture": AsciiSessciiAndBoundaryEngine.ascii_aperture_decompose(byte_val),
        "complementary_parity": AsciiSessciiAndBoundaryEngine.complementary_ascii_parity_coordinates(),
        "borrow_cocycle": AsciiSessciiAndBoundaryEngine.exact_borrow_cocycle_audit(),
        "abelian_wall_142857": AsciiSessciiAndBoundaryEngine.abelian_affine_wall_audit(),
        "sesscii_transport_observer": AsciiSessciiAndBoundaryEngine.sesscii_chart_transport_and_ribosome_audit(),
        "horizon_delimiters": AsciiSessciiAndBoundaryEngine.horizon_delimiter_framing_audit(),
    }


def _cli_audit_physical_constants(spec: str) -> dict[str, Any]:
    _ = spec
    return {
        "dimensional_equipoise": PhysicalConstantIncidenceEngine.dimensional_equipoise_kernel(),
        "mod2_integral_lift": PhysicalConstantIncidenceEngine.mod2_integral_lift_audit(),
        "partial_reciprocal": PhysicalConstantIncidenceEngine.partial_reciprocal_polynomial_involution(),
        "unimodular_laws": PhysicalConstantIncidenceEngine.unimodular_coupled_laws_audit(),
        "formal_resolvent": PhysicalConstantIncidenceEngine.formal_resolvent_and_contact_inverse(),
    }


def _cli_audit_timing_rhythm(spec: str) -> dict[str, Any]:
    if spec == "default":
        kwargs: dict[str, int] = {}
    else:
        payload = _cli_load_json_exact(spec)
        kwargs = {
            key: _exact_int(payload[key])
            for key in ("m", "b", "tempo_num", "tempo_den", "meter_stride")
            if key in payload
        }
    return {
        "temporal_categories_and_rhythm": TemporalRhythmAndChoreographyEngine.temporal_categories_and_rhythm_audit(**kwargs),
        "four_epochs_and_open_tail": TemporalRhythmAndChoreographyEngine.four_epochs_and_open_tail_pigeonhole_audit(),
        "coupled_choreography_and_moving_base": TemporalRhythmAndChoreographyEngine.coupled_choreography_and_moving_base_audit(),
        "multi_clock_and_cwr_obstruction": TemporalRhythmAndChoreographyEngine.multi_clock_cocycle_and_cwr_obstruction_audit(),
        "dispersive_schur_and_lag_cov": TemporalRhythmAndChoreographyEngine.dispersive_delay_schur_memory_and_lag_cov_audit(),
        "phase_moment_and_step_descent": TemporalRhythmAndChoreographyEngine.phase_moment_rank_and_step_descent_audit(),
    }


def _cli_audit_differential_upgrades(spec: str) -> dict[str, Any]:
    n_max = 30 if spec == "default" else _exact_int(_cli_load_json_exact(spec).get("n_max", 30))
    return {
        "five_layer_retiming_and_law4": DifferentialSyndromeAndRetimingEngine.five_layer_retiming_hierarchy_and_law4_audit(),
        "turyn_golay_and_boundary_deriv": DifferentialSyndromeAndRetimingEngine.turyn_golay_lift_and_addressed_boundary_derivative_audit(),
        "plural_jitter_and_schur_psd": DifferentialSyndromeAndRetimingEngine.plural_jitter_schur_covariance_and_psd_audit(),
        "silicon_dither_sigma_delta_flush": DifferentialSyndromeAndRetimingEngine.silicon_dither_sigma_delta_and_sign_flip_flush_audit(),
        "detune_triadic_and_chirality": DifferentialSyndromeAndRetimingEngine.subtle_detune_triadic_basin_and_chirality_audit(),
        "triad_jitter_and_fiber_scope": DifferentialSyndromeAndRetimingEngine.triad_jitter_identity_and_fiber_scope_audit(n_max=n_max),
    }


def _cli_audit_hfield_transport(spec: str) -> dict[str, Any]:
    _ = spec
    return {
        "h_field_envelope_and_pressure": HFieldAndTransportEngine.h_field_envelope_and_pressure_audit(),
        "transport_contract": HFieldAndTransportEngine.transport_contract_audit(),
    }


def _cli_audit_universal_transitions(spec: str) -> dict[str, Any]:
    _ = spec
    return UniversalTransitionBridgeEngine.full_universal_transitions_audit()


def _cli_audit_misunderstandings(spec: str) -> dict[str, Any]:
    return MisunderstandingDiagnosticEngine.audit_all_misunderstandings(spec)


def _cli_explain_misunderstandings(spec: str) -> str:
    return MisunderstandingDiagnosticEngine.format_human_report(spec)


def _cli_main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python3 -B -m pure_relations",
        description=(
            "Exact zero-float multi-epimorphic relational, algebraic, homological, "
            "Markov, symplectic, quantum-stabilizer, Grobner, LLL & discovery instrument (stdlib only)."
        ),
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--verify",
        action="store_true",
        help="Run the full exact zero-float self-verification suite (default if no arguments).",
    )
    mode.add_argument(
        "--list-tools",
        action="store_true",
        help="Print a concise structured catalog of public classes and functions grouped by task.",
    )
    mode.add_argument(
        "--audit-table",
        metavar="PATH",
        help="Run exact ArtifactStripper/functional-dependency/blind-fiber audit on a CSV/TSV file.",
    )
    mode.add_argument(
        "--audit-snf",
        metavar="JSON_OR_FILE",
        help="Compute exact integer Smith Normal Form U*A*V == D and torsion invariants.",
    )
    mode.add_argument(
        "--audit-symplectic",
        metavar="JSON_OR_FILE",
        help="Run exact rational symplectic evolution (2d x 2d step matrix, or d x d stiffness matrix with --dt).",
    )
    mode.add_argument(
        "--audit-markov",
        metavar="JSON_OR_FILE",
        help="Run exact iterative Tarjan SCC, stationary, hitting-time & cyclic-current Markov audit.",
    )
    mode.add_argument(
        "--discover-recurrence",
        metavar="JSON_OR_FILE",
        help="Discover minimal overdetermined exact rational linear recurrence with Hankel certificate.",
    )
    mode.add_argument(
        "--discover-lll",
        metavar="JSON_OR_FILE",
        help="Run exact zero-float unimodular Q-LLL integer lattice basis reduction.",
    )
    mode.add_argument(
        "--audit-hodge",
        metavar="JSON_OR_FILE",
        help="Run exact 3-way rational Hodge decomposition + integral SNF torsion audit on a simplicial 2-complex.",
    )
    mode.add_argument(
        "--audit-stabilizer",
        metavar="JSON_OR_FILE",
        help="Run exact F_2 symplectic quantum stabilizer isotropy, weight-1 syndrome & logical-quotient audit.",
    )
    mode.add_argument(
        "--audit-grobner",
        metavar="JSON_OR_FILE",
        help="Compute exact reduced multivariate ideal basis over Q from sparse polynomials.",
    )
    mode.add_argument(
        "--audit-tree",
        metavar="JSON_OR_FILE",
        help="Run exact triangle-inequality and four-point additive tree-metric audit.",
    )
    mode.add_argument(
        "--audit-greens",
        metavar="SIDE_S",
        help="Audit centered discrete potential kernel T(s,r,h), active inverse unit trace, 3:1 energy & Pillai GCD.",
    )
    mode.add_argument(
        "--audit-gram-leverage",
        metavar="JSON_OR_FILE",
        help="Compute exact squared leave-one-out leverage 1/(G^{-1})_{kk} and asymmetric directed cover matrix.",
    )
    mode.add_argument(
        "--audit-formation",
        metavar="JSON_OR_FILE",
        help="Audit affine formation-compatibility rank([1,X,V]) == rank([1,X]) on exact rational positions & velocities.",
    )
    mode.add_argument(
        "--audit-lumping",
        metavar="JSON_OR_FILE",
        help="Audit exact continuous-time Markov rate lumping closure Q*P == P*B and defect matrix.",
    )
    mode.add_argument(
        "--audit-monotone-mask",
        metavar="JSON_OR_FILE",
        help="Audit monotone cyclic mask rank against N - gcd(N, jumps) + 1 over Q.",
    )
    mode.add_argument(
        "--audit-cyclotomic",
        metavar="N",
        help="Compute exact Phi_N(X) and divided-difference Q_N(X) binary-coefficient audit.",
    )
    mode.add_argument(
        "--audit-qary-code",
        metavar="JSON_OR_FILE",
        help="Audit general prime-field [n, n-r, 3]_q tight packing & lossless syndrome decomposition.",
    )
    mode.add_argument(
        "--audit-lumping-refine",
        metavar="JSON_OR_FILE",
        help="Compute exact coarsest lumpable partition refinement cascade on a directed graph.",
    )
    mode.add_argument(
        "--audit-horizon8",
        metavar="JSON_OR_FILE",
        help="Audit dual-chart [8,4,4]<->[7,4,3] horizon8 translation & exact involution on {'prior','current','horizon'}.",
    )
    mode.add_argument(
        "--audit-readhead",
        metavar="TEXT_OR_JSON",
        help="Compute four-lane byte state and replay the supplied stream to its origin.",
    )
    mode.add_argument(
        "--audit-cographic-cut",
        metavar="JSON_OR_FILE",
        help="Audit exact cographic min-cut lambda(G) == d_min(ker_Q C_fund) on {'n': int, 'edges': [[u,v],...]}.",
    )
    mode.add_argument(
        "--audit-primality-cl",
        metavar="N",
        help="Run exact zero-float unit-exponent vs parity primality criterion lambda_C(N) - lambda_L(N) == N.",
    )
    mode.add_argument(
        "--audit-equipoise",
        metavar="JSON_OR_FILE",
        help="Audit continuous pair-vs-rest equipoise e=2gR, one-way seam +2 & Q[u] disc on {'a','b','R','c'?}.",
    )
    mode.add_argument(
        "--audit-pure-order",
        metavar="JSON_OR_FILE",
        help="Audit pure-order 1:1 downward inversion uniqueness vs radix carrier bias on {'N','mult'?,'shift'?}.",
    )
    mode.add_argument(
        "--audit-walsh-carry",
        metavar="L",
        help="Compute exact closed-form binary-character spectrum of affine carry C(w) over {0,1}^L.",
    )
    mode.add_argument(
        "--audit-scene-contingency",
        metavar="JSON_OR_FILE",
        help="Audit 4-cell F_2^2 subgroup xor_gap & (0,0) pure-gauge guard on {'cells':[4],'K','H_om','H_J'}.",
    )
    mode.add_argument(
        "--audit-interval",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit Face XIII zero-float CertifiedInterval brackets (sqrt, pi, log2, truncation separation).",
    )
    mode.add_argument(
        "--audit-info-causal",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit Face XIV Kraft budget, exact chi^2 & interval Shannon MI, Markov DPI & causal do(X).",
    )
    mode.add_argument(
        "--audit-category-topo",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit Face XV Cantor anti-diagonal & Anti-Topography chart-invariance gate.",
    )
    mode.add_argument(
        "--audit-loewner-jacobi",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit square-root-free Jacobi bond-flux, Sturm 3-count & Pick Loewner minors.",
    )
    mode.add_argument(
        "--audit-collatz-matrix",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit Collatz carry matrix A_r, w^T r==C(r) & block-swap det invariance.",
    )
    mode.add_argument(
        "--audit-analysis-and-pde",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit Real Measure/Hahn/Doob, Laurent/DFT Donoho-Stark & Galerkin Cea/CFL engines.",
    )
    mode.add_argument(
        "--audit-topology-and-curvature",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit Alexandroff T0, T^2 vs S^2vS^1vS^1 cup product, RP^2 torsion & Descartes Gauss-Bonnet.",
    )
    mode.add_argument(
        "--audit-galois-lie-and-rings",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit F8 Galois Frobenius, Cech H^1, Lie Killing/Cartan/SL2Z & Z[sqrt(-5)]/Pell.",
    )
    mode.add_argument(
        "--audit-logic-and-mechanisms",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit Resolution/STLC confluence, Yoneda/Monad, BoS Nash, Arrow 2/64, VCG & KKT QP.",
    )
    mode.add_argument(
        "--audit-collatz-transport",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit Collatz offset valuation decoder (K<=50), two-semigroup/coset, semijoin & retraction walls.",
    )
    mode.add_argument(
        "--audit-obstructions-and-fibers",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit 3-variable SAT projective fibers, Grobner Lie-jet, Zsigmondy m=6 & GL(3,2)xC6 order-8 wall.",
    )

    mode.add_argument(
        "--audit-terminology",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit set-map vs linear kernel, forbidden collapses, 16 presentation residuals & transition endpoints.",
    )
    mode.add_argument(
        "--audit-ascii-sesscii",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit ASCII byte aperture, (r, H(x)) recovery, borrow cocycles, abelian affine walls, SESSCII chart transport & FS/GS/RS/US.",
    )
    mode.add_argument(
        "--audit-physical-constants",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit open physical-constant equipoise I(S), mod-2 integral lifts, retained-box reciprocals & GL(Z) row invariance.",
    )
    mode.add_argument(
        "--audit-timing-rhythm",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit temporal categories, Sturmian rhythm, four epochs, moving-base Fredholm lifts, graded cocycles & dispersive Schur memory.",
    )
    mode.add_argument(
        "--audit-differential-upgrades",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit 5-layer [8,4,4] lane-occupancy retiming, Turyn [24,12,8] Golay lift, plural jitter/Schur minors, Sigma-Delta/flush, chirality & triad order variation.",
    )
    mode.add_argument(
        "--audit-hfield-transport",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit static continuation flex H(R), asymmetric Pi_u, open vs closed pullback joins, 6-layer aperture separation & 8-field transport contracts.",
    )
    mode.add_argument(
        "--audit-universal-transitions",
        nargs="?",
        const="default",
        metavar="JSON_OR_FILE",
        help="Audit all 10 universal axiom-to-axiom transition engines: relative offsets, gauge holonomy, k-pin calculus, Laguerre-Hankel transport, 2-site Jacobi cuts, heat invariants, Collatz Midy, multiplicative tiles, exact height-h p-adic valuation & Compact-FIP.",
    )
    mode.add_argument(
        "--audit-misunderstandings",
        nargs="?",
        const="default",
        metavar="SCOPE_OR_ID",
        help="Audit live zero-float diagnostics for M01-M16 ('all'/'default', 'whole', 'parts', or a single ID such as 'M03') as JSON.",
    )
    mode.add_argument(
        "--explain-misunderstandings",
        nargs="?",
        const="all",
        metavar="SELECTOR",
        help="Print clean human-readable cards explaining M01-M16 ('all', 'whole', 'parts', or 'M01'..'M16') with live witnesses.",
    )

    parser.add_argument("--target", help="Target column name for --audit-table.")
    parser.add_argument("--delimiter", help="Delimiter for --audit-table ('tab', 'comma', or single char).")
    parser.add_argument("--known", help="Comma-separated known columns for --audit-table (default: all non-target).")
    parser.add_argument("--max-rows", type=int, default=None, help="Optional maximum data rows to read in --audit-table.")
    parser.add_argument("--steps", type=int, default=10, help="Evolution step count for --audit-symplectic (default: 10).")
    parser.add_argument("--dt", default=None, help="Exact rational time step p/q (builds symplectic Euler matrix from K).")
    parser.add_argument("--q0", default=None, help="Initial position vector (comma-separated or JSON list) for --audit-symplectic.")
    parser.add_argument("--p0", default=None, help="Initial momentum vector (comma-separated or JSON list) for --audit-symplectic.")

    args = parser.parse_args(list(argv) if argv is not None else None)
    try:
        if args.list_tools:
            _cli_list_tools()
            return 0
        if args.audit_table is not None:
            if not args.target:
                parser.error("--audit-table requires --target <col>")
            report = _cli_audit_table(
                args.audit_table,
                target=args.target,
                delimiter=args.delimiter,
                known_spec=args.known,
                max_rows=args.max_rows,
            )
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_snf is not None:
            report = _cli_audit_snf(args.audit_snf)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_symplectic is not None:
            report = _cli_audit_symplectic(
                args.audit_symplectic,
                steps=args.steps,
                dt_spec=args.dt,
                q0_spec=args.q0,
                p0_spec=args.p0,
            )
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_markov is not None:
            report = _cli_audit_markov(args.audit_markov)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.discover_recurrence is not None:
            report = _cli_discover_recurrence(args.discover_recurrence)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.discover_lll is not None:
            report = _cli_discover_lll(args.discover_lll)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_hodge is not None:
            report = _cli_audit_hodge(args.audit_hodge)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_stabilizer is not None:
            report = _cli_audit_stabilizer(args.audit_stabilizer)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_grobner is not None:
            report = _cli_audit_grobner(args.audit_grobner)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_tree is not None:
            report = _cli_audit_tree(args.audit_tree)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_greens is not None:
            report = _cli_audit_greens(args.audit_greens)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_gram_leverage is not None:
            report = _cli_audit_gram_leverage(args.audit_gram_leverage)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_formation is not None:
            report = _cli_audit_formation(args.audit_formation)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_lumping is not None:
            report = _cli_audit_lumping(args.audit_lumping)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_monotone_mask is not None:
            report = _cli_audit_monotone_mask(args.audit_monotone_mask)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_cyclotomic is not None:
            report = _cli_audit_cyclotomic(args.audit_cyclotomic)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_qary_code is not None:
            report = _cli_audit_qary_code(args.audit_qary_code)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_lumping_refine is not None:
            report = _cli_audit_lumping_refine(args.audit_lumping_refine)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_horizon8 is not None:
            report = _cli_audit_horizon8(args.audit_horizon8)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_readhead is not None:
            report = _cli_audit_readhead(args.audit_readhead)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_cographic_cut is not None:
            report = _cli_audit_cographic_cut(args.audit_cographic_cut)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_primality_cl is not None:
            report = _cli_audit_primality_cl(args.audit_primality_cl)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_equipoise is not None:
            report = _cli_audit_equipoise(args.audit_equipoise)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_pure_order is not None:
            report = _cli_audit_pure_order(args.audit_pure_order)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_walsh_carry is not None:
            report = _cli_audit_walsh_carry(args.audit_walsh_carry)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_scene_contingency is not None:
            report = _cli_audit_scene_contingency(args.audit_scene_contingency)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_interval is not None:
            report = _cli_audit_interval(args.audit_interval)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_info_causal is not None:
            report = _cli_audit_info_causal(args.audit_info_causal)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_category_topo is not None:
            report = _cli_audit_category_topo(args.audit_category_topo)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_loewner_jacobi is not None:
            report = _cli_audit_loewner_jacobi(args.audit_loewner_jacobi)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_collatz_matrix is not None:
            report = _cli_audit_collatz_matrix(args.audit_collatz_matrix)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_analysis_and_pde is not None:
            report = _cli_audit_analysis_and_pde(args.audit_analysis_and_pde)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_topology_and_curvature is not None:
            report = _cli_audit_topology_and_curvature(args.audit_topology_and_curvature)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_galois_lie_and_rings is not None:
            report = _cli_audit_galois_lie_and_rings(args.audit_galois_lie_and_rings)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_logic_and_mechanisms is not None:
            report = _cli_audit_logic_and_mechanisms(args.audit_logic_and_mechanisms)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_collatz_transport is not None:
            report = _cli_audit_collatz_transport(args.audit_collatz_transport)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_obstructions_and_fibers is not None:
            report = _cli_audit_obstructions_and_fibers(args.audit_obstructions_and_fibers)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_terminology is not None:
            report = _cli_audit_terminology(args.audit_terminology)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_ascii_sesscii is not None:
            report = _cli_audit_ascii_sesscii(args.audit_ascii_sesscii)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_physical_constants is not None:
            report = _cli_audit_physical_constants(args.audit_physical_constants)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_timing_rhythm is not None:
            report = _cli_audit_timing_rhythm(args.audit_timing_rhythm)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_differential_upgrades is not None:
            report = _cli_audit_differential_upgrades(args.audit_differential_upgrades)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_hfield_transport is not None:
            report = _cli_audit_hfield_transport(args.audit_hfield_transport)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_universal_transitions is not None:
            report = _cli_audit_universal_transitions(args.audit_universal_transitions)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.audit_misunderstandings is not None:
            report = _cli_audit_misunderstandings(args.audit_misunderstandings)
            print(json.dumps(_cli_json_sanitize(report), indent=2))
            return 0
        if args.explain_misunderstandings is not None:
            print(_cli_explain_misunderstandings(args.explain_misunderstandings))
            return 0
        # Default / --verify
        return 0 if run_verification() else 1
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


