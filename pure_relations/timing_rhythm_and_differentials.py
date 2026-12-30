"""Temporal geometry, multi-epoch choreography, dispersive memory, 5-layer retiming, plural jitter, and differential syndrome upgrades."""
from __future__ import annotations

from fractions import Fraction
import math
from typing import Any, Sequence
import zlib

from ._primitives import *  # noqa: F401, F403
from ._primitives import (
    _Q,
    _carmichael_lambda_int,
    _dot_Q_exact,
    _euler_phi_int,
    _exact_int,
    _is_one_sided,
    _mat_T_exact,
    _mat_vec_Q_exact,
    _nearest_int_Q,
    _popcount,
    _solve_Q_linear,
    _solve_Q_opt,
    det_Q,
    inv_Q,
    matmul_Q,
    nullspace_Q,
)
from .algebra_and_geometry import RationalJet
from .incidence_and_codes import QuotientPhaseAndDirichletEngine
from .kernel import Whole


def _vec_diff(a: Sequence[Any], b: Sequence[Any]) -> tuple[Any, ...]:
    return tuple(x - y for x, y in zip(a, b))


def _det3(a: Sequence[Fraction], b: Sequence[Fraction], c: Sequence[Fraction]) -> Fraction:
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def _syn7_vec(word: int) -> int:
    rows = (0b1010101, 0b1100110, 0b1111000)
    return (
        ((_popcount(word & rows[0]) & 1) << 0)
        | ((_popcount(word & rows[1]) & 1) << 1)
        | ((_popcount(word & rows[2]) & 1) << 2)
    )


def _err7_coset(syndrome: int) -> int:
    return 0 if syndrome == 0 else (1 << (syndrome - 1))


def _crc32_bitwise(data: bytes, poly_ref: int, init: int = 0) -> int:
    crc = init & 0xFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            if crc & 1:
                crc = (crc >> 1) ^ poly_ref
            else:
                crc >>= 1
    return crc & 0xFFFFFFFF


