"""Pure-order inversion uniqueness, carry-bounce moments, carry matrices, Collatz affine transport, and compactification obstructions."""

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

from .algebra_and_geometry import HomologyStabilizerAndIdealEngine
from .incidence_and_codes import CyclotomicTransducerAndNumberEngine

class PureOrderCarryBounceAndWalshEngine:
    """Exact zero-float pure-order 1:1 inversion uniqueness vs radix carrier bias,
    all-length dual-base (2,3) carry-bounce moments, closed-form binary-character carry spectrum,
    dual-form Gamma_m, dynamic signed-zero role swap, all-a run-deadness, central CRT contact,
    and recursive 3-adic lifts."""

    @staticmethod
    def _wt(n: int) -> int:
        return bin(n).count("1")

    @staticmethod
    def _s3(n: int) -> int:
        s = 0
        while n > 0:
            s += n % 3
            n //= 3
        return s

    @classmethod
    def pure_order_1to1_vs_carrier_audit(cls, N: int, mult: int = 3, shift: int = 1) -> dict[str, Any]:
        """Compute exact downward inversion counts Inv^{down}(x) and ranks for
        f(x) = (mult*x + shift)//2 (odd) / (x//2) (even) on 1..2N, plus radix carrier collapse."""
        n_val = _exact_int(N)
        m_val = _exact_int(mult)
        q_val = _exact_int(shift)
        if n_val < 1:
            raise ValueError("N must be >= 1")

        def fn(x: int) -> int:
            return (m_val * x + q_val) // 2 if (x & 1) else (x // 2)

        y_max = 2 * max(fn(x) for x in range(1, 2 * n_val + 1)) + 4
        fvals = [0] + [fn(y) for y in range(1, y_max + 1)]
        invs: list[int] = []
        odd_ranks: list[int] = []
        for x in range(1, 2 * n_val + 1):
            fx = fvals[x]
            invs.append(sum(1 for y in range(x + 1, y_max + 1) if fvals[y] < fx))
            if x & 1:
                odd_ranks.append(sum(1 for y in range(1, y_max + 1) if fvals[y] < fx))
        odds_128 = [2 * k + 1 for k in range(128)]
        return {
            "N": n_val,
            "mult": m_val,
            "shift": q_val,
            "inv_sum": sum(invs),
            "target_N_sq": n_val * n_val,
            "matches_N_sq": sum(invs) == n_val * n_val,
            "odd_rank_injective": len(set(odd_ranks)) == n_val,
            "carrier_128_s2_classes": len({cls._wt(x) for x in odds_128}),
            "carrier_128_s3_classes": len({cls._s3(x) for x in odds_128}),
            "carrier_128_joint_classes": len({(cls._wt(x), cls._s3(x)) for x in odds_128}),
        }

    @classmethod
    def dual_base_carry_bounce_moments(cls, b_bits: int = 5, t_trits: int = 4) -> dict[str, Any]:
        """Verify exact all-length moments of d_2(m) = s_2(3m) - s_2(m) over odd b-bit integers
        and d_3(n) = s_3(2n) - s_3(n) over t-trit integers."""
        b = _exact_int(b_bits)
        t = _exact_int(t_trits)
        if b < 3 or t < 1:
            raise ValueError("Require b_bits >= 3 and t_trits >= 1")
        lo2, hi2 = (1 << (b - 1)) + 1, 1 << b
        odds = list(range(lo2, hi2, 2))
        d2s = [cls._wt(3 * m) - cls._wt(m) for m in odds]
        mean2_obs = Fraction(sum(d2s), len(odds))
        var2_obs = Fraction(sum((d - mean2_obs) ** 2 for d in d2s), len(odds))
        mean2_th = Fraction(2, 3) + Fraction((-1) ** (b - 1), 3 * (1 << (b - 3)))
        var2_th = (
            Fraction(b, 3)
            - Fraction((-1) ** b, 9 * (1 << (b - 3)))
            - Fraction(1, 9 * (1 << (2 * b - 6)))
        )

        lo3, hi3 = 3 ** (t - 1), 3 ** t
        d3s = [cls._s3(2 * n) - cls._s3(n) for n in range(lo3, hi3)]
        mean3_obs = Fraction(sum(d3s), hi3 - lo3)
        var3_obs = Fraction(sum((d - mean3_obs) ** 2 for d in d3s), hi3 - lo3)
        mean3_th = Fraction(1, 2)
        var3_th = Fraction(2 * t, 3) - Fraction(5, 12)
        return {
            "b_bits": b,
            "t_trits": t,
            "base2_mean": mean2_obs,
            "base2_var": var2_obs,
            "base2_exact": (mean2_obs == mean2_th) and (var2_obs == var2_th),
            "base3_mean": mean3_obs,
            "base3_var": var3_obs,
            "base3_exact": (mean3_obs == mean3_th) and (var3_obs == var3_th),
        }

    @classmethod
    def walsh_affine_carry_spectrum(cls, L: int) -> dict[str, Any]:
        """Compute exact unnormalized binary-character transform of affine carry C(w) over {0,1}^L
        and verify against the closed-form product formula for all 2^L subsets S."""
        nL = _exact_int(L)
        if nL < 1 or nL > 12:
            raise ValueError("Require 1 <= L <= 12")
        W = 1 << nL
        vals: list[int] = []
        for mask in range(W):
            C = 0
            pw = 1
            for j in range(nL):
                bit = (mask >> j) & 1
                C = (3 if bit else 1) * C + bit * pw
                pw <<= 1
            vals.append(C)
        f = vals[:]
        h = 1
        while h < W:
            for i in range(0, W, 2 * h):
                for j in range(i, i + h):
                    u, v = f[j], f[j + h]
                    f[j], f[j + h] = u + v, u - v
            h <<= 1
        closed_ok = True
        for S in range(W):
            pred = 0
            for j in range(nL):
                if (S & ((1 << j) - 1)) != 0:
                    continue
                term = (1 << (2 * j)) * (-1 if ((S >> j) & 1) else 1)
                for i in range(j + 1, nL):
                    term *= -2 if ((S >> i) & 1) else 4
                pred += term
            if f[S] != pred:
                closed_ok = False
                break
        return {
            "L": nL,
            "subset_count": W,
            "zero_mode_sum": f[0],
            "expected_L_4_Lm1": nL * (4 ** (nL - 1)),
            "all_closed_form_exact": closed_ok,
        }

    @classmethod
    def dual_form_gamma_m_and_all_a_deadness(
        cls, m: int, u: int, v: int, a_exp: int = 3, r_ones: int = 6
    ) -> dict[str, Any]:
        """Verify exact dual-form Gamma_m(u,v,h) with carry bit kappa_m(x,y) = ((x%m)+(y%m))//m
        and mandatory -kappa_m(u,v), pointwise base-shear vanishing, and universal all-a run-deadness."""
        mm, uu, vv = _exact_int(m), _exact_int(u), _exact_int(v)
        aa, rr = _exact_int(a_exp), _exact_int(r_ones)
        kap = lambda x, y: ((x % mm) + (y % mm)) // mm
        dual_ok = True
        total = 0
        for h in range(mm):
            lhs = kap(vv, h) - kap(vv, (uu + h) % mm)
            rhs = kap(uu, h) + kap(vv, h) - kap(uu + vv, h) - kap(uu, vv)
            if lhs != rhs:
                dual_ok = False
            total += lhs
        # Pointwise base-shear: when m | v_sh, Gamma_m(u, m*k, h) == 0 AT EVERY h!
        shear_zero = all((kap(mm * 3, h) - kap(mm * 3, (uu + h) % mm)) == 0 for h in range(mm))
        # Universal all-a disjoint-complement run-deadness:
        pow3 = 3 ** aa
        b_a = pow3.bit_length()
        val = pow3 * ((1 << rr) - 1)
        wt_val = cls._wt(val)
        return {
            "m": mm,
            "dual_form_exact": dual_ok,
            "cycle_sum_zero": total == 0,
            "base_shear_pointwise_zero": shear_zero,
            "a_exp": aa,
            "r_ones": rr,
            "threshold_b_a": b_a,
            "s2_3a_mersenne": wt_val,
            "run_dead_exact": (rr >= b_a) and (wt_val == rr),
        }

    @staticmethod
    def central_crt_contact_and_3adic_lift(W: int, M: int, C: int, a_level: int = 2) -> dict[str, Any]:
        """Verify two-sided central modular contact M*r_W - W*r_M + (W-M)*C == W*M*(q_M - q_W),
        recursive 3-adic lift 2^e y' == -1 (mod 3^a -> 3^{a+1}), and midpoint asymmetry."""
        w_v, m_v, c_v = _exact_int(W), _exact_int(M), _exact_int(C)
        mu = w_v - m_v
        qW, rW = divmod(c_v, w_v)
        qM, rM = divmod(c_v, m_v)
        crt_ok = (m_v * rW - w_v * rM + mu * c_v) == (w_v * m_v * (qM - qW))
        # Recursive 3-adic lift for e = 3 (2^3 = 8 == -1 mod 9) from 3^a_level to 3^{a_level+1}:
        a_lv = _exact_int(a_level)
        mod_a = 3 ** a_lv
        mod_next = mod_a * 3
        e_pow = 1 << 3
        y0 = ((-1) * pow(e_pow, -1, mod_a)) % mod_a
        # Unique c in {0,1,2} lifting y0 + c*3^a to mod 3^{a+1}:
        lifted = [y0 + c * mod_a for c in range(3) if (e_pow * (y0 + c * mod_a) + 1) % mod_next == 0]
        return {
            "crt_contact_exact": crt_ok,
            "qW": qW,
            "rW": rW,
            "qM": qM,
            "rM": rM,
            "lifted_3adic_unique": len(lifted) == 1,
            "lifted_y": lifted[0] if lifted else None,
        }


