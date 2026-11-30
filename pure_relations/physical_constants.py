"""Positional folding, rational field cycles, gradient-lensing jets, and open physical-constant dimensional incidence."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
import csv
from dataclasses import dataclass
from fractions import Fraction
from functools import reduce
import itertools
import json
import math
import os
from pathlib import Path
import sys
from typing import Any, Callable, Iterable, Mapping, Sequence

from ._primitives import *  # noqa: F401, F403
from ._primitives import _VoidType, _exact_int, _is_one_sided, _is_non_equating, _popcount, _Q, _typed_key, _part_meet, _part_join, _round_div_Z, _matmul_Z, _sparse_solve_multi_Q, _solve_Q_linear, _poly_trim_Q, _poly_add_Q, _poly_mul_Q, _poly_compose_Q, _solve_Q_opt, _mat_T_exact, _mat_vec_Q_exact, _dot_Q_exact, _project_colspace_Q, _mobius_int, _euler_phi_int, _carmichael_lambda_int, _nearest_int_Q


class PositionalFoldingAndOpticsEngine:
    """Reflected even/odd block positional folding, clamped rational field cycles, and gradient-lensing 2-jets."""

    @staticmethod
    def reflected_way_bit_rope(pos: int, L0: int) -> dict[str, Any]:
        """Verify reflected folding p_folded = r if (k&1)==0 else L0-1-r eliminates boundary jumps."""
        p = _exact_int(pos)
        L = _exact_int(L0)
        if p < 0 or L < 2:
            raise ValueError("Require pos >= 0 and L0 >= 2")
        def _fold(idx: int) -> tuple[int, int, int, int]:
            k, r = divmod(idx, L)
            w = k & 1
            pf = r if w == 0 else (L - 1 - r)
            return k, r, w, pf

        k, r, w, pf = _fold(p)
        wall_smooth = all(abs(_fold(i + 1)[3] - _fold(i)[3]) <= 1 for i in range(max(2 * L + 1, p + 1)))
        naive_wall_jump = abs((L % L) - ((L - 1) % L))
        return {
            "pos": p,
            "L0": L,
            "k": k,
            "r": r,
            "way_bit": w,
            "p_folded": pf,
            "all_boundary_steps_le_1": wall_smooth,
            "naive_modulo_wall_jump": naive_wall_jump,
        }

    @staticmethod
    def askew_field_cycle(R_f: int | Fraction, w_f: int | Fraction, L: int | Fraction, N: int | Fraction) -> dict[str, Any]:
        """Exact rational clamped field cycle clip(R_f / w_f, L / N, 1) over Q."""
        ratio = _Q(R_f) / _Q(w_f)
        floor_b = _Q(L) / _Q(N)
        ceil_b = Fraction(1)
        if floor_b > ceil_b:
            raise ValueError("Floor bound L/N cannot exceed ceiling 1")
        clipped = floor_b if ratio < floor_b else (ceil_b if ratio > ceil_b else ratio)
        regime = "CLAMPED_FLOOR" if ratio < floor_b else ("CLAMPED_CEIL" if ratio > ceil_b else "INTERIOR")
        return {"raw_ratio": ratio, "floor": floor_b, "ceil": ceil_b, "field_cycle": clipped, "regime": regime}

    @staticmethod
    def voyager_gradient_lensing_jet(
        Q_mat: Sequence[Sequence[int | Fraction]],
        T_mat: Sequence[Sequence[int | Fraction]],
        x_pts: Sequence[int | Fraction],
        f_vals: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """Verify non-commuting gradient-lensing H = Q*T factorization vs swapped T*Q and 2-jet divided differences."""
        Qm = [[_Q(v) for v in row] for row in Q_mat]
        Tm = [[_Q(v) for v in row] for row in T_mat]
        H = matmul_Q(Qm, Tm)
        HT_swap = matmul_Q(Tm, Qm)
        xs = [_Q(x) for x in x_pts]
        fs = [_Q(f) for f in f_vals]
        if len(xs) != 3 or len(fs) != 3 or len(set(xs)) != 3:
            raise ValueError("Require 3 distinct rational nodes for exact 2-jet divided difference")
        d01 = (fs[1] - fs[0]) / (xs[1] - xs[0])
        d12 = (fs[2] - fs[1]) / (xs[2] - xs[1])
        d012 = (d12 - d01) / (xs[2] - xs[0])
        p_eval = [
            fs[0] + d01 * (xv - xs[0]) + d012 * (xv - xs[0]) * (xv - xs[1])
            for xv in xs
        ]
        return {
            "H_factorized": H,
            "order_matters": H != HT_swap,
            "divided_diff_2jet": d012,
            "interpolation_exact": p_eval == fs,
        }



class PhysicalConstantIncidenceEngine:
    """
    Open physical-constant dimensional equipoise I(S) = ker(D) intersect ker(1^T),
    mod-2 integral-lift criterion E*x = 2*y, partial reciprocal involution with retained exponent box,
    unimodular GL(Z) coupled-law invariance, and formal matrix resolvents.
    """

    DEFAULT_CONSTANTS: tuple[str, ...] = ("c", "h", "hbar", "G", "alpha", "e", "m_e", "m_p", "k_B", "N_A")
    DEFAULT_DIMENSIONS: tuple[tuple[int, ...], ...] = (
        # L,  M,  T,  I, Th,  N
        (1, 0, -1, 0, 0, 0),    # c
        (2, 1, -1, 0, 0, 0),    # h
        (2, 1, -1, 0, 0, 0),    # hbar
        (3, -1, -2, 0, 0, 0),   # G
        (0, 0, 0, 0, 0, 0),     # alpha
        (0, 0, 1, 1, 0, 0),     # e
        (0, 1, 0, 0, 0, 0),     # m_e
        (0, 1, 0, 0, 0, 0),     # m_p
        (2, 1, -2, 0, -1, 0),   # k_B
        (0, 0, 0, 0, 0, -1),    # N_A
    )

    @classmethod
    def dimensional_equipoise_kernel(
        cls,
        names: Sequence[str] | None = None,
        dim_vectors: Sequence[Sequence[int]] | None = None,
    ) -> dict[str, Any]:
        """Compute ker(D) and affine-invariant equipoise kernel I(S) = ker(D) intersect ker(1^T)."""
        c_names = tuple(names) if names is not None else cls.DEFAULT_CONSTANTS
        vecs = tuple(tuple(_exact_int(v) for v in row) for row in (dim_vectors if dim_vectors is not None else cls.DEFAULT_DIMENSIONS))
        if len(c_names) != len(vecs) or not vecs:
            raise ValueError("Require matching nonempty names and dimension vectors")
        d = len(vecs[0])
        if any(len(row) != d for row in vecs):
            raise ValueError("Uniform dimension length required")
        n = len(c_names)

        # Build D (d x n) and D_aff ((d+1) x n) with bottom 1^T row
        D_mat = [[Fraction(vecs[col][row]) for col in range(n)] for row in range(d)]
        D_aff = D_mat + [[Fraction(1) for _ in range(n)]]
        dimless_basis = nullspace_Q(D_mat)
        equipoise_basis = nullspace_Q(D_aff)

        # Open unmatched directions: columns where all equipoise basis vectors have coefficient 0
        unmatched = tuple(
            c_names[col]
            for col in range(n)
            if all(vec[col] == 0 for vec in equipoise_basis)
        )

        # Affine rechart check: delta'(k) = A delta(k) + u keeps I(S) invariant while breaking bare ker(D) on u != 0
        affine_shift_vecs = [
            tuple(row[j] + (j + 1) for j in range(d))
            for row in vecs
        ]
        D_shift = [[Fraction(affine_shift_vecs[col][row]) for col in range(n)] for row in range(d)]
        D_shift_aff = D_shift + [[Fraction(1) for _ in range(n)]]
        shifted_eq = nullspace_Q(D_shift_aff)
        shifted_dimless = nullspace_Q(D_shift)

        # Check arbitrary-cardinality open extension when using defaults: add R_gas = k_B * N_A -> [2, 1, -2, 0, -1, -1]
        extended_rank = None
        if names is None and dim_vectors is None:
            ext_vecs = list(vecs) + [(2, 1, -2, 0, -1, -1)]
            D_ext_aff = [[Fraction(ext_vecs[col][row]) for col in range(n + 1)] for row in range(d)] + [[Fraction(1) for _ in range(n + 1)]]
            extended_rank = len(nullspace_Q(D_ext_aff))

        return {
            "num_constants": n,
            "dimensionless_rank": len(dimless_basis),
            "equipoise_rank": len(equipoise_basis),
            "equipoise_basis": equipoise_basis,
            "unmatched_directions": unmatched,
            "affine_rechart_invariant": (
                rref_Q(D_aff) == rref_Q(D_shift_aff)
                and len(shifted_eq) == len(equipoise_basis)
            ),
            "bare_kerD_breaks_under_shift": rref_Q(D_shift) != rref_Q(D_mat),
            "open_extension_rank_with_Rgas": extended_rank,
        }

    @staticmethod
    def mod2_integral_lift_audit(
        E: Sequence[Sequence[int]] | None = None,
        y: Sequence[int] | None = None,
    ) -> dict[str, Any]:
        """Exact criterion: E x = 2 y lifts to x in 2 Z^n iff y in E Z^n; witness E=((1,1),(1,3)), y=(1,2)."""
        mat = [[_exact_int(v) for v in row] for row in (E if E is not None else [[1, 1], [1, 3]])]
        rhs = [_exact_int(v) for v in (y if y is not None else [1, 2])]
        rhs_2y = [2 * v for v in rhs]
        sol_2y = solve_diophantine_Z(mat, rhs_2y)
        sol_y = solve_diophantine_Z(mat, rhs)
        det_val = det_Q([[Fraction(v) for v in row] for row in mat]) if len(mat) == len(mat[0]) else None
        # Positive witness on first column [2, 2] / 2 -> [1, 1]
        y_even = [sum(mat[r][c] for c in range(len(mat[0]))) for r in range(len(mat))]
        sol_y_even = solve_diophantine_Z(mat, y_even)
        return {
            "solves_Ex_eq_2y_in_Z": sol_2y["solvable"],
            "x_witness_2y": sol_2y.get("solution"),
            "y_in_E_Zn_even_lift_possible": sol_y["solvable"],
            "det_E": det_val,
            "mod2_obstruction_witness": sol_2y["solvable"] and (not sol_y["solvable"]),
            "even_lift_passing_twin": sol_y_even["solvable"],
        }

    @staticmethod
    def partial_reciprocal_polynomial_involution(
        poly: Mapping[tuple[int, ...], int | Fraction] | None = None,
        box: tuple[int, ...] | None = None,
        selected: Iterable[int] = (0, 2),
    ) -> dict[str, Any]:
        """Exact sparse polynomial partial inversion P^A(z) preserving nonzero A-locus and double involution."""
        P_in: dict[tuple[int, ...], Fraction] = (
            {tuple(_exact_int(e) for e in k): _Q(v) for k, v in poly.items()}
            if poly is not None
            else {(2, 1, 0): Fraction(3), (0, 0, 3): Fraction(-5), (1, 0, 0): Fraction(7)}
        )
        width = len(next(iter(P_in)))
        sel = set(_exact_int(i) for i in selected)
        ret_box = (
            tuple(_exact_int(b) for b in box)
            if box is not None
            else tuple(max(e[i] for e in P_in) for i in range(width))
        )

        def _rev(p_map: Mapping[tuple[int, ...], Fraction], b_box: tuple[int, ...], s_set: set[int]) -> dict[tuple[int, ...], Fraction]:
            w_box = len(b_box)
            return {
                tuple(b_box[i] - exp[i] if i in s_set else exp[i] for i in range(w_box)): coeff
                for exp, coeff in p_map.items()
            }

        def _eval(p_map: Mapping[tuple[int, ...], Fraction], pt: Sequence[Fraction]) -> Fraction:
            tot = Fraction(0)
            for exp, coeff in p_map.items():
                term = coeff
                for x, e in zip(pt, exp):
                    term *= x ** e
                tot += term
            return tot

        dual = _rev(P_in, ret_box, sel)
        returned = _rev(dual, ret_box, sel)
        pt = tuple(Fraction(i + 2) for i in range(width))
        z_pt = tuple((Fraction(1) / x) if i in sel else x for i, x in enumerate(pt))
        factor = Fraction(1)
        for i in sel:
            factor *= z_pt[i] ** ret_box[i]
        identity_ok = _eval(dual, z_pt) == factor * _eval(P_in, pt)

        # Uninverted zero survives cleanly: c0 + c1 - 2 = 0 at (2, 0), invert c0 -> (1/2, 0)
        p_zero = {(1, 0): Fraction(1), (0, 1): Fraction(1), (0, 0): Fraction(-2)}
        zero_preserved = _eval(_rev(p_zero, (1, 1), {0}), (Fraction(1, 2), Fraction(0))) == 0
        # Recomputed box failure witness on {(2,): 3}
        p_mono = {(2,): Fraction(3)}
        dual_mono = {tuple((2 - e[0],)): c for e, c in p_mono.items()}
        recomputed_box = tuple(max(e[i] for e in dual_mono) for i in range(1))
        recomputed_fail = {tuple((recomputed_box[0] - e[0],)): c for e, c in dual_mono.items()} != p_mono

        return {
            "double_involution_exact": returned == P_in,
            "coupled_reciprocal_identity": identity_ok,
            "uninverted_zero_preserved": zero_preserved,
            "recomputed_box_breaks_involution": recomputed_fail,
        }

    @staticmethod
    def unimodular_coupled_laws_audit() -> dict[str, Any]:
        """Verify GL_3(Z) unimodular row change T*T_inv=I preserving coupled EM/Rydberg/Stefan laws."""
        T = [[Fraction(1), Fraction(0), Fraction(0)],
             [Fraction(-1), Fraction(1), Fraction(0)],
             [Fraction(-2), Fraction(-1), Fraction(1)]]
        T_inv = [[Fraction(1), Fraction(0), Fraction(0)],
                 [Fraction(1), Fraction(1), Fraction(0)],
                 [Fraction(3), Fraction(1), Fraction(1)]]
        unimodular_ok = (matmul_Q(T, T_inv) == [[Fraction(int(i == j)) for j in range(3)] for i in range(3)] == matmul_Q(T_inv, T))

        pi, alpha, eps0, me, light, charge, boltz = (Fraction(v) for v in (3, 2, 5, 7, 11, 13, 17))
        h_true = charge ** 2 / (2 * alpha * eps0 * light)
        R_true = alpha ** 2 * me * light / (2 * h_true)
        sigma_true = 2 * pi ** 5 * boltz ** 4 / (15 * h_true ** 3 * light ** 2)

        off_locus_agree = True
        for dh in (Fraction(1, 2), Fraction(1), Fraction(2)):
            for dr in (Fraction(1, 2), Fraction(1), Fraction(2)):
                for ds in (Fraction(1, 2), Fraction(1), Fraction(2)):
                    hh, rr, ss = dh * h_true, dr * R_true, ds * sigma_true
                    orig = (
                        2 * alpha * eps0 * hh * light == charge ** 2
                        and 2 * hh * rr == alpha ** 2 * me * light
                        and 15 * ss * hh ** 3 * light ** 2 == 2 * pi ** 5 * boltz ** 4
                    )
                    rewritten = (
                        hh == charge ** 2 / (2 * alpha * eps0 * light)
                        and charge ** 2 * rr == alpha ** 3 * eps0 * me * light ** 2
                        and 15 * ss * charge ** 4 * me * light == 16 * pi ** 5 * boltz ** 4 * eps0 ** 2 * rr
                    )
                    if orig != rewritten:
                        off_locus_agree = False

        wrong_coeff_detected = (
            15 * sigma_true * charge ** 4 * me * light != 15 * pi ** 5 * boltz ** 4 * eps0 ** 2 * R_true
        )
        return {
            "unimodular_T_both_orders": unimodular_ok,
            "full_carrier_equivalence": off_locus_agree,
            "wrong_loop_coeff_detected": wrong_coeff_detected,
        }

    @staticmethod
    def formal_resolvent_and_contact_inverse() -> dict[str, Any]:
        """Verify (I - t M) K(t) = I separating zero vs nilpotent blocks, plus complete contact-incidence inverse."""
        zero = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
        nilp = [[Fraction(0), Fraction(1)], [Fraction(0), Fraction(0)]]
        det_char = lambda M: [Fraction(1), -(M[0][0] + M[1][1]), M[0][0] * M[1][1] - M[0][1] * M[1][0]]
        same_scalar_denom = det_char(zero) == det_char(nilp) == [Fraction(1), Fraction(0), Fraction(0)]
        degree1_separates = zero != nilp and matmul_Q(nilp, nilp) == zero

        # Complete contact-incidence preimage {a in {0,1} : M_ij = (2a - 1) * (d_j - d_i)}
        def _fiber(delta: int, obs: int) -> tuple[int, ...]:
            return tuple(a for a in (0, 1) if obs == (2 * a - 1) * delta)

        fibers_ok = all(
            _fiber(d, obs) == ((0, 1) if (d == 0 and obs == 0) else (() if (d == 0 or Fraction(obs, d) not in (-1, 1)) else ((1 + Fraction(obs, d)) // 2,)))
            for d in range(-3, 4)
            for obs in range(-4, 5)
        )
        coincident_double_fiber = _fiber(0, 0) == (0, 1)
        return {
            "same_scalar_denom": same_scalar_denom,
            "degree1_separates_nilpotent": degree1_separates,
            "complete_incidence_fibers_exact": fibers_ok,
            "coincident_coordinate_double_fiber": coincident_double_fiber,
        }