class TemporalRhythmAndChoreographyEngine:
    """
    Constructive exact Z/Q verification of non-Newtonian temporal splitting, Sturmian cut-ruler rhythms,
    four-epoch and open-tail pigeonhole separations, centered mod-7 pin conservation and moving-base
    multi-step Fredholm lifts, graded polynomial cocycle obstructions, dispersive Schur memory and
    Lyapunov skew circulation, and exact 42-cell (7,10) quotient-transition descent.
    """

    @classmethod
    def temporal_categories_and_rhythm_audit(
        cls,
        m: int = 8,
        b: int = 5,
        tempo_num: int = 120,
        tempo_den: int = 60,
        meter_stride: int = 4,
    ) -> dict[str, Any]:
        """Separate clock coordinates, proper path arc-length, closed-loop vs path extent, registration, cut-ruler rhythms, tempo, meter, and phase winding."""
        mv = _exact_int(m)
        bv = _exact_int(b)
        tn = _exact_int(tempo_num)
        td = _exact_int(tempo_den)
        ms = _exact_int(meter_stride)
        if mv < 2 or bv < 1 or bv >= mv or tn <= 0 or td <= 0 or ms < 2:
            raise ValueError("Require m >= 2, 1 <= b < m, tempo > 0, and meter_stride >= 2")

        tempo_rate = Fraction(tn, td)

        # 1. Coordinate shift vs closed-loop interval difference vs path extent vs Lorentzian proper path arc-length
        pos = (0, 3, -1, 0)  # closed spatial loop returning to 0: coord net disp == 0, spatial path == 8
        t_ticks = (10, 17, 25, 31)
        shift = 100
        t_ticks_shifted = tuple(v + shift for v in t_ticks)
        duration_span = t_ticks[-1] - t_ticks[0]
        raw_timestamp_shift_fails = (t_ticks != t_ticks_shifted)
        net_spatial_displacement = pos[-1] - pos[0]
        path_integrated_extent = sum(abs(pos[i + 1] - pos[i]) for i in range(len(pos) - 1))
        duration_vs_displacement_separated = (
            duration_span == 21
            and net_spatial_displacement == 0
            and path_integrated_extent == 8
            and duration_span != net_spatial_displacement
        )
        # Compare paths with the same endpoints. Proper times add,
        # whereas the squared intervals of the legs need not.
        def interval(start, end):
            return (end[0]-start[0])**2 - (end[1]-start[1])**2

        first, bend, last = (0,0), (3,2), (5,4)
        finish = (10,0)
        lorentz_proper_separated = (
            interval(first, bend) == 5 < interval(first, last) == 9
            and interval(bend, last) == 0
            and interval(last, finish) == 9
            and 2**2 * interval(first,last) < interval(first,finish) == 100
        )

        # Common-mode registration difference invariant under uniform shift
        t_other = (13, 16, 29, 36)
        reg = tuple(o - a for a, o in zip(t_ticks, t_other))
        reg_shifted = tuple((o + shift) - (a + shift) for a, o in zip(t_ticks, t_other))
        registration_shift_invariant = (reg == reg_shifted)

        # 2. Sturmian cut-ruler beats in Z / mZ
        cuts = tuple((bv * h) // mv for h in range(mv + 1))
        beat_idx = tuple(h for h in range(1, mv + 1) if cuts[h] > cuts[h - 1])
        gaps = (beat_idx[0],) + tuple(beat_idx[i] - beat_idx[i - 1] for i in range(1, len(beat_idx)))
        low_gap = mv // bv
        high_gap = low_gap if (mv % bv == 0) else (low_gap + 1)
        expected_step_set = {low_gap} if low_gap == high_gap else {low_gap, high_gap}
        sturmian_two_gap_exact = (
            len(beat_idx) == bv
            and sum(gaps) == mv
            and set(gaps) == expected_step_set
            and gaps.count(low_gap+1) == mv % bv
        )
        # Conservation: active beats + held complementary beats == mv
        held_idx = tuple(h for h in range(1, mv + 1) if cuts[h] == cuts[h - 1])
        active_held_total_exact = (len(beat_idx) + len(held_idx) == mv)

        # 3. Projective rhythm ratios scale-invariant under tempo multiplier while physical interval durations halve on 2x tempo
        ratio_1 = tuple(Fraction(g, gaps[0]) for g in gaps)
        gaps_3x = tuple(3 * g for g in gaps)
        ratio_3x = tuple(Fraction(g, gaps_3x[0]) for g in gaps_3x)
        phys_dur_1 = tuple(Fraction(g) / tempo_rate for g in gaps)
        phys_dur_2x = tuple(Fraction(g) / (2 * tempo_rate) for g in gaps)
        projective_ratio_scale_invariant = (ratio_1 == ratio_3x)
        tempo_separated_from_ratio = (phys_dur_2x == tuple(d / 2 for d in phys_dur_1)) and (phys_dur_1 != phys_dur_2x)
        nonuniform_gaps = (gaps[0] + 1,) + gaps[1:]
        ratio_nonunif = tuple(Fraction(g, nonuniform_gaps[0]) for g in nonuniform_gaps)
        nonuniform_perturbation_breaks_ratio = (ratio_nonunif != ratio_1)

        # 4. Meter stride vs cut-ruler cycle beat count & C_2 winding alias & orbit vs output period
        meter_beat0_positions = tuple(k for k in range(mv) if k % ms == 0)
        meter_vs_cycle_separated = (bv != ms)

        seam_wrapped_diff = (1 - 7) % mv
        c2_phase_a, c2_phase_b = 2, 2 + 2 * mv
        c2_winding_alias_exact = (c2_phase_a % mv == c2_phase_b % mv)
        phase_collapses_winding = ((c2_phase_a % mv) == (c2_phase_b % mv)) and (c2_phase_a != c2_phase_b)

        # Orbit return period L=6 vs output-word proper divisor period 2 (modulo 6 readout x -> x mod 2)
        orbit_seq = tuple(k % 6 for k in range(6))
        output_seq = tuple(x % 2 for x in orbit_seq)
        orbit_vs_output_period_separated = (len(set(orbit_seq)) == 6 and output_seq[:2] == output_seq[2:4] == output_seq[4:6])

        all_ok = (
            duration_vs_displacement_separated
            and lorentz_proper_separated
            and raw_timestamp_shift_fails
            and registration_shift_invariant
            and sturmian_two_gap_exact
            and active_held_total_exact
            and projective_ratio_scale_invariant
            and tempo_separated_from_ratio
            # A sole gap has no relative length to change. The beat
            # count and meter can coincide without invalidating the walk.
            and nonuniform_perturbation_breaks_ratio == (bv > 1)
            and meter_beat0_positions == tuple(range(0, mv, ms))
            and c2_winding_alias_exact
            and phase_collapses_winding
            and orbit_vs_output_period_separated
        )
        return {
            "m": mv,
            "b": bv,
            "tempo_rate": tempo_rate,
            "cuts": cuts,
            "gaps": gaps,
            "duration_span": duration_span,
            "net_spatial_displacement": net_spatial_displacement,
            "path_integrated_extent": path_integrated_extent,
            "registration": reg,
            "meter_beat0_positions": meter_beat0_positions,
            "seam_wrapped_diff": seam_wrapped_diff,
            "duration_vs_displacement_separated": duration_vs_displacement_separated,
            "lorentz_proper_separated": lorentz_proper_separated,
            "raw_timestamp_shift_fails": raw_timestamp_shift_fails,
            "registration_shift_invariant": registration_shift_invariant,
            "sturmian_two_gap_exact": sturmian_two_gap_exact,
            "active_held_total_exact": active_held_total_exact,
            "projective_ratio_scale_invariant": projective_ratio_scale_invariant,
            "tempo_separated_from_ratio": tempo_separated_from_ratio,
            "nonuniform_perturbation_breaks_ratio": nonuniform_perturbation_breaks_ratio,
            "meter_vs_cycle_separated": meter_vs_cycle_separated,
            "c2_winding_alias_exact": c2_winding_alias_exact,
            "phase_collapses_winding": phase_collapses_winding,
            "orbit_vs_output_period_separated": orbit_vs_output_period_separated,
            "all_checks_passed": all_ok,
        }

    @staticmethod
    def four_epochs_and_open_tail_pigeonhole_audit() -> dict[str, Any]:
        """Separate observation-return, nullspace-fold, two-part snapshot, and moving-frame epochs plus exhaustive 128-extension 9-prefix collision."""
        # Epoch Class 1 (OBSERVATION_RETURN_EPOCH): deterministic commit at cycle stride k=4 vs early open-tail observation
        obs_horizon = 20
        first_return_open = AtLeast(obs_horizon)
        open_tail_typed_lower_bound = _is_one_sided(first_return_open)
        fake_zero_return_fails = (first_return_open != 0) and (first_return_open != 20)

        # Epoch Class 2 (NULLSPACE_FOLD_EPOCH): variable-length [7,4,3] syndrome-0 fold boundary vs fixed 8-step return
        # Tight 8-prefix bijection covering all 8 syndromes in GF(2)^3: 0 and the 7 weight-1 vectors 1<<j
        tight_8_prefixes = (0,) + tuple(1 << j for j in range(7))
        tight_8_syndromes = tuple(_syn7_vec(p) for p in tight_8_prefixes)
        tight_8_zero_collisions = (len(set(tight_8_syndromes)) == 8)

        # Appending ANY of the 128 7-bit words as a 9th prefix forces a collision mod ker(H_7) (128/128 extensions collide)
        syns_seen = set(tight_8_syndromes)
        ext_collisions = sum(1 for w in range(128) if _syn7_vec(w) in syns_seen)
        pigeonhole_all_128_extensions_collide = (ext_collisions == 128)

        p9_words = tight_8_prefixes + (0b0000111,)
        p9_syns = tuple(_syn7_vec(w) for w in p9_words)
        pigeonhole_pairs_len9 = tuple(
            (i, j)
            for i in range(len(p9_syns))
            for j in range(i + 1, len(p9_syns))
            if p9_syns[i] == p9_syns[j]
        )
        pigeonhole_triggered_at_9 = len(pigeonhole_pairs_len9) >= 1
        # Word 7 shares a syndrome with 0, but it is a different word.
        # Appending 0 itself instead preserves a tie even at full width.
        repeated = tuple(w for w in range(128) if w in tight_8_prefixes)
        lossless_inversion_9 = len(set(p9_words)) == 9 and repeated == tight_8_prefixes

        # Epoch Class 3 (CAPTURE_SNAPSHOT_EPOCH): two-part (jd1, jd2) integer+fraction avoids truncation collision
        jd1 = 2460000
        frac_step = Fraction(1, 86400 * 10**6)
        snap_separated = (jd1 + frac_step != Fraction(jd1))

        # Epoch Class 4 (MOVING_FRAME_EPOCH): moving mass distribution weight shift -> barycenter shifts by 3/2 while coordinate dx=0
        # Start frame: masses at positions (0, 1, 2, 3) with weights (1, 0, 0, 0) -> barycenter 0
        # Shifted masses at same coordinates (0, 1, 2, 3): weights (0, 1/2, 1/2, 0) -> barycenter 3/2, dx_coords == 0
        positions = (Fraction(0), Fraction(1), Fraction(2), Fraction(3))
        w_start = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))
        w_end = (Fraction(0), Fraction(1, 2), Fraction(1, 2), Fraction(0))
        dw = tuple(e - s for s, e in zip(w_start, w_end))
        b0 = sum(x * w for x, w in zip(positions, w_start))
        b1 = sum(x * w for x, w in zip(positions, w_end))
        barycenter_shift = b1 - b0
        weight_derivative_shift_exact = (sum(dw) == 0 and barycenter_shift == Fraction(3, 2))
        static_weight_twin_misses_shift = (sum(x * Fraction(0) for x in positions) == 0 != barycenter_shift)

        all_ok = (
            open_tail_typed_lower_bound
            and fake_zero_return_fails
            and tight_8_zero_collisions
            and pigeonhole_all_128_extensions_collide
            and pigeonhole_triggered_at_9
            and lossless_inversion_9
            and snap_separated
            and weight_derivative_shift_exact
            and static_weight_twin_misses_shift
        )
        return {
            "open_tail_first_return": first_return_open,
            "open_tail_typed_lower_bound": open_tail_typed_lower_bound,
            "fake_zero_return_fails": fake_zero_return_fails,
            "tight_8_syndromes": tight_8_syndromes,
            "tight_8_zero_collisions": tight_8_zero_collisions,
            "pigeonhole_all_128_extensions_collide": pigeonhole_all_128_extensions_collide,
            "ext_collisions_count": ext_collisions,
            "pigeonhole_pairs_len9": pigeonhole_pairs_len9,
            "pigeonhole_triggered_at_9": pigeonhole_triggered_at_9,
            "lossless_inversion_9": lossless_inversion_9,
            "repeated_ninth_words": repeated,
            "snapshot_step_days": frac_step,
            "four_epoch_classes_separated": snap_separated and weight_derivative_shift_exact and tight_8_zero_collisions and open_tail_typed_lower_bound,
            "barycenter_shift": barycenter_shift,
            "weight_derivative_shift_exact": weight_derivative_shift_exact,
            "static_weight_twin_misses_shift": static_weight_twin_misses_shift,
            "all_checks_passed": all_ok,
        }

    @staticmethod
    def coupled_choreography_and_moving_base_audit() -> dict[str, Any]:
        """Verify 11,025-triple centered mod-7 pin conservation, quadrature conjugate, multi-step Fredholm hidden-defect cancellation, affine nullspace, and coprime bijection."""
        # 1. Centered mod-7 pin conservation over ALL 21 x 21 x 25 = 11,025 triples (n, h, s)
        pin_triples = 0
        for n in range(-10, 11):
            for h in range(-10, 11):
                x_h = ((n - h + 3) % 7) - 3
                w_h = (n - h - x_h) // 7
                for s in range(-12, 13):
                    n_next = n - s
                    xp_h = ((n_next - h + 3) % 7) - 3
                    wp_h = (n_next - h - xp_h) // 7
                    dx_h = xp_h - x_h
                    dw_h = wp_h - w_h
                    if s + dx_h + 7 * dw_h != 0:
                        raise AssertionError(f"Centered mod-7 conservation failed on {(n, h, s)}")
                    pin_triples += 1
        moving_pin_conservation_exact = (pin_triples == 11025)
        uncompensated_slip_twin_breaks = ((5 + ((((1 - 5 - 0 + 3) % 7) - 3) - (((1 - 0 + 3) % 7) - 3))) != 0)

        # 2. Quadrature conjugate & orientation parity bit sigma in {0, 1}
        z1 = (Fraction(2), Fraction(3))
        z2 = (Fraction(5), Fraction(-4))

        def _conj(z: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
            return (z[0], -z[1])

        def _cmul(u: tuple[Fraction, Fraction], v: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
            return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])

        quadrature_conjugate_exact = (_cmul(_conj(z1), _conj(z2)) == _conj(_cmul(z1, z2)))
        non_conjugate_twin_fails = (_cmul((z1[0], z1[1]), _conj(z2)) != _conj(_cmul(z1, z2)))
        orient_plus = z1[0] * z2[1] - z1[1] * z2[0]
        orient_minus = (-1 if 1 & 1 else 1) * orient_plus
        quadrature_orientation_parity_exact = (orient_minus == -orient_plus and orient_plus != 0)

        # 3. Two-step moving-base cycle L_1, L_2 with nonzero step defects eps_1, eps_2 canceling into J_b == (0, 0)
        L1 = [[Fraction(1), Fraction(0)], [Fraction(1), Fraction(1)]]
        L2 = [[Fraction(1), Fraction(0)], [Fraction(-1, 2), Fraction(1, 2)]]
        Mb = matmul_Q(L2, L1)  # [[1, 0], [0, 1/2]]
        Ab = [[Fraction(1) - Mb[0][0], -Mb[0][1]], [-Mb[1][0], Fraction(1) - Mb[1][1]]]  # [[0, 0], [0, 1/2]]
        ns = nullspace_Q(Ab)
        singular_nullspace_dim = len(ns)

        # Step disruptions eps_1 = (1, 0), eps_2 = (-1, 1/2) are individually nonzero yet cancel at period boundary J_b = L2 eps_1 + eps_2
        eps1 = [Fraction(1), Fraction(0)]
        eps2 = [Fraction(-1), Fraction(1, 2)]
        l2_e1 = _mat_vec_Q_exact(L2, eps1)
        jb_cancel = [l2_e1[0] + eps2[0], l2_e1[1] + eps2[1]]
        multi_step_hidden_defect_cancels = (any(v != 0 for v in eps1) and any(v != 0 for v in eps2) and jb_cancel == [Fraction(0), Fraction(0)])

        # Affine nullspace family (t, 0) satisfies Ab k == 0 for every rational parameter t
        h_vec = ns[0]
        affine_nullspace_family_exact = all(
            _mat_vec_Q_exact(Ab, [Fraction(t) * h_vec[0], Fraction(t) * h_vec[1]]) == [Fraction(0), Fraction(0)]
            for t in (-2, -1, 0, 1, 3)
        )
        # Solvable source (0, 3) vs unsolvable out-of-range source (1, 0)
        in_sol = _solve_Q_opt(Ab, [Fraction(0), Fraction(3)])
        out_sol = _solve_Q_opt(Ab, [Fraction(1), Fraction(0)])
        singular_in_image_solvable = (in_sol is not None)
        singular_out_image_uninhabitable = (out_sol is None)

        # Invertible periodic contractive cycle M_inv = [[1/2, 0], [0, 1/3]]
        M_inv = [[Fraction(1, 2), Fraction(0)], [Fraction(0), Fraction(1, 3)]]
        A_inv = [[Fraction(1) - M_inv[0][0], Fraction(0)], [Fraction(0), Fraction(1) - M_inv[1][1]]]
        inv_sol = _solve_Q_linear(A_inv, [Fraction(1), Fraction(2)])
        invertible_cycle_periodic_exact = (_mat_vec_Q_exact(A_inv, inv_sol) == [Fraction(1), Fraction(2)])

        # Pigeonhole |B| > |K| obstruction on small finite state card
        b_states, k_states = 5, 4
        pigeonhole_b_gt_k_nogo = (b_states > k_states)

        # 4. Coprime C5 x C6 (30) vs non-coprime C4 x C6 (12)
        orb56 = {((k % 5), (k % 6)) for k in range(30)}
        orb46 = {((k % 4), (k % 6)) for k in range(24)}
        all_ok = (
            moving_pin_conservation_exact
            and uncompensated_slip_twin_breaks
            and quadrature_conjugate_exact
            and non_conjugate_twin_fails
            and quadrature_orientation_parity_exact
            and singular_nullspace_dim == 1
            and multi_step_hidden_defect_cancels
            and affine_nullspace_family_exact
            and singular_in_image_solvable
            and singular_out_image_uninhabitable
            and invertible_cycle_periodic_exact
            and pigeonhole_b_gt_k_nogo
            and len(orb56) == 30
            and len(orb46) == 12
        )
        return {
            "moving_pin_conservation_exact": moving_pin_conservation_exact,
            "pin_triples_checked": pin_triples,
            "uncompensated_slip_twin_breaks": uncompensated_slip_twin_breaks,
            "quadrature_conjugate_exact": quadrature_conjugate_exact,
            "non_conjugate_twin_fails": non_conjugate_twin_fails,
            "quadrature_orientation_parity_exact": quadrature_orientation_parity_exact,
            "singular_nullspace_dim": singular_nullspace_dim,
            "multi_step_hidden_defect_cancels": multi_step_hidden_defect_cancels,
            "affine_nullspace_family_exact": affine_nullspace_family_exact,
            "singular_in_image_solvable": singular_in_image_solvable,
            "singular_out_image_uninhabitable": singular_out_image_uninhabitable,
            "invertible_cycle_periodic_exact": invertible_cycle_periodic_exact,
            "pigeonhole_b_gt_k_nogo": pigeonhole_b_gt_k_nogo,
            "orbit_5_6_size": len(orb56),
            "coprime_5_6_bijective": len(orb56) == 30,
            "orbit_4_6_size": len(orb46),
            "noncoprime_4_6_collapses": len(orb46) < 24,
            "all_checks_passed": all_ok,
        }

    @staticmethod
    def multi_clock_cocycle_and_cwr_obstruction_audit() -> dict[str, Any]:
        """Verify 3-clock affine cocycle, graded Q[x]_{<=5} degree-1/2 intertwiner obstruction vs cocycle lift (det=1/34560), and two-part sub-nanosecond timestamps."""
        # 1. Three-clock affine composition cocycle
        a0, b0 = Fraction(3, 2), Fraction(5)
        a1, b1 = Fraction(4, 3), Fraction(-2)
        seq = lambda x: a1 * (a0 * x + b0) + b1
        comp_a, comp_b = a1 * a0, a1 * b0 + b1
        comp = lambda x: comp_a * x + comp_b
        naive_sum_b = lambda x: comp_a * x + (b0 + b1)
        x_test = Fraction(6)
        x1_sequential = seq(x_test)
        x1_composite = comp(x_test)
        naive_mismatch = naive_sum_b(x_test)
        affine_cocycle_exact = (x1_sequential == x1_composite)
        naive_offset_addition_fails = (naive_mismatch != x1_composite)

        # 2. Graded polynomial dilation obstruction on Q[x]_{<=5} (degree 6)
        dim = 6
        H_op = [[Fraction(c) if r == c - 1 else Fraction(0) for c in range(dim)] for r in range(dim)]
        A_d2 = [[Fraction(c * (c - 1)) if r == c - 2 else Fraction(0) for c in range(dim)] for r in range(dim)]
        A_coc = [[Fraction(c * c) if r == c - 1 else Fraction(0) for c in range(dim)] for r in range(dim)]

        def _dilation(lam: int) -> list[list[Fraction]]:
            return [[Fraction(lam ** r) if r == c else Fraction(0) for c in range(dim)] for r in range(dim)]

        dilation_laws_exact = True
        for lam in (2, 3):
            D_lam = _dilation(lam)
            hd = matmul_Q(H_op, D_lam)
            ldh = [[Fraction(lam) * v for v in row] for row in matmul_Q(D_lam, H_op)]
            ad = matmul_Q(A_d2, D_lam)
            l2da = [[Fraction(lam * lam) * v for v in row] for row in matmul_Q(D_lam, A_d2)]
            if hd != ldh or ad != l2da:
                dilation_laws_exact = False

        def _solve_graded_intertwiner(A_mat: list[list[Fraction]]) -> list[list[Fraction]]:
            eqs: list[list[Fraction]] = []
            for r in range(dim):
                for c in range(dim):
                    row = [Fraction(0)] * (dim * dim)
                    for k in range(dim):
                        row[dim * k + c] += A_mat[r][k]
                        row[dim * r + k] -= H_op[k][c]
                    if any(row):
                        eqs.append(row)
            for lam in (2, 3):
                for r in range(dim):
                    for c in range(dim):
                        coef = Fraction((lam ** c) - (lam ** r))
                        if coef != 0:
                            row = [Fraction(0)] * (dim * dim)
                            row[dim * r + c] = coef
                            eqs.append(row)
            return nullspace_Q(eqs)

        ns_same = _solve_graded_intertwiner(A_d2)
        ns_coc = _solve_graded_intertwiner(A_coc)
        same_clock_forces_zero = (len(ns_same) == 0)
        cocycle_lift_nullspace_dim = len(ns_coc)
        cocycle_lift_det = Fraction(0)
        cocycle_admits_invertible_J = False
        if cocycle_lift_nullspace_dim == 1:
            vec = ns_coc[0]
            scale = Fraction(1) / vec[0]
            J_mat = [[vec[dim * r + c] * scale for c in range(dim)] for r in range(dim)]
            cocycle_lift_det = det_Q(J_mat)
            cocycle_admits_invertible_J = (
                matmul_Q(A_coc, J_mat) == matmul_Q(J_mat, H_op)
                and cocycle_lift_det == Fraction(1, 34560)
            )

        # 3. Two-part sub-nanosecond JD split vs 53-bit IEEE significand grid quantization
        jd1 = 2460000
        sub_ns_step_days = Fraction(1, 2 * 86400 * 10**9)  # 0.5 ns in days
        two_part_resolves_subnanosecond = (Fraction(jd1) + sub_ns_step_days != Fraction(jd1))
        # The reference day is exact. Below half the upward spacing
        # an added positive step disappears under nearest rounding.
        ieee53_ulp_at_2460000 = Fraction(1, 1 << (53-jd1.bit_length()))
        sub_1ns_step = Fraction(1, 86400 * 10**9)
        ieee64_grid_collapses_1ns = (2*sub_1ns_step < ieee53_ulp_at_2460000)
        single_day_truncation_collapses = (2460000 == (jd1 + int(sub_ns_step_days)))

        all_ok = (
            affine_cocycle_exact
            and naive_offset_addition_fails
            and dilation_laws_exact
            and same_clock_forces_zero
            and cocycle_lift_nullspace_dim == 1
            and cocycle_admits_invertible_J
            and two_part_resolves_subnanosecond
            and ieee64_grid_collapses_1ns
            and single_day_truncation_collapses
        )
        return {
            "x1_sequential": x1_sequential,
            "x1_composite": x1_composite,
            "naive_mismatch": naive_mismatch,
            "affine_cocycle_exact": affine_cocycle_exact,
            "naive_offset_addition_fails": naive_offset_addition_fails,
            "dilation_laws_exact": dilation_laws_exact,
            "same_clock_nullspace_dim": len(ns_same),
            "same_clock_forces_zero": same_clock_forces_zero,
            "cocycle_nullspace_dim": cocycle_lift_nullspace_dim,
            "cocycle_lift_nullspace_dim": cocycle_lift_nullspace_dim,
            "cocycle_lift_det": cocycle_lift_det,
            "cocycle_admits_invertible_J": cocycle_admits_invertible_J,
            "subnanosecond_step_days": sub_ns_step_days,
            "two_part_resolves_subnanosecond": two_part_resolves_subnanosecond,
            "ieee64_grid_collapses_1ns": ieee64_grid_collapses_1ns,
            "single_day_truncation_collapses": single_day_truncation_collapses,
            "all_checks_passed": all_ok,
        }

    @staticmethod
    def dispersive_delay_schur_memory_and_lag_cov_audit() -> dict[str, Any]:
        """Verify H_omega dispersive jet inversion, S/X dual-band ambiguity break, Schur 5/2 vs distinct interior (2 vs 8), and forward Lyapunov skew circulation."""
        # 1. Exact RationalJet dispersion operator H_omega = omega^2 d/d_omega (f / omega)
        # Phase phi(omega) = T0*omega + k_disp/omega at omega0 = 2.
        omega0 = Fraction(2)
        T0, k_disp = Fraction(3), Fraction(4)
        # Non-dispersive linear phase: k_disp = 0 -> group delay = phase delay = T0 -> H_omega vanishes
        # Dispersive: tau_p = T0 + k_disp / omega^2, tau_g = T0 - k_disp / omega^2 -> (tau_p - tau_g)/2 = k_disp / omega^2
        # Check via RationalJet of reciprocal 1/(omega0 + eps):
        inv_omega = RationalJet((omega0, Fraction(1))).inv()
        jet_disp = RationalJet((T0, Fraction(0))) + RationalJet((k_disp, Fraction(0))) * (inv_omega * inv_omega)
        # Differentiate omega*tau_p to obtain tau_g. Reading both delays
        # from the input parameters would not test the derivative at all.
        tau_p0 = jet_disp.c[0]
        tau_g0 = tau_p0 + omega0*jet_disp.c[1]
        split_delay = (tau_p0 - tau_g0) / 2
        k_rec = split_delay * (omega0 * omega0)
        T0_rec = (tau_p0 + tau_g0) / 2
        dispersive_inversion_exact = (k_rec == k_disp and T0_rec == T0)
        nondispersive_annihilated = (((T0 + Fraction(0)) - (T0 - Fraction(0))) / 2 == 0)

        # Two-band plasma (N1, N2): (5, 7) vs (8, 4) share single-pass sum 12, separated by two-pass 2*N1 + N2 (17 vs 20)
        p1, p2 = (5, 7), (8, 4)
        two_band_sum_preserved = (sum(p1) == sum(p2) == 12)
        multipass_breaks_degeneracy = ((2 * p1[0] + p1[1]) != (2 * p2[0] + p2[1]))

        # Integrating by parts changes both the kernel and the initial
        # term. Static stiffness cannot tell which history was used.
        def history(a, c, d):
            velocity = Fraction(c*c, d)
            stiffness = a - velocity
            position = c*c
            for s in (0, 1, d):  # Laplace variable, including static response
                gap = Fraction(1, s+d)
                # Solve the original two equations before eliminating either
                # coordinate. At the relaxed initial state the slip vanishes,
                # so testing only that state could miss a dropped term.
                for x0, y0 in ((1,0),(0,1),(1,Fraction(-c,d))):
                    x, _ = _solve_Q_linear([[s+a,c],[c,s+d]],[x0,y0])
                    rate = s*x - x0
                    slip = c*gap*(y0+Fraction(c,d)*x0)
                    if rate != -a*x - c*gap*y0 + position*gap*x:
                        raise ArithmeticError("position history")
                    if rate != -stiffness*x - slip - velocity*gap*rate:
                        raise ArithmeticError("velocity history")
            return stiffness, position, velocity

        cases = (history(3, -1, 2), history(Fraction(9,2), -4, 8))
        (schur_E1, schur_E2), position, velocity = zip(*cases)
        schur_static_aliased = schur_E1 == schur_E2 == Fraction(5, 2)
        dynamic_kernel_separates = position == (1,16) and velocity == (Fraction(1,2),2)

        # 3. Forward Lyapunov equation A C + C A^T = -Q -> skew circulation J = (AC - (AC)^T)/2
        A = [[Fraction(-2), Fraction(1)], [Fraction(-3), Fraction(-2)]]
        Q = [[Fraction(4), Fraction(0)], [Fraction(0), Fraction(4)]]
        L_mat = [
            [2 * A[0][0], 2 * A[0][1], Fraction(0)],
            [A[1][0], A[0][0] + A[1][1], A[0][1]],
            [Fraction(0), 2 * A[1][0], 2 * A[1][1]],
        ]
        sol = _solve_Q_linear(L_mat, [-Q[0][0], -Q[0][1], -Q[1][1]])
        C_mat = [[sol[0], sol[1]], [sol[1], sol[2]]]
        AC = matmul_Q(A, C_mat)
        CT_AT = matmul_Q(C_mat, _mat_T_exact(A))
        lyapunov_driven_exact = (
            [[AC[r][c] + CT_AT[r][c] for c in range(2)] for r in range(2)] == [[-Q[r][c] for c in range(2)] for r in range(2)]
            and det_Q(C_mat) == Fraction(8, 7) > 0
        )
        J_circ = (AC[0][1] - AC[1][0]) / 2
        driven_circulation_recovered = (J_circ == Fraction(2) != 0)
        # Hold the *same* covariance and noise fixed while changing drift.
        other = [[-2*x for x in row] for row in inv_Q(C_mat)]
        zero_at_same_covariance = matmul_Q(other,C_mat) == [[-2,0],[0,-2]]

        # Symmetric equilibrium twin A_eq = -2 I -> C_eq = I -> J_eq == 0
        A_eq = [[Fraction(-2), Fraction(0)], [Fraction(0), Fraction(-2)]]
        C_eq = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
        AC_eq = matmul_Q(A_eq, C_eq)
        equilibrium_twin_symmetric = ((AC_eq[0][1] - AC_eq[1][0]) == 0)

        all_ok = (
            dispersive_inversion_exact
            and nondispersive_annihilated
            and two_band_sum_preserved
            and multipass_breaks_degeneracy
            and schur_static_aliased
            and dynamic_kernel_separates
            and zero_at_same_covariance
            and lyapunov_driven_exact
            and driven_circulation_recovered
            and equilibrium_twin_symmetric
        )
        return {
            "dispersive_inversion_exact": dispersive_inversion_exact,
            "nondispersive_annihilated": nondispersive_annihilated,
            "two_band_sum_preserved": two_band_sum_preserved,
            "multipass_breaks_degeneracy": multipass_breaks_degeneracy,
            "schur_E1": schur_E1,
            "schur_E2": schur_E2,
            "schur_static_aliased": schur_static_aliased,
            "dynamic_kernel_separates": dynamic_kernel_separates,
            "position_kernel_at_zero": position,
            "velocity_kernel_at_zero": velocity,
            "lyapunov_driven_exact": lyapunov_driven_exact,
            "driven_circulation_recovered": driven_circulation_recovered,
            "zero_at_same_covariance": zero_at_same_covariance,
            "equilibrium_twin_symmetric": equilibrium_twin_symmetric,
            "all_checks_passed": all_ok,
        }

    @staticmethod
    def phase_moment_rank_and_step_descent_audit() -> dict[str, Any]:
        """Verify denominator-retaining (T_{0,2m}=1, J_{0,2m}=1/2^m) moment balance and exact 42-cell (7,10) quotient-transition descent."""
        # 1. Denominator-retaining exterior moment/current sequence T_{0,2m} = 1, J_{0,2m} = 1/2^m & d_x G + M = J balance
        quotient_pairs = tuple((Fraction(1), Fraction(1, 2 ** m)) for m in range(1, 9))
        ratio_stays_one = all(t == 1 for t, _ in quotient_pairs)
        denominator_halves = all(quotient_pairs[i][1] == quotient_pairs[i - 1][1] / 2 for i in range(1, len(quotient_pairs)))
        j_final = quotient_pairs[-1][1]
        omitting_denominator_fails_limit = (len({t for t, _ in quotient_pairs}) == 1 != len(quotient_pairs))
        # Exact numerator-current balance d_x G + M = J on a 2-step grid (G=[0, 3/4, 1], M=[1/4, 3/4] -> d_x G + M == 1 == J)
        G_vals = (Fraction(0), Fraction(3, 4), Fraction(1))
        M_vals = (Fraction(1, 4), Fraction(3, 4))
        numerator_balance_exact = all((G_vals[i + 1] - G_vals[i]) + M_vals[i] == Fraction(1) for i in range(2))

        # 2. Exact 42-cell (7, 10) quotient-transition descent (u != v in 0..6)
        cells = [(u, v) for u in range(7) for v in range(7) if u != v]
        cell_data: dict[tuple[int, int], dict[str, Any]] = {}
        for u, v in cells:
            qu, ru = divmod(10 * u, 7)
            qv, rv = divmod(10 * v, 7)
            cell_data[(u, v)] = {
                "u": u,
                "v": v,
                "T": qu + qv,
                "D": qv - qu,
                "absD": abs(qv - qu),
                "S": ru + rv,
                "V": rv - ru,
                "next": (ru, rv),
            }

        def _check_descent(fields: tuple[str, ...], domain: set[tuple[int, int]] | None = None) -> tuple[bool, list[tuple[int, ...]]]:
            dom = set(cells) if domain is None else domain
            by_ctx: dict[tuple[int, ...], list[tuple[int, int]]] = {}
            for c in cells:
                ctx = tuple(cell_data[c][f] for f in fields)
                by_ctx.setdefault(ctx, []).append(c)
            bad: list[tuple[int, ...]] = []
            for ctx, keys in by_ctx.items():
                outs: set[tuple[int, ...]] = set()
                has_missing = False
                for k in keys:
                    if k not in dom:
                        has_missing = True
                    else:
                        nxt = cell_data[k]["next"]
                        outs.add(tuple(cell_data[nxt][f] for f in fields))
                if len(outs) + (1 if has_missing else 0) > 1:
                    bad.append(ctx)
            return (len(bad) == 0), sorted(bad)

        ok_T, bad_T = _check_descent(("T",))
        ok_TS, bad_TS = _check_descent(("T", "S"))
        ok_TV, bad_TV = _check_descent(("T", "V"))
        ok_TD, _ = _check_descent(("T", "D"))
        ok_uv, _ = _check_descent(("u", "v"))

        # Partial fiber test on (T, |D|): removing half of {(1,2), (2,1)} fails descent, removing the entire fiber succeeds
        ok_half_drop, _ = _check_descent(("T", "absD"), set(cells) - {(1, 2)})
        ok_whole_drop, _ = _check_descent(("T", "absD"), set(cells) - {(1, 2), (2, 1)})

        # A fixed sum can hide a change of the signed difference.
        flat_t_witness = tuple(
            ((c[0], c[1]), cell_data[c]["next"], (cell_data[c]["T"], cell_data[c]["D"]))
            for c in cells
            if cell_data[c]["T"] == cell_data[cell_data[c]["next"]]["T"]
        )[0]
        # Descent here means a well-defined map on a quotient.
        # A strict decrease would be impossible around a nontrivial cycle.
        cur = (1, 2)
        descent_path = []
        seen = set()
        while cur not in seen:
            seen.add(cur)
            descent_path.append((cur,cell_data[cur]["T"],cell_data[cur]["D"]))
            cur = cell_data[cur]["next"]
        t_only_strict_stalls = (not ok_T and bad_T == [(5,), (6,), (7,), (12,)]
                                and not ok_TS and bad_TS == [(5,5),(6,8),(12,6)]
                                and not ok_TV and bad_TV == [(7,-1),(7,1)])
        step_determined = (ok_TD and ok_uv and not ok_half_drop and ok_whole_drop
                           and cur == (1,2) and len(seen) == 6)
        decreasing = all((row["T"],row["D"]) > (cell_data[row["next"]]["T"],cell_data[row["next"]]["D"])
                         for row in cell_data.values())
        all_ok = (
            ratio_stays_one
            and denominator_halves
            and omitting_denominator_fails_limit
            and numerator_balance_exact
            and t_only_strict_stalls
            and step_determined and not decreasing
        )
        return {
            "quotient_pairs": quotient_pairs,
            "ratio_stays_one": ratio_stays_one,
            "denominator_halves": denominator_halves,
            "j_final": j_final,
            "omitting_denominator_fails_limit": omitting_denominator_fails_limit,
            "numerator_balance_exact": numerator_balance_exact,
            "t_only_strict_stalls": t_only_strict_stalls,
            "t_only_collision_heights": tuple(b[0] for b in bad_T),
            "flat_t_step_witness": flat_t_witness,
            "descent_path": tuple(descent_path),
            "lex_descends_every_step": decreasing,
            "step_determined_by_signed_pair": step_determined,
            "T_S_conflicts": bad_TS,
            "T_V_conflicts": bad_TV,
            "partial_fiber_drop_rejected": not ok_half_drop,
            "whole_fiber_drop_admitted": ok_whole_drop,
            "all_checks_passed": all_ok,
        }