class CollatzCarryMatrixEngine:
    """Exact finite algebraic and spectral laws on run-length carry matrices over Z and Q."""

    @staticmethod
    def carry_matrix_and_weight_law(run_bits: Sequence[int]) -> dict[str, Any]:
        """
        Build A_r = 2P - diag(3^{r_i}) on odd/even run bits r in {0, 1}^m,
        verify det(A_r) == (-1)^{m-1}(2^m - 3^k), solve w^T A_r == mu * e_0^T,
        and verify w^T r == C(r) and rational cycle start x_0 = C(r)/mu.
        """
        r = [_exact_int(b) & 1 for b in run_bits]
        m = len(r)
        if m < 2:
            raise ValueError("Require run length m >= 2")
        k = sum(r)
        mu = (1 << m) - (3 ** k)
        Ar = [
            [
                Fraction(-(3 if r[i] else 1)) if i == j else (Fraction(2) if j == (i + 1) % m else Fraction(0))
                for j in range(m)
            ]
            for i in range(m)
        ]
        det_val = det_Q(Ar)
        sign_m = -1 if ((m - 1) & 1) else 1
        expected_det = Fraction(sign_m * mu)
        # w^T A_r = mu * e_0^T <=> A_r^T w = mu * e_0
        C_r = Fraction(sum(r[j] * (1 << j) * (3 ** sum(r[i] for i in range(j + 1, m))) for j in range(m)))
        w_sol = None
        w_dot_r_exact = None
        x0 = None
        if mu != 0:
            ArT = [[Ar[j][i] for j in range(m)] for i in range(m)]
            rhs = [[Fraction(mu) if i == 0 else Fraction(0)] for i in range(m)]
            w_col = matmul_Q(inv_Q(ArT), rhs)
            w_sol = tuple(row[0] for row in w_col)
            w_dot_r_exact = (sum((w_sol[j] * Fraction(r[j]) for j in range(m)), Fraction(0)) == C_r)
            x0 = C_r / Fraction(mu)
        return {
            "m": m,
            "k": k,
            "mu": mu,
            "det_A_r": det_val,
            "det_formula_exact": det_val == expected_det,
            "C_r": C_r,
            "w_vec": w_sol,
            "w_dot_r_equals_C_r": w_dot_r_exact,
            "rational_cycle_x0": x0,
            "x0_is_integer": (x0 is not None and x0.denominator == 1),
                    }

    @staticmethod
    def unscrambling_and_block_swap_invariance(
        run_a: Sequence[int],
        run_b: Sequence[int],
        s_step: int = 1,
    ) -> dict[str, Any]:
        """
        Verify homogeneous cyclotomic block-swap determinant invariance det(A_{ab}) == det(A_{ba})
        and T_mu(2^{m-s} mod mu) unscrambling residue map (strictly finite algebraic).
        """
        ra = [_exact_int(x) & 1 for x in run_a]
        rb = [_exact_int(x) & 1 for x in run_b]
        r_ab = ra + rb
        r_ba = rb + ra
        ca = CollatzCarryMatrixEngine.carry_matrix_and_weight_law(r_ab)
        cb = CollatzCarryMatrixEngine.carry_matrix_and_weight_law(r_ba)
        m = len(r_ab)
        mu = ca["mu"]
        si = _exact_int(s_step)
        if not (0 <= si <= m):
            raise ValueError("Require 0 <= s_step <= m")
        # T_mu residue unscrambling check when mu > 1:
        unscramble_ok = None
        if mu > 1:
            n_val = pow(2, m - si, mu)
            # One exact Syracuse-mod-mu step on odd residue: (3*u + 1)/2 mod mu if odd else u/2 mod mu
            inv2 = pow(2, -1, mu)
            if (n_val & 1) == 1:
                stepped = ((3 * n_val + 1) * inv2) % mu
            else:
                stepped = (n_val * inv2) % mu
            unscramble_ok = (0 <= stepped < mu)
        return {
            "det_ab": ca["det_A_r"],
            "det_ba": cb["det_A_r"],
            "block_swap_det_invariant": ca["det_A_r"] == cb["det_A_r"],
            "mu": mu,
            "unscrambling_mod_mu_defined": unscramble_ok,
                    }


