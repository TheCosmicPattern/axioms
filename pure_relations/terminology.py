"""Context-sensitive terminology topology: object types, reversible bridges, forbidden collapses & residual guards."""
from __future__ import annotations

from collections import deque
import csv
from fractions import Fraction
import math
from pathlib import Path
from typing import Any, Mapping, Sequence

from ._primitives import *  # noqa: F401, F403
from ._primitives import _exact_int, _popcount


class TerminologyTopologyEngine:
    """
    Constructive verification of context-sensitive terminology topology:
    set-map kernel relations vs algebraic kernels, pair defects vs subtractive defects,
    151 object types, 180 reversible TSV transition bridges,
    24 forbidden type collapses, 16 presentation residuals (R01..R16), and reversible TSV transition audits.
    """

    CANONICAL_TRANSITION_SAMPLE: tuple[tuple[str, str, str, str], ...] = (
        ("TR01", "KERNEL_RELATION", "FIBER_PARTITION", "A declared map"),
        ("TR06", "ALGEBRAIC_KERNEL", "ALGEBRAIC_IMAGE", "Homomorphism structure"),
        ("TR15", "COMMUTING_TRANSPORT", "PAIR_DEFECT", "A declared square"),
        ("TR16", "PAIR_DEFECT", "ADDITIVE_DEFECT", "An additive target"),
        ("TR47", "CANONICAL_REMAINDER", "ASCII_APERTURE_TRIPLE", "A modulo 32 and modulo 128 coordinate convention"),
        ("TR48", "ASCII_APERTURE_TRIPLE", "COMPLEMENTARY_PARITY_ADDRESS", "Invertible nibble check block A"),
        ("TR51", "BOOLEAN_COMPLEMENT", "ADDITIVE_DEFECT", "Fixed-width binary representation of non-negative integers"),
        ("TR53", "DIMENSIONAL_EXPONENT_VECTOR", "DIMENSIONAL_EQUIPOISE_KERNEL", "Declared dimension matrix D and affine balance sum lambda_k = 0"),
        ("TR54", "TYPED_RELATION", "RETAINED_EXPONENT_BOX", "Retained degree bounds d_{ji} and nonzero constraint on inverted coordinates"),
        ("TR56", "CONGRUENCE_RELATION", "EXACT_DIVISION_QUOTIENT", "Integral image membership test y in E*Z^n"),
        ("TR57", "NORMALIZATION_FREE_CONTACT", "COORDINATE_TIME_CHART", "Declared gauge foliation and paired differential registration"),
        ("TR60", "CLOSURE_BEAT", "ATOMIC_TICK", "Uniform calibration reference stride"),
        ("TR63", "EUCLIDEAN_QUOTIENT", "RHYTHM_RATIO_PATTERN", "A declared cut-ruler modulus and balanced threshold step law"),
        ("TR69", "PHASE_RESIDUE", "INTEGER_WINDING_COUNT", "A declared transversal section s and period P"),
        ("TR70", "TIMING_REGISTRATION", "OBSERVATION_RETURN_EPOCH", "A same-epoch return contract and post-return commit rule"),
        ("TR79", "TIMING_REGISTRATION", "BOUNDED_REGISTRATION_JITTER", "Declared bound J >= 0 and cumulative-sum envelope check"),
        ("TR81", "SYNDROME", "DISCRETE_REGISTRATION_SLIP", "Full kernel-residual check beyond parity-check syndrome alone"),
        ("TR83", "BOUNDED_REGISTRATION_JITTER", "FOUR_FIELD_DISPLACEMENT_PLURALITY", "Four unmerged channels, forward map U_i, and DISPLAY_ONLY tag"),
        ("TR84", "PAIR_DEFECT", "PAIRED_DIFFERENTIAL_OPERATOR", "Two declared situated realizations on a shared target carrier"),
        ("TR90", "ORBIT_RETURN_PERIOD", "CYCLE_PERIOD", "Declared distinction between state self-map dynamics and graph cochain cohomology"),
    )

    CANONICAL_SAMPLE_TYPES: frozenset[str] = frozenset({
        "KERNEL_RELATION", "FIBER_PARTITION", "ALGEBRAIC_KERNEL", "ALGEBRAIC_IMAGE",
        "COMMUTING_TRANSPORT", "PAIR_DEFECT", "ADDITIVE_DEFECT", "CANONICAL_REMAINDER",
        "ASCII_APERTURE_TRIPLE", "COMPLEMENTARY_PARITY_ADDRESS", "BOOLEAN_COMPLEMENT",
        "DIMENSIONAL_EXPONENT_VECTOR", "DIMENSIONAL_EQUIPOISE_KERNEL", "TYPED_RELATION",
        "RETAINED_EXPONENT_BOX", "CONGRUENCE_RELATION", "EXACT_DIVISION_QUOTIENT",
        "SITUATED_OCCURRENCE", "NORMALIZATION_FREE_CONTACT", "COORDINATE_TIME_CHART",
        "PROPER_PATH_ARC_LENGTH", "COORDINATE_INTERVAL_DIFFERENCE", "PATH_INTEGRATED_EXTENT",
        "ATOMIC_TICK", "CLOSURE_BEAT", "EUCLIDEAN_QUOTIENT", "RHYTHM_RATIO_PATTERN",
        "PHASE_RESIDUE", "INTEGER_WINDING_COUNT", "TIMING_REGISTRATION", "OBSERVATION_RETURN_EPOCH",
        "BOUNDED_REGISTRATION_JITTER", "SYNDROME", "DISCRETE_REGISTRATION_SLIP",
        "FOUR_FIELD_DISPLACEMENT_PLURALITY", "PAIRED_DIFFERENTIAL_OPERATOR",
        "ORBIT_RETURN_PERIOD", "CYCLE_PERIOD",
    })

    @staticmethod
    def set_map_vs_linear_kernel_audit() -> dict[str, Any]:
        """Constructive map-relation audit: Eq(q), Fib_q(y), Im(q), Miss(q), and Def_(a,b) vs additive defect."""
        domain = ("x0", "x1", "x2", "x3")
        codomain = ("y0", "y1", "y2")
        q_map = {"x0": "y0", "x1": "y0", "x2": "y1", "x3": "y1"}
        eq_q = {(x, xp) for x in domain for xp in domain if q_map[x] == q_map[xp]}
        fibers = {y: tuple(x for x in domain if q_map[x] == y) for y in codomain}
        im_q = {q_map[x] for x in domain}
        miss_q = set(codomain) - im_q
        n_q = {y: len(fibers[y]) for y in codomain}
        supp_nq = {y for y, cnt in n_q.items() if cnt != 0}
        codomain_partition_ok = (im_q & miss_q == set()) and (im_q | miss_q == set(codomain))

        # Non-group set map q cannot define additive coset x + ker(q); linear parity check H on Z_2^3 CAN
        # Pair-valued defect Def_(a,b)(x) = (q'(a(x)), b(q(x))) in bare set without subtraction
        q_prime = {"x0": "u0", "x1": "u0", "x2": "u1", "x3": "u0"}
        a_fn = {"x0": "x0", "x1": "x1", "x2": "x3", "x3": "x2"}
        b_fn = {"y0": "u0", "y1": "u1", "y2": "u0"}
        pair_defects = {x: (q_prime[a_fn[x]], b_fn[q_map[x]]) for x in domain}
        off_diagonal = {x: d for x, d in pair_defects.items() if d[0] != d[1]}
        diagonal_commutes = {x for x, d in pair_defects.items() if d[0] == d[1]}
        return {
            "eq_size": len(eq_q),
            "supp_nq_equals_im": supp_nq == im_q,
            "codomain_disjoint_partition": codomain_partition_ok,
            "miss_q": sorted(miss_q),
            "pair_defect_off_diagonal": off_diagonal,
            "pair_defect_commutes_count": len(diagonal_commutes),
        }

    @staticmethod
    def forbidden_collapses_audit() -> dict[str, Any]:
        """Witnesses separating core, temporal, jitter/drift/slip, phase/winding, and four-field collapses."""
        typed_distinct = (VOID != 0) and (VOID != ()) and (0 != ()) and (False != VOID) and (True != ())
        # Equal cardinality != isomorphism: C_4 vs C_2 x C_2 (size 4, multiset of element orders [1,2,4,4] vs [1,2,2,2])
        c4_orders = sorted([1, 4, 2, 4])
        v4_orders = sorted([1, 2, 2, 2])
        same_size_different_groups = (len(c4_orders) == len(v4_orders) == 4) and (c4_orders != v4_orders)
        # Four unequal complements on value 3 in ambient [0..7] (3-bit)
        set_comp = sorted({0, 1, 2, 3, 4, 5, 6, 7} - {3})       # 7 elements
        bool_xor_flip = 3 ^ 7                                   # 4 (F_2^3 complement)
        digit_comp_b10 = 9 - 3                                  # 6 (radix-10 wall complement)
        add_inv = -3                                            # -3 (integer group negation)
        all_four_complements_distinct = len({tuple(set_comp), bool_xor_flip, digit_comp_b10, add_inv}) == 4

        # 1. Temporal categories separated: coordinate vs duration vs registration vs tick vs closure beat vs cut-ruler ratio
        t_a = (10, 17, 25)
        t_b = (12, 16, 29)
        common_shift = 100
        t_a_shifted = tuple(v + common_shift for v in t_a)
        t_b_shifted = tuple(v + common_shift for v in t_b)
        dur_a = t_a[-1] - t_a[0]
        dur_a_shifted = t_a_shifted[-1] - t_a_shifted[0]
        reg_diff = tuple(b - a for a, b in zip(t_a, t_b))
        reg_diff_shifted = tuple(b - a for a, b in zip(t_a_shifted, t_b_shifted))
        tick_steps = tuple(1 for _ in range(7))
        q_cut = tuple((3 * h) // 7 for h in range(8))
        closure_beats = tuple(h for h in range(1, 8) if q_cut[h] > q_cut[h - 1])
        beat_gaps = (closure_beats[0],) + tuple(closure_beats[i] - closure_beats[i - 1] for i in range(1, len(closure_beats)))
        scaled_gaps = tuple(5 * g for g in beat_gaps)
        g_raw = math.gcd(*beat_gaps)
        g_scaled = math.gcd(*scaled_gaps)
        ratio_raw = tuple(Fraction(g, beat_gaps[0]) for g in beat_gaps)
        ratio_scaled = tuple(Fraction(g, scaled_gaps[0]) for g in scaled_gaps)
        temporal_categories_separated = (
            (t_a != t_a_shifted)
            and (dur_a == dur_a_shifted == 15)
            and (dur_a != t_a[-1])
            and (reg_diff == reg_diff_shifted == (2, -1, 4))
            and (reg_diff != dur_a)
            and (len(tick_steps) == 7 and set(tick_steps) == {1})
            and (closure_beats == (3, 5, 7) and beat_gaps == (3, 2, 2))
            and (len(set(beat_gaps)) == 2 and set(beat_gaps) == {7 // 3, (7 + 2) // 3})
            and (beat_gaps != scaled_gaps)
            and (tuple(g // g_raw for g in beat_gaps) == tuple(g // g_scaled for g in scaled_gaps))
            and (ratio_raw == ratio_scaled == (Fraction(1), Fraction(2, 3), Fraction(2, 3)))
        )

        # 1b. Explicit separation of 4 time roles & 2 duration roles (coboundary vs path integral)
        # Closed path x: 0 -> 2 -> 0: coordinate interval difference == 0, path-integrated extent == 4
        path_pts = (0, 2, 0)
        coord_interval_diff = path_pts[-1] - path_pts[0]
        path_integrated_extent = sum(abs(path_pts[i + 1] - path_pts[i]) for i in range(len(path_pts) - 1))
        # Lorentzian worldlines (dt, dx): straight (0,0)->(5,0) has proper sq 25; broken twin (0,0)->(3,2)->(5,4) has proper sq 5 + 0
        # Rational twin (0,0)->(5,4)->(10,0) has exact legs tau=3+3=6 < 10 straight
        straight_sq = 5 * 5 - 0 * 0
        leg1_sq = 3 * 3 - 2 * 2
        leg2_sq = 2 * 2 - 2 * 2
        rational_twin_sum = 3 + 3
        rational_straight = 10
        # Irreversible flow vs autonomous semigroup S(a+b) = S(a) S(b) for a, b >= 0 only (S(n) = 2**n on N vs reversal -1)
        irreversible_arrow_vals = (4, 1, 0)
        semigroup_law_nonneg = (2 ** (2 + 3) == (2 ** 2) * (2 ** 3))
        four_time_two_dur_separated = (
            coord_interval_diff == 0 < path_integrated_extent == 4
            and straight_sq == 25 > leg1_sq + leg2_sq == 5
            and leg1_sq == 5 and leg2_sq == 0
            and rational_twin_sum == 6 < rational_straight == 10
            and irreversible_arrow_vals[0] > irreversible_arrow_vals[1] > irreversible_arrow_vals[2]
            and semigroup_law_nonneg
        )

        # 2. Jitter vs secular drift vs zero-syndrome [7,4,3] codeword slip
        t_nom, j_bound = 10, 2
        two_j = 2 * j_bound
        ts_jit = (0, 11, 19, 31, 39, 50)
        ts_drift = (0, 12, 24, 36, 48, 60)
        jit_steps = tuple(ts_jit[k] - ts_jit[k - 1] - t_nom for k in range(1, len(ts_jit)))
        jit_cum = tuple(ts_jit[k] - ts_jit[0] - k * t_nom for k in range(1, len(ts_jit)))
        drift_steps = tuple(ts_drift[k] - ts_drift[k - 1] - t_nom for k in range(1, len(ts_drift)))
        drift_cum = tuple(ts_drift[k] - ts_drift[0] - k * t_nom for k in range(1, len(ts_drift)))

        def _syn7(word: int) -> int:
            s = 0
            for idx in range(7):
                if (word >> idx) & 1:
                    s ^= (idx + 1)
            return s

        tx_cw = 0b0011110  # weight-4 [7,4,3] codeword
        slip_cw = 0b0000111  # nonzero weight-3 [7,4,3] codeword
        rx_cw = tx_cw ^ slip_cw
        r_ker = rx_cw ^ tx_cw
        jitter_drift_slip_separated = (
            all(-two_j <= d <= two_j for d in jit_steps)
            and all(-two_j <= c <= two_j for c in jit_cum)
            and all(-two_j <= d <= two_j for d in drift_steps)
            and any(abs(c) > two_j for c in drift_cum)
            and (_syn7(tx_cw) == 0)
            and (_syn7(rx_cw) == 0)
            and (_syn7(r_ker) == 0)
            and (r_ker == slip_cw != 0)
            and (_popcount(r_ker) == 3)
        )

        # 3. Phase residue vs integer winding (2 != 18 mod 8) & quintic Hermite endpoint 2-jet equivalence
        period_p = 8
        x_low, x_high = 2, 18
        res_low, res_high = x_low % period_p, x_high % period_p
        w_low, w_high = (x_low - res_low) // period_p, (x_high - res_high) // period_p
        delta_x = x_high - x_low
        herm_0 = lambda u: Fraction(x_low)
        herm_2 = lambda u: Fraction(x_low) + delta_x * (6 * (u ** 5) - 15 * (u ** 4) + 10 * (u ** 3))
        dherm_2 = lambda u: delta_x * (30 * (u ** 4) - 60 * (u ** 3) + 30 * (u ** 2))
        ddherm_2 = lambda u: delta_x * (120 * (u ** 3) - 180 * (u ** 2) + 60 * u)
        phase_winding_separated = (
            (res_low == res_high == 2)
            and (w_low == 0 and w_high == 2 and w_low != w_high)
            and (res_low + period_p * w_low == 2 != 18 == res_high + period_p * w_high)
            and (herm_0(Fraction(0)) == herm_2(Fraction(0)) == 2)
            and (herm_2(Fraction(1)) % period_p == herm_0(Fraction(1)) % period_p == 2)
            and (dherm_2(Fraction(0)) == 0 and dherm_2(Fraction(1)) == 0)
            and (ddherm_2(Fraction(0)) == 0 and ddherm_2(Fraction(1)) == 0)
            and (herm_2(Fraction(1, 2)) - herm_0(Fraction(1, 2)) == Fraction(8))
            and (herm_2(Fraction(1)) != herm_0(Fraction(1)))
        )

        # 4. Four-field displacement plurality & DISPLAY_ONLY J_display -> 0 ablation backed by Whole.defect_size
        from .kernel import Whole

        j_acq = Fraction(1, 8)
        j_enc = Fraction(1, 16)
        j_medium_states = (Fraction(3, 4), Fraction(0))
        j_display_candidates = (Fraction(0), Fraction(3, 2), Fraction(7, 2))
        ndpr_rows: list[tuple[Fraction, Fraction, Fraction, Fraction, tuple[Fraction, Fraction], tuple[Fraction, Fraction]]] = []
        for jm in j_medium_states:
            for jd in j_display_candidates:
                phys_obs = (j_acq + j_enc + jm, jm - j_acq)
                leaky_obs = (phys_obs[0] + jd, phys_obs[1])
                ndpr_rows.append((j_acq, j_enc, jm, jd, phys_obs, leaky_obs))
        w_ndpr = Whole.from_tuples(
            ["j_acq", "j_enc", "j_medium", "j_display", "phys_obs", "leaky_obs"],
            ndpr_rows,
        )
        phys_part = w_ndpr.kernel_partition(["j_acq", "j_enc", "j_medium"])
        ndpr_display_ablation_separated = (
            w_ndpr.defect_size(["j_acq", "j_enc", "j_medium"], "phys_obs") == 0
            and all(len(blk) == 3 for blk in phys_part)
            and w_ndpr.defect_size(["j_acq", "j_enc", "j_medium"], "leaky_obs") > 0
            and w_ndpr.defect_size(["j_acq", "j_enc"], "phys_obs") > 0
        )

        return {
            "typed_absence_distinct": typed_distinct,
            "same_size_different_groups": same_size_different_groups,
            "all_four_complements_distinct": all_four_complements_distinct,
            "temporal_categories_separated": temporal_categories_separated and four_time_two_dur_separated,
            "four_time_and_two_duration_separated": four_time_two_dur_separated,
            "jitter_drift_slip_separated": jitter_drift_slip_separated,
            "phase_winding_separated": phase_winding_separated,
            "ndpr_display_ablation_separated": ndpr_display_ablation_separated,
        }

    @staticmethod
    def presentation_residuals_schema_audit(
        overrides: Mapping[str, int] | None = None,
        live_metrics: Mapping[str, int] | None = None,
    ) -> dict[str, Any]:
        """Audit the 16 canonical R01..R16 presentation drift coordinates (with optional live telemetry) plus R04 failing twin."""
        coords = (
            "R01_missing_source_object", "R02_orphan_presentation", "R03_ambiguous_source_identity",
            "R04_semantic_type_drift", "R05_warrant_drift", "R06_hypothesis_or_domain_drift",
            "R07_base_or_representation_drift", "R08_presentation_multiplicity", "R09_stale_source_hash",
            "R10_missing_inverse_provenance", "R11_unresolved_reader_term", "R12_erased_native_residual",
            "R13_parallel_path_disagreement", "R14_cycle_component", "R15_identity_collision",
            "R16_send_placement_drift",
        )
        live_map = {
            "broken_links": "R01_missing_source_object",
            "orphan_count": "R02_orphan_presentation",
            "prose_hits": "R04_semantic_type_drift",
            "missing_endpoints": "R10_missing_inverse_provenance",
            "glossary_missing": "R11_unresolved_reader_term",
            "unclosed_cycles": "R14_cycle_component",
        }

        def _evaluate(ov: Mapping[str, int] | None, lm: Mapping[str, int] | None = None) -> tuple[int, bool, bool, dict[str, int]]:
            vals = {c: (1 if c == "R08_presentation_multiplicity" else 0) for c in coords}
            if lm is not None:
                for mk, mv in lm.items():
                    if mk in live_map:
                        vals[live_map[mk]] = _exact_int(mv)
            if ov is not None:
                for k, v in ov.items():
                    if k not in vals:
                        raise ValueError(f"Unknown presentation residual coordinate: {k!r}")
                    vals[k] = _exact_int(v)
            z_cnt = sum(1 for k, v in vals.items() if k != "R08_presentation_multiplicity" and v == 0)
            mult_ok = vals["R08_presentation_multiplicity"] > 0
            return z_cnt, mult_ok, (len(coords) == 16 and z_cnt == 15 and mult_ok), vals

        zero_drift_count, mult_excluded, clean_ok, live_vals = _evaluate(overrides, live_metrics)
        _, _, bad_twin_ok, _ = _evaluate({"R04_semantic_type_drift": 1}, None)
        return {
            "total_coordinates": len(coords),
            "zero_fixed_point_count": zero_drift_count,
            "retained_multiplicity_excluded_from_proof": mult_excluded,
            "schema_complete": clean_ok and not bad_twin_ok,
            "failing_twin_rejected": not bad_twin_ok,
            "live_residuals": live_vals,
        }

    @classmethod
    def audit_terminology_tables(
        cls,
        object_types_path: str | Path | None = None,
        transitions_path: str | Path | None = None,
        glossary_path: str | Path | None = None,
    ) -> dict[str, Any]:
        """Validate live TSV tables & graph connectivity if supplied, or built-in canonical transition sample in standalone mode."""
        def _missing_for_transitions(
            rows: Sequence[tuple[str, str, str]],
            declared: frozenset[str] | set[str],
        ) -> list[tuple[str, str, str]]:
            return [(tr_id, src, dst) for tr_id, src, dst in rows if src not in declared or dst not in declared]

        synthetic_bad = (("TR_BAD_SYNTHETIC", "COORDINATE_TIME_CHART", "UNDECLARED_TYPE"),)
        if object_types_path is None and transitions_path is None:
            sample_rows = tuple((tr_id, src, dst) for tr_id, src, dst, _ in cls.CANONICAL_TRANSITION_SAMPLE)
            sample_missing = _missing_for_transitions(sample_rows, cls.CANONICAL_SAMPLE_TYPES)
            sample_forb_ok = all(bool(forb.strip()) for _, _, _, forb in cls.CANONICAL_TRANSITION_SAMPLE)
            bad_missing = _missing_for_transitions(synthetic_bad, cls.CANONICAL_SAMPLE_TYPES)
            return {
                "mode": "standalone_canonical_sample",
                "type_count": len(cls.CANONICAL_SAMPLE_TYPES),
                "transition_count": len(cls.CANONICAL_TRANSITION_SAMPLE),
                "missing_endpoints": sample_missing,
                "all_endpoints_valid": len(sample_missing) == 0 and sample_forb_ok,
                "bad_endpoint_rejected": len(bad_missing) == 1 and bad_missing[0][0] == "TR_BAD_SYNTHETIC",
            }
        if object_types_path is None or transitions_path is None:
            raise ValueError("Provide both object_types_path and transitions_path, or neither for standalone mode")

        ot_path = Path(object_types_path)
        tr_path = Path(transitions_path)
        type_ids: set[str] = set()
        type_rows = 0
        with ot_path.open(encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh, delimiter="\t")
            for row in reader:
                type_rows += 1
                tid = (row.get("type_id") or "").strip()
                if not tid or tid in type_ids or any(not (row.get(col) or "").strip() for col in ("domain", "native_term", "exact_definition", "required_structure", "not_the_same_as", "public_rule")):
                    raise ValueError(f"Invalid OBJECT_TYPES row at {type_rows}: {tid!r}")
                type_ids.add(tid)

        tr_ids: set[str] = set()
        tr_rows = 0
        tr_edges: list[tuple[str, str, str]] = []
        with tr_path.open(encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh, delimiter="\t")
            for row in reader:
                tr_rows += 1
                tr_id = (row.get("transition_id") or "").strip()
                src = (row.get("source_type") or "").strip()
                dst = (row.get("target_type") or "").strip()
                if not tr_id or tr_id in tr_ids or any(not (row.get(c) or "").strip() for c in ("relation", "required_hypotheses", "bridge_sentence", "inverse_reading", "forbidden_without")):
                    raise ValueError(f"Invalid TERMINOLOGY_TRANSITIONS row at {tr_rows}: {tr_id!r}")
                tr_ids.add(tr_id)
                tr_edges.append((tr_id, src, dst))

        missing_endpoints = _missing_for_transitions(tr_edges, type_ids)
        bad_missing = _missing_for_transitions(synthetic_bad, type_ids)

        in_deg: dict[str, int] = {tid: 0 for tid in type_ids}
        out_deg: dict[str, int] = {tid: 0 for tid in type_ids}
        undir_adj: dict[str, set[str]] = {tid: set() for tid in type_ids}
        valid_edge_count = 0
        for _, src, dst in tr_edges:
            if src in type_ids and dst in type_ids:
                valid_edge_count += 1
                out_deg[src] += 1
                in_deg[dst] += 1
                undir_adj[src].add(dst)
                undir_adj[dst].add(src)

        orphan_types = sorted(tid for tid in type_ids if in_deg[tid] == 0 and out_deg[tid] == 0)
        root_types = sorted(tid for tid in type_ids if in_deg[tid] == 0)

        visited: set[str] = set()
        wcc = 0
        for start in sorted(type_ids):
            if start in visited:
                continue
            wcc += 1
            queue: deque[str] = deque([start])
            visited.add(start)
            while queue:
                cur = queue.popleft()
                for nb in undir_adj[cur]:
                    if nb not in visited:
                        visited.add(nb)
                        queue.append(nb)

        cyclomatic_number = valid_edge_count - len(type_ids) + wcc
        non_newtonian_clock_not_root = (
            in_deg.get("COORDINATE_TIME_CHART", 0) >= 1 and in_deg.get("ATOMIC_TICK", 0) >= 1
        )
        glossary_missing_types: list[str] | None = None
        if glossary_path is not None:
            g_text = Path(glossary_path).read_text(encoding="utf-8")
            glossary_missing_types = sorted(tid for tid in type_ids if tid not in g_text)

        out: dict[str, Any] = {
            "mode": "live_tsv",
            "type_count": type_rows,
            "transition_count": tr_rows,
            "missing_endpoints": missing_endpoints,
            "all_endpoints_valid": len(missing_endpoints) == 0,
            "bad_endpoint_rejected": len(bad_missing) == 1 and bad_missing[0][0] == "TR_BAD_SYNTHETIC",
            "orphan_types": orphan_types,
            "orphan_count": len(orphan_types),
            "weakly_connected_components": wcc,
            "cyclomatic_number": cyclomatic_number,
            "root_types": root_types,
            "non_newtonian_clock_not_root": non_newtonian_clock_not_root,
        }
        if glossary_missing_types is not None:
            out["glossary_missing_types"] = glossary_missing_types
        return out