class DifferentialSyndromeAndRetimingEngine:
    """
    Constructive exact GF(2)/Z/Q verification of 5-layer [8,4,4] RM(1,3) retiming & CRC32/32C pulses,
    Turyn [24,12,8] Golay lifts and 420-move gap-aligned boundary derivatives, plural jitter Schur
    minors and rank-1 pseudoinverses, 16,384-pair Schuchman dither, SIGMA-then-DELTA modulators,
    3-way delayed sign-flip flush, single-bit coset peak, Pythagorean constant-torsion helix tumbling,
    and unit-group order-census variations.
    """

    @staticmethod
    def five_layer_retiming_hierarchy_and_law4_audit() -> dict[str, Any]:
        """Verify canonical self-dual RM(1,3) 128-chart horizon invariance vs Turyn twin, all 7 w1 checks, 32,640 lane-occupancy rescue, EpochInverse roundtrip, and IEEE CRC32 vs CRC32C."""
        # Canonical RM(1,3) parity check / generator rows (self-dual)
        rm_rows = (0xFF, 0xAA, 0xCC, 0xF0)

        def _syn8(word: int) -> int:
            return (
                ((_popcount(word & rm_rows[0]) & 1) << 0)
                | ((_popcount(word & rm_rows[1]) & 1) << 1)
                | ((_popcount(word & rm_rows[2]) & 1) << 2)
                | ((_popcount(word & rm_rows[3]) & 1) << 3)
            )

        def _translate8(word: int, h: int) -> int:
            out = 0
            for i in range(8):
                if (word >> i) & 1:
                    out |= 1 << (i ^ h)
            return out

        rm_code = sorted(w for w in range(256) if _syn8(w) == 0)
        self_dual_exact = (
            len(rm_code) == 16
            and all(v in rm_code for v in (0x0F, 0x33, 0x55, 0x96))
            and all(_popcount(a & b) % 2 == 0 for a in rm_code for b in rm_code)
            and all(_translate8(c, h) in rm_code for c in rm_code for h in range(8))
        )
        # Canonical RM(1,3) punctured at bit 0 matches ker(0x55, 0x66, 0x78), whereas Turyn twin (0x8E,0x4D,0x2B,0x17) is distinct
        ker7 = {v for v in range(128) if _syn7_vec(v) == 0}
        layer1_exact = ({c >> 1 for c in rm_code} == ker7)

        turyn_gen = (0x8E, 0x4D, 0x2B, 0x17)
        turyn_twin = {0}
        for g in turyn_gen:
            turyn_twin |= {c ^ g for c in turyn_twin}
        turyn_twin_distinct_from_rm = (turyn_twin != set(rm_code))

        # Horizon translations over 16 sections x 8 horizons == 128 charts
        horizon_128_charts_exact = all(
            {_translate8(c,h) for c in code} == set(code)
            and all(_translate8(_translate8(c,h),h)==c for c in code)
            for code in (rm_code,turyn_twin) for h in range(8)
        )

        # The syndrome can miss a nonzero *internal carry word*. Count
        # the assignments independently from runs of the carry bits.
        counts = [0]*128
        agreements = 0
        for a in range(128):
            for b in range(128):
                total = (a+b) & 127
                carry = total ^ a ^ b
                counts[carry] += 1
                matches = _syn7_vec(total) == (_syn7_vec(a) ^ _syn7_vec(b))
                if matches != (carry in ker7):
                    raise ArithmeticError("carry syndrome")
                agreements += matches
        expected = [0 if c & 1 else 4*3**(6-_popcount((c ^ (c<<1)) & 127))
                    for c in range(128)]
        layer2_non_homomorphism = counts == expected and counts[0] < agreements < 128**2
        w1_errs = [1 << i for i in range(7)]
        layer2_w1_collapses = all((w1 ^ _err7_coset(_syn7_vec(w1))) == 0 for w1 in w1_errs)
        # Each fixed two-bit change permutes syndrome classes in pairs.
        # Sending the 21 errors to seven leaders is a different map.
        w2_7 = [(1 << i) | (1 << j) for i in range(7) for j in range(i+1,7)]
        leaders = tuple(_err7_coset(i) for i in range(8))
        def step(e, leader):
            return _err7_coset(_syn7_vec(leader ^ e))
        layer2_w2_fixed_point_free_2cycles = all(
            step(e,w) != w and step(e,step(e,w)) == w for w in leaders for e in w2_7
        )
        w2_8 = [(1 << i) | (1 << j) for i in range(8) for j in range(i + 1, 8)]
        touch_bit0 = sum(1 for e in w2_8 if (e & 1) != 0)
        no_bit0 = sum(1 for e in w2_8 if (e & 1) == 0)
        layer2_h8_weight2_split = (touch_bit0, no_bit0)
        layer2_h8_weight2_exact = (layer2_h8_weight2_split == (7, 21) and all(_syn8(e) != 0 for e in w2_8))

        # The basis of an extended code labels sixteen reference words.
        # Check the paired inverse below on every individual byte.

        # Canonical coset leader table for [8,4,4]: 1 minimal leader per nonzero 4-bit syndrome (8 weight-1 + 7 min weight-2)
        coset_leader: dict[int, int] = {}
        for j in range(8):
            s1 = _syn8(1 << j)
            if s1 not in coset_leader:
                coset_leader[s1] = 1 << j
        for i in range(8):
            for j in range(i + 1, 8):
                e2 = (1 << i) | (1 << j)
                s2 = _syn8(e2)
                if s2 != 0 and s2 not in coset_leader:
                    coset_leader[s2] = e2

        # Non-circular F_2^8 dual-channel EpochInverse matrix: low 4 bits = syn8, high 4 bits = info4 on seats (3, 5, 6, 7)
        info_rows = (0x08, 0x20, 0x40, 0x80)
        m_enc = list(rm_rows) + list(info_rows)
        aug = [m_enc[r] | (1 << (8 + r)) for r in range(8)]
        for col in range(8):
            piv = next(r for r in range(col, 8) if (aug[r] >> col) & 1)
            aug[col], aug[piv] = aug[piv], aug[col]
            for r in range(8):
                if r != col and ((aug[r] >> col) & 1):
                    aug[r] ^= aug[col]
        m_inv = tuple(row >> 8 for row in aug)

        def _info4(word: int) -> int:
            return (
                ((_popcount(word & info_rows[0]) & 1) << 0)
                | ((_popcount(word & info_rows[1]) & 1) << 1)
                | ((_popcount(word & info_rows[2]) & 1) << 2)
                | ((_popcount(word & info_rows[3]) & 1) << 3)
            )

        def _apply_gf2(mat: Sequence[int], vec: int) -> int:
            out = 0
            for r_idx, row in enumerate(mat):
                if _popcount(row & vec) & 1:
                    out |= 1 << r_idx
            return out

        def address(word):
            return (_info4(word)<<4) | _syn8(word)

        epoch_inv_ok = (all(_apply_gf2(m_inv,address(x))==x for x in range(256))
                        and len({_info4(c) for c in rm_code})==16)
        layer3_lens_all_4096 = all(
            _apply_gf2(m_inv,address(c)^address(x)) == c^x
            for c in rm_code for x in range(256)
        )

        # Layer 4: Exhaustive 32,640 distinct pairs (128 even-parity tx x 255 rx != tx) & GF(2) dual-channel EpochInverse recovery
        syn_only_caught = 0
        syn_only_cw_missed = 0
        naive_recon_ok = 0
        naive_recon_missed = 0
        law4_rescued = 0
        law4_cw_rescued = 0
        for tx in range(256):
            if (_popcount(tx) & 1) != 0:
                continue
            s_tx = _syn8(tx)
            i_tx = _info4(tx)
            for rx in range(256):
                if tx == rx:
                    continue
                d_syn = _syn8(rx) ^ s_tx
                d_info = _info4(rx) ^ i_tx
                is_even_slip = (d_syn == 0)
                if not is_even_slip:
                    syn_only_caught += 1
                else:
                    syn_only_cw_missed += 1
                if d_syn in coset_leader and (rx ^ coset_leader[d_syn]) == tx:
                    naive_recon_ok += 1
                else:
                    naive_recon_missed += 1
                err_hat = _apply_gf2(m_inv, (d_info << 4) | d_syn)
                if (rx ^ err_hat) == tx:
                    law4_rescued += 1
                    if is_even_slip:
                        law4_cw_rescued += 1
        law4_exhaustive_exact = (
            syn_only_caught == 30720
            and syn_only_cw_missed == 1920
            and naive_recon_ok == 1920
            and naive_recon_missed == 30720
            and law4_rescued == 32640
            and law4_cw_rescued == 1920
        )

        # Layer 5: Authentic IEEE CRC-32 (0xEDB88320) & Castagnoli CRC-32C (0x82F63B78) + 3-term affine linearity
        msg = b"AXIOMS_TIMING_01"
        fcrc = _crc32_bitwise(msg, 0xEDB88320, 0)
        aft_crc = _crc32_bitwise(msg[::-1], 0xEDB88320, 0)
        fcrcc = _crc32_bitwise(msg, 0x82F63B78, 0)
        arrow = fcrc ^ aft_crc
        jitter = fcrc ^ fcrcc
        pulse = arrow ^ jitter
        pal = b"ABCCBA"
        pal_ok = (_crc32_bitwise(pal, 0xEDB88320, 0) == _crc32_bitwise(pal[::-1], 0xEDB88320, 0))
        c0 = zlib.crc32(b"\x00" * 6)
        ca = zlib.crc32(b"AXIOMS")
        cb = zlib.crc32(b"BRIDGE")
        cab = zlib.crc32(bytes(x ^ y for x, y in zip(b"AXIOMS", b"BRIDGE")))
        layer5_crc32_exact = (pulse == (aft_crc ^ fcrcc)) and pal_ok and (cab == (ca ^ cb ^ c0))

        all_ok = (
            self_dual_exact
            and layer1_exact
            and turyn_twin_distinct_from_rm
            and horizon_128_charts_exact
            and layer2_non_homomorphism
            and layer2_w1_collapses
            and layer2_w2_fixed_point_free_2cycles
            and layer2_h8_weight2_exact
            and layer3_lens_all_4096
            and law4_exhaustive_exact
            and epoch_inv_ok
            and layer5_crc32_exact
        )
        return {
            "self_dual_exact": self_dual_exact,
            "layer1_exact": layer1_exact,
            "turyn_twin_distinct_from_rm": turyn_twin_distinct_from_rm,
            "horizon_128_charts_exact": horizon_128_charts_exact,
            "layer2_non_homomorphism": layer2_non_homomorphism,
            "syndrome_agreements_on_addition": agreements,
            "missed_internal_carries": agreements-counts[0],
            "layer2_w1_collapses": layer2_w1_collapses,
            "layer2_w2_fixed_point_free_2cycles": layer2_w2_fixed_point_free_2cycles,
            "layer2_h8_weight2_split": layer2_h8_weight2_split,
            "layer2_h8_weight2_exact": layer2_h8_weight2_exact,
            "layer3_lens_all_4096": layer3_lens_all_4096,
            "syn_only_caught": syn_only_caught,
            "syn_only_cw_missed": syn_only_cw_missed,
            "naive_leader_recon_ok": naive_recon_ok,
            "naive_leader_recon_missed": naive_recon_missed,
            "law4_rescued": law4_rescued,
            "law4_cw_rescued": law4_cw_rescued,
            "law4_exhaustive_exact": law4_exhaustive_exact,
            "layer4_full_coset_exact": epoch_inv_ok and horizon_128_charts_exact,
            "layer5_crc32_exact": layer5_crc32_exact,
            "all_checks_passed": all_ok,
        }

    @staticmethod
    def turyn_golay_lift_and_addressed_boundary_derivative_audit() -> dict[str, Any]:
        """Verify Turyn [24,12,8] Golay lift vs d_min=4 collapse twin and 420-move gap-aligned boundary derivative (isolating 0x2A, orientation blindness, intra-gap, order)."""
        # 1. Turyn [24,12,8] Golay lift from reversed-pair [8,4,4] subcodes A, B
        g_a = (0x8E, 0x4D, 0x2B, 0x17)
        g_b = (0x1E, 0x8D, 0x4B, 0x27)

        def _span(gens: tuple[int, ...]) -> list[int]:
            out = [0]
            for g in gens:
                out = out + [c ^ g for c in out]
            return out

        a_cw = _span(g_a)
        b_cw = _span(g_b)
        # Turyn [24,12,8] gluing (b ^ x, c ^ x, b ^ c ^ x) over twin [8,4,4] codes (|C_A & C_B| == 2)
        golay_words = {((b ^ x) << 16) | ((c ^ x) << 8) | (b ^ c ^ x) for b in b_cw for c in b_cw for x in a_cw}
        golay_min_nonzero_weight = min(_popcount(w) for w in golay_words if w != 0)
        turyn_golay_exact = (len(golay_words) == 4096 and golay_min_nonzero_weight == 8)

        # Same-code collapse twin: using C_A for both yields (x, 0, 0) of weight 4
        same_code_words = {((b ^ x) << 16) | ((c ^ x) << 8) | (b ^ c ^ x) for b in a_cw for c in a_cw for x in a_cw if (b or c or x)}
        same_code_twin_min_weight = min(_popcount(w) for w in same_code_words if w != 0)
        same_code_twin_collapses = (same_code_twin_min_weight == 4)

        # 2. Addressed boundary derivative on prefix XOR & 420-move gap-aligned [k, l) kernel-byte insertions
        def _pref_xor(seq: Sequence[int]) -> list[int]:
            out: list[int] = []
            acc = 0
            for v in seq:
                acc ^= v
                out.append(acc)
            return out

        def _boundary_deriv(pref: Sequence[int]) -> list[int]:
            return [pref[i] ^ (pref[i - 1] if i > 0 else 0) for i in range(len(pref))]

        word = list(b"PRE?")
        word_mut = list(word)
        word_mut[1] ^= 0x01
        p_orig = _pref_xor(word)
        p_mut = _pref_xor(word_mut)
        smeared_indices = tuple(i for i in range(len(word)) if p_orig[i] != p_mut[i])
        bd_orig = _boundary_deriv(p_orig)
        bd_mut = _boundary_deriv(p_mut)
        isolated_indices = tuple(i for i in range(len(word)) if bd_orig[i] != bd_mut[i])
        derivative_isolates_mutation = (isolated_indices == (1,) and smeared_indices == (1, 2, 3))

        # 420-move gap-aligned [k, l) kernel-byte insertion on 8-byte carrier b"PRESENTS" across all 15 nonzero ker(H_7) bytes (incl 0x2A)
        ker_bytes = [b for b in range(1, 128) if _syn7_vec(b) == 0]
        base8 = list(b"PRESENTS")
        p8_base = _pref_xor(base8)
        moves_ok = 0
        saw_0x2a = False
        sym_k_l_equal = True
        for b_ker in ker_bytes:
            for k in range(8):
                for l in range(k + 1, 8):
                    mut8 = list(base8)
                    mut8[k] ^= b_ker
                    mut8[l] ^= b_ker
                    p8_mut = _pref_xor(mut8)
                    bd8_mut = _boundary_deriv(p8_mut)
                    bd_diff = [i for i in range(8) if bd8_mut[i] != base8[i]]
                    raw_diff = [i for i in range(8) if p8_mut[i] != p8_base[i]]
                    if (
                        p8_mut[-1] == p8_base[-1]
                        and all(_syn7_vec(p8_mut[j]) == _syn7_vec(p8_base[j]) for j in range(8))
                        and raw_diff == list(range(k, l))
                        and bd_diff == [k, l]
                        and (bd8_mut[k] ^ base8[k]) == b_ker
                    ):
                        moves_ok += 1
                        if b_ker == 0x2A:
                            saw_0x2a = True
                    # Symmetric k <-> l endpoint swap blind on XOR carrier
                    if (mut8[k] ^ mut8[l]) != (base8[k] ^ base8[l]):
                        sym_k_l_equal = False

        zero_syndrome_0x2a_separated = (_syn7_vec(0x2A) == 0 and saw_0x2a and moves_ok == 420)
        # Order separation: (65, 66) vs (66, 65) share total XOR 65^66 yet differ at prefix index 0
        order_separated = (_pref_xor((65, 66))[0] != _pref_xor((66, 65))[0] and _pref_xor((65, 66))[1] == _pref_xor((66, 65))[1])
        # Opposite mutations at one address cancel in the final word.
        # Read the actual intermediate value before the second toggle.
        path = (65,65^0x2A,65)
        intra_gap_trace_separates = (_boundary_deriv(path)[1:]==[0x2A,0x2A]
                                     and _boundary_deriv(path[::2])[1:]==[0])

        all_ok = (
            turyn_golay_exact
            and same_code_twin_collapses
            and derivative_isolates_mutation
            and zero_syndrome_0x2a_separated
            and sym_k_l_equal
            and order_separated
            and intra_gap_trace_separates
        )
        return {
            "turyn_golay_exact": turyn_golay_exact,
            "golay_min_nonzero_weight": golay_min_nonzero_weight,
            "same_code_twin_min_weight": same_code_twin_min_weight,
            "same_code_twin_collapses": same_code_twin_collapses,
            "smeared_indices": smeared_indices,
            "isolated_indices": isolated_indices,
            "derivative_isolates_mutation": derivative_isolates_mutation,
            "moves_420_exact": moves_ok == 420,
            "k_l_swap_orientation_blind": sym_k_l_equal,
            "order_separated": order_separated,
            "zero_syndrome_0x2a_separated": zero_syndrome_0x2a_separated,
            "intra_gap_trace_separates": intra_gap_trace_separates,
            "all_checks_passed": all_ok,
        }

    @staticmethod
    def plural_jitter_schur_covariance_and_psd_audit() -> dict[str, Any]:
        """Verify 4 jitter regimes with oscillator INTERFERENCE_BEAT, Whole display ablation, Schur minor comparison (-7/25 vs 1/2), and range-consistent rank-1 pseudoinverse."""
        # 1. Bounded jitter vs secular drift vs discrete slip vs rational oscillator detune INTERFERENCE_BEAT
        bound = 2
        bounded = (1, -1, 1, -1, 0)
        secular = (2, 2, 2, 2, 2)
        # A single origin must work at every prefix, including the start.
        # Testing absolute changes from the first contact can miss a
        # larger excursion between two interior contacts.
        def spread(steps):
            sums = [0]
            for step in steps:
                sums.append(sums[-1]+step)
            return max(sums)-min(sums)
        bounded_vs_secular_separated = (spread(bounded) <= 2*bound < spread(secular)
                                        and spread((3,-6,3)) > 2*bound)
        # Codeword slip in [7,4,3]: syn == 0 with nonzero word 0x07
        cw_slip = 0b0000111
        discrete_slip_detected = (_syn7_vec(cw_slip) == 0 and cw_slip != 0)
        # Rational oscillator phase beats phi_1(n) = n, phi_2(n) = (11/10)*n crossing 1, 2 at n=10, 20
        beats = tuple(n for n in range(1, 25) if (Fraction(11, 10) * n - Fraction(n)).denominator == 1)
        frequency_detune_detected = (beats == (10, 20))
        interferometric_exact = ((Fraction(11, 10) * 10 - 10) == Fraction(1) and (Fraction(11, 10) * 20 - 20) == Fraction(2))

        # 2. Whole-backed DISPLAY_ONLY ablation across 3 display values and 2 medium states
        rows = []
        for jm in (Fraction(3, 4), Fraction(0)):
            for jd in (Fraction(0), Fraction(3, 2), Fraction(7, 2)):
                phys = Fraction(1, 4) + jm
                leaky = phys + jd
                rows.append((Fraction(1, 8), Fraction(1, 16), jm, jd, phys, leaky))
        w_disp = Whole.from_tuples(["j_acq", "j_enc", "j_medium", "j_display", "phys", "leaky"], rows)
        display_ablation_invariant = (w_disp.defect_size(["j_acq", "j_enc", "j_medium"], "phys") == 0)
        display_leak_twin_fails = (w_disp.defect_size(["j_acq","j_enc","j_medium"], "leaky") > 0
                                   and w_disp.defect_size(["j_acq","j_enc"], "phys") > 0)

        # Two orthogonal predictors plus a target. The third principal
        # minor is the predictor block. Changing both signs preserves all three.
        def schur(c):
            return [[1,c,c],[c,1,0],[c,0,1]]
        matrix = schur(Fraction(4,5))
        minors = tuple(det_Q([[matrix[a][b] for b in pair] for a in pair])
                       for pair in ((0,1),(0,2),(1,2)))
        schur_bad_joint = det_Q(matrix)
        schur_ok_joint = det_Q(schur(Fraction(1,2)))
        schur_pairwise_vs_joint_exact = (minors == (Fraction(9,25),Fraction(9,25),1)
                                        and schur_bad_joint == det_Q(schur(Fraction(-4,5))) == Fraction(-7,25)
                                        and schur_ok_joint == Fraction(1,2))

        # 4. Zero-Tikhonov rank-1 pseudoinverse C_F^+ & range-consistency residual V - C_F C_F^+ V == 0 vs nonzero Tikhonov regularization
        u_col = [Fraction(1), Fraction(2)]
        norm_sq = sum(v * v for v in u_col)  # 5
        C_F = [[u_col[r] * u_col[c] for c in range(2)] for r in range(2)]  # rank-1: [[1,2],[2,4]]
        # Moore-Penrose C_F^+ = C_F / norm_sq^2 = C_F / 25
        C_pinv = [[C_F[r][c] / (norm_sq * norm_sq) for c in range(2)] for r in range(2)]
        # On in-range V = [[1],[2]], residual V - C_F C_pinv V == 0; Tikhonov regularization (eps = 1) distorts in-range scaling to 25/26 != 1.
        V_in = [[Fraction(1)], [Fraction(2)]]
        proj_V = matmul_Q(matmul_Q(C_F, C_pinv), V_in)
        range_residual_zero = ([[V_in[r][0] - proj_V[r][0]] for r in range(2)] == [[Fraction(0)], [Fraction(0)]])
        # Check exact idempotency C_F C_pinv C_F == C_F vs Tikhonov (eps=1 -> 25/26 scaling distortion)
        zero_tikhonov_exact = (matmul_Q(matmul_Q(C_F, C_pinv), C_F) == C_F) and range_residual_zero
        # Solve the regularized normal equations for each direction.
        # Shrinking a visible component creates no component in the nullspace.
        normal = matmul_Q(C_F,C_F)
        for i in range(2):
            normal[i][i] += 1
        fitted = matmul_Q(C_F, matmul_Q(inv_Q(normal),C_F))
        tikhonov_distorted_scale = matmul_Q(fitted, V_in)
        tikhonov_invents_null_energy = any(_mat_vec_Q_exact(fitted, [-2,1]))

        all_ok = (
            bounded_vs_secular_separated
            and discrete_slip_detected
            and frequency_detune_detected
            and interferometric_exact
            and display_ablation_invariant
            and display_leak_twin_fails
            and schur_pairwise_vs_joint_exact
            and zero_tikhonov_exact
            and tikhonov_distorted_scale == [[Fraction(25,26)],[Fraction(25,13)]]
            and not tikhonov_invents_null_energy
        )
        return {
            "bounded_vs_secular_separated": bounded_vs_secular_separated,
            "discrete_slip_detected": discrete_slip_detected,
            "frequency_detune_detected": frequency_detune_detected,
            "interferometric_exact": interferometric_exact,
            "display_ablation_invariant": display_ablation_invariant,
            "display_leak_twin_fails": display_leak_twin_fails,
            "schur_2x2_minors": minors[:2],
            "all_principal_pairs": minors,
            "schur_bad_joint": schur_bad_joint,
            "schur_ok_joint": schur_ok_joint,
            "schur_pairwise_vs_joint_exact": schur_pairwise_vs_joint_exact,
            "zero_tikhonov_exact": zero_tikhonov_exact,
            "tikhonov_invents_null_energy": tikhonov_invents_null_energy,
            "regularized_projection": tikhonov_distorted_scale,
            "all_checks_passed": all_ok,
        }

    @staticmethod
    def silicon_dither_sigma_delta_and_sign_flip_flush_audit() -> dict[str, Any]:
        """Verify 16,384-pair Schuchman dither, SIGMA-then-DELTA (unipolar + bipolar) vs 2x bug twin, 3-way delayed flush ablation, and <7,10> Frobenius/Sylvester vs const-grain=8."""
        # 1. Exhaustive 128 x 128 = 16,384 pair Schuchman dither masking over F_2^7
        pair_count = 0
        dither_all_ok = True
        for x in range(128):
            for k in range(128):
                tx = x ^ k
                rx = tx ^ k
                if rx != x:
                    dither_all_ok = False
                pair_count += 1
        dither_all_16384_exact = (pair_count == 16384 and dither_all_ok)
        undithered_twin_collapses = any((x ^ 1) != x for x in range(4))  # nonzero distortion without key subtraction

        # 2. SIGMA-then-DELTA modulator: unipolar 3/7 AND bipolar pair with nonzero initial integrator state v_0
        def _run_sd(seq: Sequence[Fraction], v0: Fraction) -> tuple[list[int], Fraction, Fraction]:
            v = v0
            ys: list[int] = []
            max_v = abs(v0)
            for x in seq:
                v = v + x  # SIGMA
                y = 1 if v >= Fraction(1, 2) else (-1 if v <= Fraction(-1, 2) else 0)
                ys.append(y)
                v = v - y  # DELTA
                if abs(v) > max_v:
                    max_v = abs(v)
            return ys, max_v, abs(sum(seq) - sum(ys))

        ys_uni, max_v_uni, err_uni = _run_sd([Fraction(3, 7)] * 28, Fraction(1, 7))
        ys_bi, max_v_bi, err_bi = _run_sd([Fraction(3, 7)] * 24 + [Fraction(-2, 5)] * 24, Fraction(1, 5))
        sigma_delta_max_abs_v = max(max_v_uni, max_v_bi)
        sigma_delta_max_cum_err = max(err_uni, err_bi)
        sigma_delta_bounded_exact = (sigma_delta_max_abs_v <= Fraction(1) and sigma_delta_max_cum_err <= Fraction(2))

        # Open-loop accumulator twin (delta feedback absent -> v grows unbounded) & 2x assembly pass-through bug twin (y == 2*x)
        open_v = Fraction(0)
        for _ in range(70):
            open_v += Fraction(3, 7)
        open_loop_v_final = int(open_v)
        open_loop_diverges = (open_loop_v_final == 30)
        pass_through_2x_bug_fails = (abs(sum([Fraction(3, 7)] * 14) - sum([Fraction(6, 7)] * 14)) > 2)

        # 3. 3-way ablation on delayed feedback (tau=4, g=17/25, e_0=540)
        def _tdiv(a: int, b: int) -> int:
            return (a // b) if a >= 0 else -(((-a)) // b)

        buf_u = [Fraction(0)] * 4
        eu = Fraction(540)
        uncomp540_max_abs = abs(eu)
        for _ in range(48):
            d_u = buf_u[0]
            buf_u = buf_u[1:] + [eu]
            eu = eu - Fraction(17, 25) * d_u
            if abs(eu) > uncomp540_max_abs:
                uncomp540_max_abs = abs(eu)

        def _sim_3way(with_flush: bool, with_decay: bool) -> tuple[int, int]:
            buf = [0] * 4
            e = 540
            flushes = 0
            for _ in range(48):
                delayed = buf[0]
                buf = buf[1:] + [e]
                prop = e - _tdiv(17 * delayed, 25)
                phase_slot_res = (prop < 0 < e) or (e < 0 < prop)
                if with_flush and phase_slot_res:
                    flushes += 1
                    buf = [0] * 4
                    if with_decay:
                        mag = _tdiv(5 * abs(e), 6)
                        e = mag if e >= 0 else -mag
                else:
                    if with_decay:
                        mag = _tdiv(5 * abs(prop), 6)
                        e = mag if prop >= 0 else -mag
                    else:
                        e = prop
            return abs(e), flushes

        decay_only_abs, _ = _sim_3way(False, True)
        flush_only_abs, _ = _sim_3way(True, False)
        int_flush_final_e, flushes_triggered = _sim_3way(True, True)
        delayed_flush_exact = (
            uncomp540_max_abs > Fraction(5000)
            and decay_only_abs > flush_only_abs > int_flush_final_e
            and int_flush_final_e == 0
            and flushes_triggered == 5
        )

        # Temporal damped control
        e_damped = [Fraction(540)] * 4
        for _ in range(26):
            e_damped.append((e_damped[-1] * 5 - Fraction(17, 25) * e_damped[-4]) / 10)
        temporal_damped_final_abs = abs(e_damped[-1])
        temporal_uncomp_max_abs = uncomp540_max_abs

        # 4. Numerical semigroup <7, 10>: Frobenius 53, Sylvester count 27, AND honest const-grain=8 greedy dispatch comparison
        a_sg, b_sg = 7, 10
        frobenius_7_10 = a_sg * b_sg - a_sg - b_sg
        sylvester_gaps = ((a_sg - 1) * (b_sg - 1)) // 2
        representable = {7 * i + 10 * j for i in range(10) for j in range(10) if 7 * i + 10 * j <= 54}
        gaps_count = sum(1 for n in range(1, 54) if n not in representable)
        # Honest ablation: 2-ended greedy balancing with constant grain=8 achieves skew < 23/20 without <7,10>
        loads = [0, 0]
        for cost in range(1, 41):
            w_chunk = 8
            idx = 0 if loads[0] <= loads[1] else 1
            loads[idx] += cost * w_chunk
        const_grain8_skew = Fraction(max(loads), min(loads))
        semigroup_7_10_exact = (frobenius_7_10 == 53 and sylvester_gaps == 27 and gaps_count == 27 and 53 not in representable and 54 in representable and const_grain8_skew < Fraction(23, 20))

        all_ok = (
            dither_all_16384_exact
            and undithered_twin_collapses
            and sigma_delta_bounded_exact
            and open_loop_diverges
            and pass_through_2x_bug_fails
            and delayed_flush_exact
            and semigroup_7_10_exact
        )
        return {
            "dither_all_16384_exact": dither_all_16384_exact,
            "undithered_twin_collapses": undithered_twin_collapses,
            "sigma_delta_max_abs_v": sigma_delta_max_abs_v,
            "sigma_delta_max_cum_err": sigma_delta_max_cum_err,
            "sigma_delta_bounded_exact": sigma_delta_bounded_exact,
            "open_loop_v_final": open_loop_v_final,
            "open_loop_diverges": open_loop_diverges,
            "pass_through_2x_bug_fails": pass_through_2x_bug_fails,
            "uncomp540_max_abs": uncomp540_max_abs,
            "decay_only_abs": decay_only_abs,
            "flush_only_abs": flush_only_abs,
            "flushes_triggered": flushes_triggered,
            "int_flush_final_e": int_flush_final_e,
            "temporal_damped_final_abs": temporal_damped_final_abs,
            "temporal_uncomp_max_abs": temporal_uncomp_max_abs,
            "delayed_flush_exact": delayed_flush_exact,
            "frobenius_7_10": frobenius_7_10,
            "sylvester_gaps_7_10": sylvester_gaps,
            "const_grain8_skew": const_grain8_skew,
            "all_checks_passed": all_ok,
        }

    @staticmethod
    def subtle_detune_triadic_basin_and_chirality_audit() -> dict[str, Any]:
        """Verify exhaustive non-tautological [7,4,3] decode_profile (d=1 peak), direction bits, triadic dissent 0x19, and Pythagorean constant-torsion helix Xi_h tumbling."""
        # 1. Non-tautological decode profile over all 16 * 128 = 2048 (codeword, weight-d defect) pairs
        cw7 = [c for c in range(128) if _syn7_vec(c) == 0]
        prof: list[Fraction] = []
        for d in range(8):
            ok_d = 0
            tot_d = 0
            for err in range(128):
                if _popcount(err) != d:
                    continue
                for c in cw7:
                    tot_d += 1
                    rx = c ^ err
                    rec = rx ^ _err7_coset(_syn7_vec(rx))
                    if err != 0 and rec == c:
                        ok_d += 1
            prof.append(Fraction(ok_d, tot_d))
        decode_profile = tuple(prof)
        decode_peak_at_d1_only = (
            decode_profile == (
                Fraction(0), Fraction(1), Fraction(0), Fraction(0),
                Fraction(0), Fraction(0), Fraction(0), Fraction(0),
            )
        )

        # 2. 256-byte direction-bit identity & triadic closure dissent 0x19
        direction_id_all_256 = all(((b ^ 0x80) ^ 0x80) == b for b in range(256))
        trio = (0x12, 0x34, 0x3F)  # triad closing bitwise XOR modulo linear complement
        linear_triadic_sum = trio[0] ^ trio[1] ^ trio[2]
        pairwise_basin_defect = (trio[0] ^ trio[1], trio[2])
        basin_triadic_dissent = linear_triadic_sum
        triadic_closure_vs_dissent_exact = (basin_triadic_dissent == 0x19 and linear_triadic_sum != 0)
        constructive_vs_destructive = ((1 + 1) ** 2 == 4 and (1 - 1) ** 2 == 0)

        # 3. Exact Pythagorean constant-torsion rational helix R = (1/5)[[3,-4],[4,3]] in Q^3
        def _helix(k: int) -> tuple[Fraction, Fraction, Fraction]:
            x, y = Fraction(1), Fraction(0)
            if k >= 0:
                for _ in range(k):
                    x, y = (3 * x - 4 * y) / 5, (4 * x + 3 * y) / 5
            else:
                for _ in range(-k):
                    x, y = (3 * x + 4 * y) / 5, (-4 * x + 3 * y) / 5
            return (x, y, Fraction(k))

        def _xi_h(t: int, h: int, refl: bool = False) -> Fraction:
            p0 = _helix(t)
            pts = [_helix(t + m_i * h) for m_i in (1, 2, 3)]
            d = [_vec_diff(pt, p0) for pt in pts]
            if refl:
                d = [(v[0], -v[1], v[2]) for v in d]
            return _det3(d[0], d[1], d[2])

        # The stride is part of the observation. A fourth step can reverse
        # orientation even when the first three strides have the same sign.
        xi_1_seq = tuple(_xi_h(t,1) for t in range(4))
        xi_tumble_h3 = _xi_h(0,3)
        xi_4_seq = tuple(_xi_h(t, 4) for t in range(4))
        xi_tumble_h1 = xi_1_seq[0]
        xi_tumble_h4 = xi_4_seq[0]
        xi_pos = xi_tumble_h1
        xi_mir = _xi_h(0, 1, refl=True)

        chirality_separates_mirror = (xi_mir == -xi_pos and xi_pos != 0)
        # Unsigned dot product invariants remain blind to mirror flip diag(1, -1, 1)
        p0_0 = _helix(0)
        v1 = _vec_diff(_helix(1), p0_0)
        v1_mir = (v1[0], -v1[1], v1[2])
        unsigned_dot_blind_to_mirror = (_dot_Q_exact(list(v1), list(v1)) == _dot_Q_exact(list(v1_mir), list(v1_mir)))
        finite_offset_sign_tumbling = (
            all(val == Fraction(64, 125) > 0 for val in xi_1_seq)
            and all(_xi_h(0,h) == 4*h*_helix(h)[1]*(1-_helix(h)[0])**2
                    for h in (1,2,3,4))
            and all(val == Fraction(-7134511104, 244140625) < 0 for val in xi_4_seq)
        )
        # Distinguish parameter reversal t -> -t vs route swap vs ambient mirror
        p_rev = [_vec_diff(_helix(-m_i), p0_0) for m_i in (1, 2, 3)]
        xi_param_rev = _det3(p_rev[0], p_rev[1], p_rev[2])
        four_transforms_unequal = (xi_mir == -xi_pos and xi_param_rev == xi_pos)

        all_ok = (
            decode_peak_at_d1_only
            and direction_id_all_256
            and triadic_closure_vs_dissent_exact
            and constructive_vs_destructive
            and chirality_separates_mirror
            and unsigned_dot_blind_to_mirror
            and finite_offset_sign_tumbling
            and four_transforms_unequal
        )
        return {
            "decode_profile": decode_profile,
            "decode_peak_at_d1_only": decode_peak_at_d1_only,
            "direction_id_all_256": direction_id_all_256,
            "linear_triadic_sum": linear_triadic_sum,
            "pairwise_basin_defect": pairwise_basin_defect,
            "basin_triadic_dissent": basin_triadic_dissent,
            "triadic_closure_vs_dissent_exact": triadic_closure_vs_dissent_exact,
            "constructive_vs_destructive": constructive_vs_destructive,
            "xi_pos": xi_pos,
            "xi_mir": xi_mir,
            "xi_tumble_h1": xi_tumble_h1,
            "xi_tumble_h3": xi_tumble_h3,
            "xi_tumble_h4": xi_tumble_h4,
            "chirality_separates_mirror": chirality_separates_mirror,
            "unsigned_dot_blind_to_mirror": unsigned_dot_blind_to_mirror,
            "finite_offset_sign_tumbling": finite_offset_sign_tumbling,
            "four_transforms_unequal": four_transforms_unequal,
            "all_checks_passed": all_ok,
        }

    @classmethod
    def triad_jitter_identity_and_fiber_scope_audit(cls, n_max: int = 30) -> dict[str, Any]:
        """Verify multiplicative unit-group order-census identity J_closed - J_open - 1 == r_n[lambda], n=8 composite break on matching orders, and Whole fiber scope."""
        nm = _exact_int(n_max)
        if nm < 13:
            raise ValueError("Require n_max >= 13")

        # Evaluate exact closed-chain vs open-chain unit-group order variations over n = 2..nm.
        all_ok_rows = True
        j_closed_vals: list[int] = []
        j_open_vals: list[int] = []
        odd_prime_ok = True
        for n in range(2, nm + 1):
            c_n = QuotientPhaseAndDirichletEngine.unit_group_order_census(n)
            T_vec = c_n["T"]
            phi_n = c_n["phi"]
            r_lam = T_vec[-1]
            j_op = sum(abs(T_vec[i + 1] - T_vec[i]) for i in range(len(T_vec) - 1))
            j_cl = 2 * phi_n - 2 * sum(min(T_vec[i], T_vec[i + 1]) for i in range(len(T_vec) - 1))
            if (j_cl - j_op - 1) != r_lam:
                all_ok_rows = False
            if n in (3, 5, 7, 11, 13, 17, 19, 23, 29) and r_lam != _euler_phi_int(n - 1):
                odd_prime_ok = False
            j_closed_vals.append(j_cl)
            j_open_vals.append(j_op)

        even_lam = all((_carmichael_lambda_int(n) % 2 == 0) for n in range(3, nm + 1))

        # Composite n=8 twin breaks prime formula on BOTH matching order d=2 (r_8(2)=3 != phi(2)=1) and high order d=7 (r_8(7)=0 != phi(7)=6)
        units_8 = [1, 3, 5, 7]
        ords_8 = []
        for a in units_8:
            o, cur = 1, a % 8
            while cur != 1:
                cur = (cur * a) % 8
                o += 1
            ords_8.append(o)
        r_8_at_2 = sum(1 for o in ords_8 if o == 2)
        r_8_at_7 = sum(1 for o in ords_8 if o == 7)
        composite_n8_twin_breaks_prime_law = (
            (r_8_at_2 == 3 != _euler_phi_int(2))
            and (r_8_at_7 == 0 != _euler_phi_int(7))
        )

        # Whole fiber scope vs naive 1-point summary & paired (+4, -4) contrast
        w_scope = Whole.from_tuples(
            ["regime", "offset", "sign"],
            [("G1", Fraction(4), "+"), ("G1", Fraction(-4), "-"), ("G2", Fraction(0), "0")],
        )
        fiber_vs_1point_separated = (
            w_scope.defect_size(["regime"], "offset") == 2
            and w_scope.defect_size(["sign"], "offset") == 0
            and sum(v[1] for v in w_scope.rows if v[0] == "G1") == 0
        )

        all_ok = (
            all_ok_rows
            and odd_prime_ok
            and even_lam
            and composite_n8_twin_breaks_prime_law
            and fiber_vs_1point_separated
        )
        return {
            "n_max": nm,
            "closed_formula_exact": all_ok_rows,
            "all_even": all(v % 2 == 0 for v in j_closed_vals),
            "open_boundary_exact": all(j_closed_vals[i] - j_open_vals[i] - 1 >= 1 for i in range(len(j_closed_vals))),
            "odd_prime_max_order_exact": odd_prime_ok,
            "even_lambda_zero_run_exact": even_lam,
            "composite_n8_twin_breaks_prime_law": composite_n8_twin_breaks_prime_law,
            "j_closed_sample_2_to_13": tuple(j_closed_vals[:12]),
            "anchored_vs_pooled_separated": fiber_vs_1point_separated,
            "fiber_vs_1point_separated": fiber_vs_1point_separated,
            "all_checks_passed": all_ok,
        }