class CollatzAffineTransportEngine:
    """Constructive 2-adic offset valuation decoder, bounded first-crossing search, two-semigroup separation, and all-splits seam."""

    @staticmethod
    def collatz_offset_decoder_and_first_crossings(K: int = 50) -> dict[str, Any]:
        """Thm 6.1-7.1: exact 2-adic valuation offset decoder & bounded first-crossing obstruction search."""
        k_lim = _exact_int(K)
        if k_lim < 1:
            raise ValueError("K must be >= 1")
        p3 = [1]
        for _ in range(k_lim):
            p3.append(p3[-1] * 3)
        total_candidates = 0
        accepted: list[tuple[int, int, int, int, int]] = []
        peak_k = (0, 0, 0, 0)
        for k in range(1, k_lim + 1):
            M = p3[k]
            L = M.bit_length()
            W = 1 << L
            mu = W - M
            h = [p3[i].bit_length() - 1 for i in range(k)]
            cmin = M - (1 << k)
            cmax = sum((1 << h[i]) * p3[k - 1 - i] for i in range(k))
            k_count = 0
            k_hits = 0
            for d in range(cmax // W + 1):
                lo = max(1, (cmin - W * d + mu - 1) // mu)
                hi = min(W - 1, M - 1 - d, (cmax - W * d) // mu)
                if lo % 2 == 0:
                    lo += 1
                for u in range(lo, hi + 1, 2):
                    k_count += 1
                    C = mu * u + W * d
                    r = C
                    prev = -1
                    for i in range(k):
                        if r <= 0:
                            break
                        j = (r & -r).bit_length() - 1
                        if j <= prev or j > h[i]:
                            break
                        r -= (1 << j) * p3[k - 1 - i]
                        prev = j
                    else:
                        if r == 0:
                            k_hits += 1
                            accepted.append((k, L, u, u + d, C))
            total_candidates += k_count
            if k_count > peak_k[2]:
                peak_k = (k, L, k_count, k_hits)

        # Direct decode + round-trip check on first-crossing '11101100' (u=39, v=38, D=1)
        test_w = (1, 1, 1, 0, 1, 1, 0, 0)
        k_t = sum(test_w)
        C_t = sum(test_w[j] * (1 << j) * (3 ** sum(test_w[j + 1 :])) for j in range(len(test_w)))
        r_d = C_t
        decoded_pos: list[int] = []
        for i in range(k_t):
            j = (r_d & -r_d).bit_length() - 1
            decoded_pos.append(j)
            r_d -= (1 << j) * (3 ** (k_t - 1 - i))
        expected_pos = [idx for idx, b in enumerate(test_w) if b == 1]

        return {
            "K": k_lim,
            "candidate_count": total_candidates,
            "accepted": accepted,
            "sole_unit_only": accepted == [(1, 2, 1, 1, 1)],
            "peak_single_k": peak_k,
            "decoder_round_trip_11101100": decoded_pos == expected_pos and r_d == 0,
        }

    @staticmethod
    def collatz_two_semigroups_all_splits_and_cosets(
        word_a: Sequence[int] = (1, 1, 0, 1),
        word_b: Sequence[int] = (0, 1, 0, 0),
        N_coset: int = 8,
    ) -> dict[str, Any]:
        """Verify <W,M> placement vs <M,mu> descent, all-splits seam, coset weight sums, g(T(6))==6 & -17 cycle."""
        def _word_data(w: Sequence[int]) -> dict[str, int]:
            L = len(w)
            k = sum(_exact_int(b) for b in w)
            W_run, M_run, C_run = 1, 1, 0
            for b in w:
                C_run = (3 if b else 1) * C_run + (W_run if b else 0)
                M_run *= (3 if b else 1)
                W_run *= 2
            mu = W_run - M_run
            u = (-C_run * pow(M_run, -1, W_run)) % W_run
            v = (M_run * u + C_run) // W_run
            D = u - v
            D_neg = (v - M_run) - (u - W_run)
            return {"L": L, "k": k, "W": W_run, "M": M_run, "mu": mu, "C": C_run, "u": u, "v": v, "D": D, "D_neg": D_neg}

        da = _word_data(word_a)
        db = _word_data(word_b)
        dw = _word_data(list(word_a) + list(word_b))
        # Solve v_a + M_a * eta == u_b + W_b * xi with minimal u_w = u_a + W_a * eta
        eta = (dw["u"] - da["u"]) // da["W"]
        xi = (dw["v"] - db["v"]) // db["M"]
        seam_compat = (da["v"] + da["M"] * eta == db["u"] + db["W"] * xi)
        seam_D_exact = dw["D"] == da["D"] + db["D"] + da["mu"] * eta + db["mu"] * xi

        def _in_semigroup(target: int, g1: int, g2: int) -> bool:
            if target < 0 or g1 <= 0 or g2 <= 0:
                return False
            for a in range(target // g1 + 1):
                if (target - a * g1) % g2 == 0:
                    return True
            return False

        # Test word '10' (unit: C=1, W=4, M=3, mu=1, D=0) vs '1100' (C=5, W=16, M=9, mu=7, D=1)
        d_10 = _word_data((1, 0))
        d_1100 = _word_data((1, 1, 0, 0))
        semigroup_sep = (
            (not _in_semigroup(d_10["C"], d_10["W"], d_10["M"]))
            and _in_semigroup(d_10["C"], d_10["M"], d_10["mu"])
            and (not _in_semigroup(d_1100["C"], d_1100["W"], d_1100["M"]))
            and (not _in_semigroup(d_1100["C"], d_1100["M"], d_1100["mu"]))
        )

        # Negative cycle 11110111000: mu=-139, C=2363, r_w=-17
        d_neg = _word_data((1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0))
        neg_cycle_ok = d_neg["mu"] == -139 and d_neg["C"] == 2363 and Fraction(d_neg["C"], d_neg["mu"]) == Fraction(-17)

        # Order-fingerprint counterexample: g(n) = n if n<=2 else 2n on T(6)=3 -> g(T(6)) == 6
        def _T(x: int) -> int:
            return (3 * x + 1) // 2 if x & 1 else x // 2

        def _g(n: int) -> int:
            return n if n <= 2 else 2 * n

        # Extended Hamming coset weight sums for N = 2^r
        n_c = _exact_int(N_coset)
        K_val = (-8) ** (n_c // 2)
        A00 = (4 ** n_c + 2 ** n_c + 2 * (n_c - 1) * K_val) // (2 * n_c)
        A0s = (4 ** n_c + 2 ** n_c - 2 * K_val) // (2 * n_c)
        A1s = (4 ** n_c - 2 ** n_c) // (2 * n_c)

        return {
            "signed_coupling_exact": da["D"] + da["D_neg"] == da["mu"] and db["D"] + db["D_neg"] == db["mu"],
            "all_splits_seam_exact": seam_compat and seam_D_exact,
            "two_semigroup_separation": semigroup_sep,
            "neg_cycle_minus17_exact": neg_cycle_ok,
            "order_fingerprint_fix_6": _g(_T(6)) == 6,
            "coset_weights": (A00, A0s, A1s),
            "coset_total_check": A00 + (n_c - 1) * A0s + n_c * A1s == 4 ** n_c,
                    }


class ResidualTransportAndObstructionEngine:
    """Multi-layer residual transport, semijoin/retraction walls, finite moment barrier checks, SAT fibers, Lie-jets, and Zsigmondy."""

    @staticmethod
    def residual_transport_semijoin_and_retraction_wall() -> dict[str, Any]:
        """Verify D2 D1 - S2 S1 transport, semijoin empty global join, retraction cleave wall & finite moment barriers."""
        S1 = [[Fraction(1), Fraction(1)], [Fraction(0), Fraction(1)]]
        D1 = [[Fraction(1), Fraction(2)], [Fraction(0), Fraction(1)]]
        S2 = [[Fraction(1), Fraction(0)], [Fraction(1), Fraction(1)]]
        D2 = [[Fraction(1), Fraction(0)], [Fraction(1), Fraction(2)]]
        R1 = [[D1[i][j] - S1[i][j] for j in range(2)] for i in range(2)]
        R2 = [[D2[i][j] - S2[i][j] for j in range(2)] for i in range(2)]
        LHS = [[matmul_Q(D2, D1)[i][j] - matmul_Q(S2, S1)[i][j] for j in range(2)] for i in range(2)]
        RHS_a = [[matmul_Q(R2, D1)[i][j] + matmul_Q(S2, R1)[i][j] for j in range(2)] for i in range(2)]
        RHS_b = [[matmul_Q(D2, R1)[i][j] + matmul_Q(R2, S1)[i][j] for j in range(2)] for i in range(2)]
        transport_exact = (LHS == RHS_a == RHS_b)

        # Semijoin x=y, y=z, x!=z on {0, 1}
        rels_xy = {(0, 0), (1, 1)}
        rels_yz = {(0, 0), (1, 1)}
        rels_xz = {(0, 1), (1, 0)}
        pairwise_ok = (len(rels_xy) == 2 and len(rels_yz) == 2 and len(rels_xz) == 2)
        global_join = [(x, y, z) for (x, y) in rels_xy for (y2, z) in rels_yz if y == y2 and (x, z) in rels_xz]

        # Clamped retraction cleave: K=[0,1], R=1, B=1, p(t)=clamp(t,0,1)
        u_ret = Fraction(0)
        R_val = Fraction(1)
        x_step = u_ret - R_val  # -1
        C_p = max(Fraction(0), min(Fraction(1), x_step))  # 0 == u_ret
        delta_p = x_step - C_p  # -1 == -R_val

        # Finite-moment barrier constants: Schur numerator 6*945 - 90^2 = -2430 < 0; raw Hankel positive despite double zeros
        pt81_num = 6 * 945 - 90 * 90
        tv494_hankel2 = det_Q([[Fraction(1), Fraction(1, 6)], [Fraction(1, 6), Fraction(1, 15)]])
        return {
            "operator_transport_exact": transport_exact,
            "semijoin_pairwise_ok_global_empty": pairwise_ok and len(global_join) == 0,
            "sz52_retraction_fixed_but_nonzero_residual": (C_p == u_ret) and (R_val == 1) and (delta_p == -R_val),
            "pt81_negative_schur": pt81_num == -2430 and pt81_num < 0,
            "tv494_positive_raw_hankel": tv494_hankel2 == Fraction(7, 180) and tv494_hankel2 > 0,
        }

    @staticmethod
    def hr2_sat_lie_jet_and_zsygmondy_audit() -> dict[str, Any]:
        """Verify 3-var SAT projective-fiber failure, Grobner Lie-jet stabilization, Zsigmondy m=6 & GL(3,2)xC6 orders."""
        def _clauses(b0: int, b1: int, b2: int) -> tuple[int, int, int]:
            c1 = 1 if (b1 == 0) else 0
            c2 = 1 if (b0 == 0 or b2 == 0) else 0
            c3 = 1 if (b1 == 1 or b2 == 1) else 0
            return (c1, c2, c3)

        def _err(t: tuple[int, int, int]) -> tuple[int, int, int]:
            return (1 - t[0], 1 - t[1], 1 - t[2])

        res_000 = _err(_clauses(0, 0, 0))
        res_100 = _err(_clauses(1, 0, 0))
        sats = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1) if _clauses(a, b, c) == (1, 1, 1)]
        dist1_000 = [s for s in sats if abs(s[0] - 0) + abs(s[1] - 0) + abs(s[2] - 0) == 1]
        dist1_100 = [s for s in sats if abs(s[0] - 1) + abs(s[1] - 0) + abs(s[2] - 0) == 1]

        # Lie-jet Grobner ideal stabilization
        G = HomologyStabilizerAndIdealEngine.grobner_basis_Q([{(2, 0): Fraction(1)}, {(1, 1): Fraction(1)}, {(0, 2): Fraction(1)}])
        jet_vanishes = HomologyStabilizerAndIdealEngine.mp_reduce_Q({(3, 1): Fraction(3), (1, 2): Fraction(5)}, G) == {}

        # Zsigmondy m=6 prime reabsorption: 2^6 - 1 = 63 divides divisors from m=2 (3) and m=3 (7) -> no new prime
        phi_list = [CyclotomicTransducerAndNumberEngine.cyclotomic_poly(d) for d in (1, 2, 3, 6)]
        phi6_at_2 = sum(c * (2 ** i) for i, c in enumerate(phi_list[3]))
        phi2_at_2 = sum(c * (2 ** i) for i, c in enumerate(phi_list[1]))
        # End-around fold modulo 2^6 - 1 = 63
        x_test = 1000
        xf = x_test
        while xf >= 63:
            xf = (xf & 63) + (xf >> 6)
        fold_ok = (xf == x_test % 63)

        # Possible element orders inside GL(3,2) x C6 (GL(3,2) has orders {1,2,3,4,7}; C6 has {1,2,3,6})
        gl32_orders = (1, 2, 3, 4, 7)
        c6_orders = (1, 2, 3, 6)
        product_orders = {math.lcm(a, b) for a in gl32_orders for b in c6_orders}
        return {
            "hr2_equal_residual": res_000 == res_100 == (0, 0, 1),
            "hr2_sats": sats,
            "hr2_dist1_000": dist1_000,
            "hr2_dist1_100": dist1_100,
            "hr2_separated": res_000 == res_100 and dist1_000 == [(0, 0, 1)] and dist1_100 == [],
            "lie_jet_grobner_monics": len(G) == 3 and jet_vanishes,
            "zsygmondy_m6_reabsorbed": phi6_at_2 == 3 == phi2_at_2 and fold_ok,
            "gl32_x_c6_orders": sorted(product_orders),
            "order_8_impossible": 8 not in product_orders,
        }


class HFieldAndTransportEngine:
    """Static continuation flex H(R), directional common-source pressure Pi_u, open vs closed pullback joins, 6-layer aperture separation, and 8-field constructive transport contracts."""

    REQUIRED_CONTRACT_FIELDS: tuple[str, ...] = (
        "source_and_target",
        "map",
        "retained_information",
        "kernel_fiber",
        "law",
        "lift",
        "boundary",
        "consequence",
    )

    @staticmethod
    def validate_transport_contract(contract: Mapping[str, Any], domain: Sequence[Any]) -> dict[str, Any]:
        """Validate structural completeness, exact lift+retained roundtrip, law truth, and boundary scope of an 8-field transport contract."""
        missing = tuple(
            f for f in HFieldAndTransportEngine.REQUIRED_CONTRACT_FIELDS
            if f not in contract or contract[f] is None or (isinstance(contract[f], str) and not contract[f].strip())
        )
        callable_fields = ("map", "retained_information", "law", "lift", "boundary")
        if missing or not all(callable(contract[f]) for f in callable_fields):
            return {
                "valid": False,
                "missing_fields": missing,
                "admissible_checked": 0,
                "boundary_obstruction_count": 0,
                "reconstruction_defect_count": 0,
                "law_defect_count": 0,
                "roundtrip_exact": False,
            }
        map_fn = contract["map"]
        ret_fn = contract["retained_information"]
        law_fn = contract["law"]
        lift_fn = contract["lift"]
        bnd_fn = contract["boundary"]
        defects = 0
        law_defects = 0
        boundary_obstructions = 0
        admissible_checked = 0
        for x in domain:
            y_val = map_fn(x)
            r_val = ret_fn(x)
            in_bnd = bool(bnd_fn(x, y_val, r_val))
            if not in_bnd:
                boundary_obstructions += 1
                continue
            admissible_checked += 1
            if lift_fn(y_val, r_val) != x:
                defects += 1
            if not bool(law_fn(x, y_val, r_val)):
                law_defects += 1
        return {
            "valid": (len(missing) == 0 and defects == 0 and law_defects == 0 and admissible_checked > 0),
            "missing_fields": (),
            "admissible_checked": admissible_checked,
            "boundary_obstruction_count": boundary_obstructions,
            "reconstruction_defect_count": defects,
            "law_defect_count": law_defects,
            "roundtrip_exact": (defects == 0 and admissible_checked > 0),
        }

    @staticmethod
    def h_field_envelope_and_pressure_audit() -> dict[str, Any]:
        """Verify Flex H(R) non-collapse, asymmetric common-source Pi_u, COMMON_SOURCE_OPEN phantom joins vs closed pullbacks, and 6-layer aperture separation."""
        from .kernel import Whole

        # 1. Static continuation Flex H(R) over incidence relation R <= A x B
        rel_pairs = (
            ("a0", "b0"),
            ("a1", "b0"), ("a1", "b1"),
            ("a2", "b1"), ("a2", "b2"), ("a2", "b3"),
            ("a3", "b3"), ("a3", "b4"),
        )
        fibers: dict[str, frozenset[str]] = defaultdict(frozenset)
        for a, b in rel_pairs:
            fibers[a] = fibers[a] | frozenset((b,))
        flex_excess = {a: len(fb) - 1 for a, fb in fibers.items()}
        # a1 and a3 share cardinality 2 (same flex=1) yet disjoint continuations, while a1 & a2 overlap on {"b1"}
        w_rel = Whole.from_tuples(["a", "b"], rel_pairs)
        defect_ab = w_rel.defect_size(["a"], "b")
        scalar_min_card = min(len(fb) for fb in fibers.values())
        envelope_non_collapse = (
            flex_excess["a0"] == 0
            and flex_excess["a1"] == flex_excess["a3"] == 1
            and flex_excess["a2"] == 2
            and len(fibers["a1"] & fibers["a3"]) == 0
            and len(fibers["a1"] & fibers["a2"]) == 1
            and scalar_min_card == 1 < max(len(fb) for fb in fibers.values())
            and defect_ab > 0
        )

        # 2. Directional common-source pressure Pi_u vs transpose Pi_u^T (normalized by outgoing source degree)
        # Forward weighted contact matrix W on 3 sources -> 3 targets (asymmetric out-degrees)
        W = (
            (Fraction(1), Fraction(2), Fraction(0)),
            (Fraction(0), Fraction(1), Fraction(0)),
            (Fraction(1), Fraction(0), Fraction(3)),
        )
        out_deg = [sum(row) for row in W]
        in_deg = [sum(W[r][c] for r in range(3)) for c in range(3)]
        pi_u_fwd = tuple(tuple(W[r][c] / out_deg[r] for c in range(3)) for r in range(3))
        pi_u_rev = tuple(tuple(W[c][r] / in_deg[r] for c in range(3)) for r in range(3))
        asymmetry_norm_sq = sum(
            (pi_u_fwd[r][c] - pi_u_rev[r][c]) ** 2 for r in range(3) for c in range(3)
        )
        # Balanced regular twin where row sums == col sums == 2 and W is symmetric
        W_bal = (
            (Fraction(1), Fraction(1), Fraction(0)),
            (Fraction(1), Fraction(0), Fraction(1)),
            (Fraction(0), Fraction(1), Fraction(1)),
        )
        bal_deg = [sum(row) for row in W_bal]
        bal_in = [sum(W_bal[r][c] for r in range(3)) for c in range(3)]
        bal_fwd = tuple(tuple(W_bal[r][c] / bal_deg[r] for c in range(3)) for r in range(3))
        bal_rev = tuple(tuple(W_bal[c][r] / bal_in[r] for c in range(3)) for r in range(3))
        balanced_zero_asym = sum(
            (bal_fwd[r][c] - bal_rev[r][c]) ** 2 for r in range(3) for c in range(3)
        )

        # 3. COMMON_SOURCE_OPEN pullback failure vs closed pullback via Whole.marginal_vs_joint
        # Full closed triple: (s_full, s_open, branch_left, branch_right) where s_open = s_full % 2 aliases s_full in {0, 2}
        triples_closed = (
            (0, 0, "L0", "R0"),
            (1, 1, "L1", "R1"),
            (2, 0, "L2", "R2"),
        )
        w_closed = Whole.from_tuples(["s_full", "branch_left", "branch_right"], [(r[0], r[2], r[3]) for r in triples_closed])
        closed_res = w_closed.marginal_vs_joint([["s_full", "branch_left"], ["s_full", "branch_right"]])
        w_open = Whole.from_tuples(["s_open", "branch_left", "branch_right"], [(r[1], r[2], r[3]) for r in triples_closed])
        open_res = w_open.marginal_vs_joint([["s_open", "branch_left"], ["s_open", "branch_right"]])

        # 4. Six-layer aperture separation (L0 contact -> L1 pair -> L2 quotient -> L3 flex H -> L4 flux Pi_u -> L5 chart t)
        # Two scenarios share L5 chart clock t=1 and L2 syndrome=0 while diverging on L0 order, L3 flex, and L4 flux
        seq_alpha = {
            "layer_0_contact": ("y0", "y1"),
            "layer_1_pair_diff": 3,
            "layer_2_syndrome": 0,
            "layer_3_flex": flex_excess["a0"],
            "layer_4_flux_asym": balanced_zero_asym,
            "layer_5_chart_t": 1,
        }
        seq_beta = {
            "layer_0_contact": ("y1", "y0"),
            "layer_1_pair_diff": -3,
            "layer_2_syndrome": 0,
            "layer_3_flex": flex_excess["a2"],
            "layer_4_flux_asym": asymmetry_norm_sq,
            "layer_5_chart_t": 1,
        }
        layers_separated = (
            seq_alpha["layer_5_chart_t"] == seq_beta["layer_5_chart_t"]
            and seq_alpha["layer_2_syndrome"] == seq_beta["layer_2_syndrome"]
            and seq_alpha["layer_0_contact"] != seq_beta["layer_0_contact"]
            and seq_alpha["layer_1_pair_diff"] != seq_beta["layer_1_pair_diff"]
            and seq_alpha["layer_3_flex"] < seq_beta["layer_3_flex"]
            and seq_alpha["layer_4_flux_asym"] == 0 < seq_beta["layer_4_flux_asym"]
        )
        return {
            "flex_counts": {a: len(fb) for a, fb in sorted(fibers.items())},
            "flex_excess": flex_excess,
            "envelope_defect_size": defect_ab,
            "envelope_non_collapse": envelope_non_collapse,
            "pi_u_asymmetry_norm_sq": str(asymmetry_norm_sq),
            "balanced_twin_asymmetry_sq": str(balanced_zero_asym),
            "pi_u_directional_separated": asymmetry_norm_sq > 0 and balanced_zero_asym == 0,
            "closed_pullback_lossless": closed_res["is_lossless_decomposition"] and closed_res["phantom_count"] == 0,
            "open_pullback_phantom_count": open_res["phantom_count"],
            "common_source_open_fails_pullback": (not open_res["is_lossless_decomposition"]) and open_res["phantom_count"] == 2,
            "six_layer_aperture_separated": layers_separated,
        }

    @staticmethod
    def transport_contract_audit() -> dict[str, Any]:
        """Validate canonical 8-field transport contracts and reject failing twins missing lift/boundary or violating exact roundtrip."""
        # Exact [7,4,3] single-bit syndrome-coset transport contract over GF(2)^7
        h_rows = (0b1010101, 0b1100110, 0b1111000)

        def _syn7(v: int) -> int:
            return ((_popcount(v & h_rows[0]) & 1) << 0) | ((_popcount(v & h_rows[1]) & 1) << 1) | ((_popcount(v & h_rows[2]) & 1) << 2)

        def _err_vec(s: int) -> int:
            return 0 if s == 0 else (1 << (s - 1))

        # Canonical 8-field contract on centered mod-7 Euclidean transport over [-14, 14] with admissible boundary |x| <= 10
        domain = list(range(-14, 15))
        contract_valid = {
            "source_and_target": "Z_interval_signed -> 7Z_plus_centered_residue",
            "map": lambda x: (x + 3) // 7,
            "retained_information": lambda x: x - 7 * ((x + 3) // 7),
            "kernel_fiber": "7Z_translate_fibers_with_centered_residues_in_-3..3",
            "law": lambda x, y, r: (-3 <= r <= 3) and (7 * y + r == x),
            "lift": lambda y, r: 7 * y + r,
            "boundary": lambda x, y, r: -10 <= x <= 10,
            "consequence": "Exact injective reconstruction inside |x| <= 10 and explicit out-of-scope boundary separation",
        }
        good_res = HFieldAndTransportEngine.validate_transport_contract(contract_valid, domain)

        # Twin 1: missing lift
        no_lift = dict(contract_valid)
        del no_lift["lift"]
        bad_no_lift = HFieldAndTransportEngine.validate_transport_contract(no_lift, domain)

        # Twin 2: missing boundary
        no_bnd = dict(contract_valid)
        del no_bnd["boundary"]
        bad_no_bnd = HFieldAndTransportEngine.validate_transport_contract(no_bnd, domain)

        # Twin 3: unsigned retained_information drops sign and breaks exact lift on negative residues
        broken_roundtrip = dict(contract_valid)
        broken_roundtrip["retained_information"] = lambda x: abs(x - 7 * ((x + 3) // 7))
        bad_roundtrip = HFieldAndTransportEngine.validate_transport_contract(broken_roundtrip, domain)

        # Twin 4: false law claim (claims centered residues satisfy |r| <= 2 instead of |r| <= 3)
        broken_law = dict(contract_valid)
        broken_law["law"] = lambda x, y, r: (-2 <= r <= 2) and (7 * y + r == x)
        bad_law = HFieldAndTransportEngine.validate_transport_contract(broken_law, domain)

        # Also check 7-bit Hamming coset boundary separation: weight-1 corrects uniquely (112 states), weight-2 hits alias obstruction (336)
        codewords = [v for v in range(128) if _syn7(v) == 0]
        w1_exact = sum(1 for c in codewords for i in range(7) if (c ^ (1 << i) ^ _err_vec(_syn7(c ^ (1 << i)))) == c)
        w2_alias = sum(1 for c in codewords for i in range(7) for j in range(i + 1, 7) if (c ^ (1 << i) ^ (1 << j) ^ _err_vec(_syn7(c ^ (1 << i) ^ (1 << j)))) != c)
        return {
            "required_field_count": len(HFieldAndTransportEngine.REQUIRED_CONTRACT_FIELDS),
            "valid_contract_ok": good_res["valid"] and good_res["admissible_checked"] == 21 and good_res["boundary_obstruction_count"] == 8,
            "missing_lift_rejected": (not bad_no_lift["valid"]) and bad_no_lift["missing_fields"] == ("lift",),
            "missing_boundary_rejected": (not bad_no_bnd["valid"]) and bad_no_bnd["missing_fields"] == ("boundary",),
            "broken_roundtrip_rejected": (not bad_roundtrip["valid"]) and bad_roundtrip["reconstruction_defect_count"] > 0,
            "broken_law_rejected": (not bad_law["valid"]) and bad_law["law_defect_count"] > 0,
            "hamming_w1_exact_count": w1_exact,
            "hamming_w2_alias_obstructions": w2_alias,
        }


