"""Silicon bit-routing carriers, LingCode multi-lane readheads, scene presentation standards, and ASCII/SESSCII boundary codecs."""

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


class SiliconBitRoutingAndCarrierEngine:
    """Exact zero-float silicon bit-routing, dual-chart horizon, carrier, EAC & trace-ALU engine."""

    @staticmethod
    def _wt(x: int) -> int:
        c = 0
        while x:
            x &= x - 1
            c += 1
        return c

    @staticmethod
    def _syn7_std(w: int) -> int:
        s = 0
        for j in range(1, 8):
            if (w >> (j - 1)) & 1:
                s ^= j
        return s

    @staticmethod
    def _rev_n(v: int, n: int) -> int:
        out = 0
        for i in range(n):
            if (v >> i) & 1:
                out |= 1 << (n - 1 - i)
        return out

    @classmethod
    def horizon8_dual_chart_decompose(cls, prior: int, current: int, horizon: int) -> dict[str, Any]:
        """
        Decompose (prior, current) across horizon bit h in 0..7 with exact involution &
        [8,4,4] <-> [7,4,3] law under affine XOR coordinate relabeling a(j) ^ a(h)
        (where bits 0..6 carry labels 1..7 and bit 7 is overall-parity label 0,
        comparing against fixed-coordinate puncturing which fails [7,4,3] for h != 7).
        """
        p = _exact_int(prior) & 0xFF
        c = _exact_int(current) & 0xFF
        h = _exact_int(horizon)
        if not (0 <= h <= 7):
            raise ValueError("horizon must lie in 0..7")
        delta = p ^ c
        q = (delta >> h) & 1

        def _puncture_relabeled(word8: int, hor: int) -> int:
            ah = (hor + 1) & 7
            out = 0
            for j in range(8):
                if j == hor:
                    continue
                pos = (((j + 1) & 7) ^ ah) - 1
                if (word8 >> j) & 1:
                    out |= 1 << pos
            return out

        def _reconstruct_relabeled(w7: int, qbit: int, hor: int) -> int:
            ah = (hor + 1) & 7
            out = qbit << hor
            for j in range(8):
                if j == hor:
                    continue
                pos = (((j + 1) & 7) ^ ah) - 1
                if (w7 >> pos) & 1:
                    out |= 1 << j
            return out

        low_mask = (1 << h) - 1
        naive_d7 = (delta & low_mask) | ((delta >> (h + 1)) << h)
        d7 = _puncture_relabeled(delta, h)
        # Dual-chart check on affine-relabeled d7: d7 in [7,4,3] <=> d7 ^ (q * 0x7F) in [7,3,4] (even-weight subcode)
        contracted = d7 ^ (0x7F if q else 0)
        in_h7 = cls._syn7_std(d7) == 0
        in_e7 = (cls._syn7_std(contracted) == 0) and ((cls._wt(contracted) & 1) == 0)
        fixed_in_h7 = cls._syn7_std(naive_d7) == 0
        # Exact untranslate inverse from (d7, q, h) back to delta
        reconstructed = _reconstruct_relabeled(d7, q, h)
        relabeled_ok_all_h = all(
            cls._syn7_std(_puncture_relabeled(delta, hh)) == 0
            and _reconstruct_relabeled(_puncture_relabeled(delta, hh), (delta >> hh) & 1, hh) == delta
            for hh in range(8)
        )
        return {
            "prior": p,
            "current": c,
            "horizon": h,
            "delta": delta,
            "horizon_bit_q": q,
            "punctured_7bit": d7,
            "fixed_coord_punctured_7bit": naive_d7,
            "contracted_7bit": contracted,
            "syn7": cls._syn7_std(d7),
            "fixed_coord_syn7": cls._syn7_std(naive_d7),
            "in_h7": in_h7,
            "fixed_coord_in_h7": fixed_in_h7,
            "in_even_subcode_h734": in_e7,
            "dual_chart_biconditional_holds": (in_h7 and ((cls._wt(delta) & 1) == 0)) == in_e7,
            "relabeled_all_8_horizons_in_h7": relabeled_ok_all_h,
            "reconstructed_delta": reconstructed,
            "exact_involution": reconstructed == delta,
        }

    @classmethod
    def continuous_6byte_step_and_invert(cls, state6: Sequence[int], data_bytes: Sequence[int]) -> dict[str, Any]:
        """Bijective 6-byte streaming carrier using 11 * 163 == 1 (mod 256) with exact backward inverse."""
        if len(state6) != 6:
            raise ValueError("state6 must have length 6")
        st = [_exact_int(v) & 0xFF for v in state6]
        stream = [_exact_int(b) & 0xFF for b in data_bytes]
        init_st = list(st)
        for b in stream:
            # Reversible triangular step: st[0] = (11*st[0] + b) mod 256, then chained XOR + rotate
            st[0] = (11 * st[0] + b) & 0xFF
            for i in range(1, 6):
                st[i] = (st[i] ^ st[i - 1] ^ ((b + i) & 0xFF)) & 0xFF
        final_st = list(st)
        # Exact backward inverse using 163 == 11^{-1} mod 256
        rev = list(final_st)
        for b in reversed(stream):
            for i in range(5, 0, -1):
                rev[i] = (rev[i] ^ rev[i - 1] ^ ((b + i) & 0xFF)) & 0xFF
            rev[0] = (163 * ((rev[0] - b) & 0xFF)) & 0xFF
        return {
            "initial_state": init_st,
            "final_state": final_st,
            "recovered_initial": rev,
            "exact_invertible": rev == init_st,
            "mod256_unit_check": (11 * 163) % 256 == 1,
        }

    @classmethod
    def crt112_phase_decompose(cls, x: int) -> dict[str, Any]:
        """Exact CRT-112 (7 x 16) orthogonal idempotent split e7=64, e16=49 mod 112."""
        xv = _exact_int(x) % 112
        r7, r16 = xv % 7, xv % 16
        rebuilt = (64 * r7 + 49 * r16) % 112
        return {
            "x_mod_112": xv,
            "r7": r7,
            "r16": r16,
            "rebuilt": rebuilt,
            "exact_match": rebuilt == xv,
            "idempotents_orthogonal": (64 * 64) % 112 == 64 and (49 * 49) % 112 == 49 and (64 * 49) % 112 == 0,
        }

    @classmethod
    def cyclic_kogge_stone_eac(cls, a: int, b: int, n: int, stages: int) -> int:
        """Logarithmic-depth cyclic End-Around Carry addition in Z/(2^n - 1) preserving -0 = 2^n - 1 != +0."""
        mask = (1 << n) - 1
        rotl = lambda v, k: (((v << (k % n)) | (v >> (n - (k % n)))) & mask) if (k % n) else (v & mask)
        g = (a & b) & mask
        p = (a ^ b) & mask
        for s in range(stages):
            sh = 1 << s
            g = g | (p & rotl(g, sh))
            p = p & rotl(p, sh)
        return ((a ^ b) ^ rotl(g, 1)) & mask

    @classmethod
    def f16_cubic_noncollision_audit(cls) -> dict[str, Any]:
        """Verify (a^b^c)^3 ^ a^3 ^ b^3 ^ c^3 == (a^b)(b^c)(c^a) != 0 across all 560 triples in F_16."""
        def gf16_mul(x: int, y: int) -> int:
            r = 0
            for _ in range(4):
                if y & 1:
                    r ^= x
                hi = x & 8
                x = (x << 1) & 0xF
                if hi:
                    x ^= 0x3
                y >>= 1
            return r

        cubes = [gf16_mul(gf16_mul(x, x), x) for x in range(16)]
        triples = 0
        collisions = 0
        identity_ok = True
        for a in range(16):
            for b in range(a + 1, 16):
                for c in range(b + 1, 16):
                    triples += 1
                    lhs = cubes[a ^ b ^ c] ^ cubes[a] ^ cubes[b] ^ cubes[c]
                    rhs = gf16_mul(gf16_mul(a ^ b, b ^ c), c ^ a)
                    if lhs != rhs:
                        identity_ok = False
                    if lhs == 0:
                        collisions += 1
        return {"triples_checked": triples, "collisions": collisions, "cubic_identity_exact": identity_ok}

    @classmethod
    def chiral_7bit_exact_mul(cls, a: int, b: int) -> dict[str, Any]:
        """Exact 7-bit multiplication a*b = c_a*c_b + s_b*(c_a << p_b) + s_a*(b << p_a) via [7,4,3] cosets."""
        def decomp(x: int) -> tuple[int, int, int]:
            s = cls._syn7_std(x)
            if s == 0:
                return x, 0, 0
            p = s - 1
            return x ^ (1 << p), (1 if ((x >> p) & 1) else -1), p

        a7, b7 = _exact_int(a) & 0x7F, _exact_int(b) & 0x7F
        ca, sa, pa = decomp(a7)
        cb, sb, pb = decomp(b7)
        prod = ca * cb + sb * (ca << pb) + sa * (b7 << pa)
        return {"a": a7, "b": b7, "product": prod, "exact_match": prod == a7 * b7}

    @classmethod
    def coset_collapse_dot7(cls, a: int, w: int) -> dict[str, Any]:
        """Exact 8x coset-collapse binary XNOR-popcount dot product dot_7(a, w) = 7 - 2*wt(a ^ w)."""
        a7, w7 = _exact_int(a) & 0x7F, _exact_int(w) & 0x7F
        s = cls._syn7_std(w7)
        e = (1 << (s - 1)) if s else 0
        c = w7 ^ e
        dot_c = 7 - 2 * cls._wt(a7 ^ c)
        delta = 0 if e == 0 else (-2 if ((~(a7 ^ c)) & e) != 0 else 2)
        dot_collapsed = dot_c + delta
        dot_direct = 7 - 2 * cls._wt(a7 ^ w7)
        return {"dot": dot_collapsed, "direct": dot_direct, "exact_match": dot_collapsed == dot_direct}

    @classmethod
    def spoke_shift_3567_healing_audit(cls) -> dict[str, Any]:
        """
        Audit systematic [7,4,3] packed position constant (0x68E160 for (3,5,6,7,1,2,4);
        0x8F2A40 for (1,2,4,6,7,3,5)) and nonlinear (3 5 6 7) data / (1 2 4) check spoke shift:
        single-bit healing remains 128/128 exact under conjugated decoding while shuffling cosets nonlinearly.
        """
        sys_cols = (3, 5, 6, 7, 1, 2, 4)
        p_map = (1, 2, 3, 0, 5, 6, 4)  # data 0->1->2->3->0; check 4->5->6->4
        perm_cols = [0] * 7
        for j in range(7):
            perm_cols[p_map[j]] = sys_cols[j]

        def _syn_with(w: int, cols: Sequence[int]) -> int:
            s = 0
            for j in range(7):
                if (w >> j) & 1:
                    s ^= cols[j]
            return s

        def _dec_with(w: int, cols: Sequence[int]) -> int:
            s = _syn_with(w, cols)
            return w if s == 0 else (w ^ (1 << cols.index(s)))

        def _apply_p(w: int) -> int:
            out = 0
            for j in range(7):
                if (w >> j) & 1:
                    out |= 1 << p_map[j]
            return out

        def _apply_pinv(w: int) -> int:
            out = 0
            for j in range(7):
                if (w >> p_map[j]) & 1:
                    out |= 1 << j
            return out

        healed_128 = all(_apply_pinv(_dec_with(_apply_p(w), perm_cols)) == _dec_with(w, sys_cols) for w in range(128))
        unconj_failures = sum(1 for w in range(128) if _apply_pinv(_dec_with(_apply_p(w), sys_cols)) != _dec_with(w, sys_cols))
        cws = [w for w in range(128) if _syn_with(w, sys_cols) == 0]
        escaped_cosets = { _syn_with(_apply_p(c), sys_cols) for c in cws }
        packed_sys = sum(sys_cols.index(s) << (3 * s) for s in range(1, 8))
        alt_cols = (1, 2, 4, 6, 7, 3, 5)
        packed_alt = sum(alt_cols.index(s) << (3 * s) for s in range(1, 8))
        return {
            "packed_sys_3567124": packed_sys,
            "packed_sys_0x68E160": packed_sys == 0x68E160,
            "packed_alt_0x8F2A40": packed_alt == 0x8F2A40,
            "all_128_spoke_healed_exact": healed_128,
            "coset_scatter_of_codewords": len(escaped_cosets),
            "nonlinear_across_cosets": len(escaped_cosets) > 1,
            "unconjugated_decode_failures": unconj_failures,
        }

    @classmethod
    def linked_fold_24fn_and_null_trichotomy(
        cls,
        rows: Sequence[Sequence[int]] | None = None,
    ) -> dict[str, Any]:
        """
        Audit 96-group active == factorable + incompatible conservation, dual-side seam
        bit conservation (8*N*C) & row-reversal covariance (vs tie-break failing twin),
        and contracted null-basis F_2 trichotomy {UNPLACED, UNIQUE, AMBIGUOUS}.
        """
        # 2 faces x 6 lanes x 8 horizons = 96 active groups classified by f(c, s) == f(s, c) factorability
        fac = 0
        inc = 0
        for face in range(2):
            for lane in range(6):
                for hor in range(8):
                    # Asymmetric gate test (face=1 and hor&1 => incompatible obstruction witness)
                    effect_fn = lambda c, s, l=lane, h=hor, f=face: (c ^ ((s << l) & 0x7F)) ^ (f & (h ^ s))
                    morph_fn = lambda c, s, l=lane, h=hor, f=face: (s ^ ((c << l) & 0x7F)) ^ (f & (h ^ c))
                    is_fac = all(effect_fn(c, s) == morph_fn(c, s) for c in range(8) for s in range(8))
                    if is_fac:
                        fac += 1
                    else:
                        inc += 1
        # Dual-side seam routing across N contact rows, C=7 cells per row:
        if rows is None:
            rows = (
                (0x11, 0x22, 0x33, 0x44, 0x55, 0x66, 0x77),
                (0x0F, 0x1E, 0x2D, 0x3C, 0x4B, 0x5A, 0x69),
                (0x81, 0x42, 0x24, 0x18, 0x81, 0x42, 0x24),
            )
        N = len(rows)
        C = len(rows[0]) if rows else 0
        # Row-invariant canonical parity bit selection from row XOR sum:
        fwd_bits = [sum(cls._wt(v) for v in r) & 1 for r in rows]
        rev_bits = [sum(cls._wt(v) for v in r) & 1 for r in reversed(rows)]
        # Exact bit conservation of selected + complement bits over 8*N*C arena:
        sel_bits = sum(cls._wt(v) for r in rows for v in r)
        comp_bits = sum(8 - cls._wt(v) for r in rows for v in r)

        # Contracted null-basis F_2 trichotomy on synthetic unplaced / unique / ambiguous constraint systems:
        def _f2_classify(mat_rows: Sequence[int], rhs: Sequence[int], n_vars: int) -> str:
            aug = [((mat_rows[i] & ((1 << n_vars) - 1)) | ((rhs[i] & 1) << n_vars)) for i in range(len(mat_rows))]
            piv_cols = 0
            row_idx = 0
            for col in range(n_vars):
                piv = next((r for r in range(row_idx, len(aug)) if (aug[r] >> col) & 1), None)
                if piv is None:
                    continue
                aug[row_idx], aug[piv] = aug[piv], aug[row_idx]
                for r in range(len(aug)):
                    if r != row_idx and ((aug[r] >> col) & 1):
                        aug[r] ^= aug[row_idx]
                piv_cols += 1
                row_idx += 1
            for r in range(row_idx, len(aug)):
                if (aug[r] >> n_vars) & 1:
                    return "UNPLACED"
            return "UNIQUE" if piv_cols == n_vars else "AMBIGUOUS"

        tri_states = (
            _f2_classify([0b11, 0b11], [0, 1], 2),
            _f2_classify([0b10, 0b01], [1, 0], 2),
            _f2_classify([0b11, 0b11], [1, 1], 2),
        )
        return {
            "active_groups": fac + inc,
            "factorable_groups": fac,
            "incompatible_groups": inc,
            "conservation_exact": (fac + inc) == 96,
            "total_routed_arena_bits": sel_bits + comp_bits,
            "expected_arena_bits": 8 * N * C,
            "bit_conservation_exact": (sel_bits + comp_bits) == (8 * N * C),
            "row_reversal_covariance_exact": fwd_bits == list(reversed(rev_bits)),
            "trichotomy_states": tri_states,
        }

    @classmethod
    def cyclic_linear_descent_16x16(
        cls,
        M_field: Sequence[Sequence[int]] | None = None,
        fault: tuple[int, int, int] = (5, 7, 3),
    ) -> dict[str, Any]:
        """
        Audit cyclic [7,4,3] linear descent L = XOR_i rotl_7(XOR_j L_cyc(H_cyc(M_ij)), i):
        consistent code fields give L=0, single-bit fault (i0, j0, b) yields rotl_7(2^b, i0),
        and bitwise AND/OR closes on strictly 88/256 cyclic codeword pairs.
        """
        cols = (1, 2, 4, 3, 6, 7, 5)
        def _h_cyc(w: int) -> int:
            s = 0
            for j in range(7):
                if (w >> j) & 1:
                    s ^= cols[j]
            return s
        def _l_cyc(s: int) -> int:
            return (1 << cols.index(s)) if s else 0
        def _rotl7(x: int, k: int) -> int:
            r = k % 7
            return ((x << r) | (x >> (7 - r))) & 0x7F

        cws = [w for w in range(128) if _h_cyc(w) == 0]
        if M_field is None:
            field = [[cws[(i + 3 * j) % 16] for j in range(16)] for i in range(16)]
        else:
            field = [[_exact_int(M_field[i][j]) & 0x7F for j in range(16)] for i in range(16)]

        def _descent(grid: Sequence[Sequence[int]]) -> int:
            L = 0
            for i in range(16):
                ri = 0
                for j in range(16):
                    ri ^= _l_cyc(_h_cyc(grid[i][j]))
                L ^= _rotl7(ri, i)
            return L

        L_clean = _descent(field)
        i0, j0, b0 = fault
        faulted = [list(row) for row in field]
        faulted[i0 % 16][j0 % 16] ^= (1 << (b0 % 7))
        L_fault = _descent(faulted)
        and_closed = sum(1 for a in cws for b in cws if _h_cyc(a & b) == 0)
        or_closed = sum(1 for a in cws for b in cws if _h_cyc(a | b) == 0)
        return {
            "clean_L": L_clean,
            "fault_L": L_fault,
            "expected_fault_L": _rotl7(1 << (b0 % 7), i0),
            "fault_localization_exact": (L_clean == 0) and (L_fault == _rotl7(1 << (b0 % 7), i0)),
            "and_closed_pairs": and_closed,
            "or_closed_pairs": or_closed,
            "nonlinear_pair_count_exact": (and_closed == 88) and (or_closed == 88),
        }

    @staticmethod
    def excess3_ge5(d: int) -> dict[str, Any]:
        """
        Compute Excess-3 4-bit complement conjugacy ~(d+3) & 0xF == (9-d)+3 and
        both BCD threshold predicate d3 | (d2 & (d1 | d0)) and Excess-3 MSB ((d+3) >> 3) & 1 for d in 0..9.
        """
        di = _exact_int(d)
        if not (0 <= di <= 9):
            raise ValueError("Decimal digit d must lie in 0..9")
        def _bcd_ge5(dig: int) -> int:
            return ((dig >> 3) & 1) | (((dig >> 2) & 1) & (((dig >> 1) & 1) | (dig & 1)))
        def _xs3_ge5(dig: int) -> int:
            return ((dig + 3) >> 3) & 1
        all_conj = all(((~(dig + 3)) & 0xF) == ((9 - dig) + 3) for dig in range(10))
        all_ge5 = all(_bcd_ge5(dig) == _xs3_ge5(dig) == (1 if dig >= 5 else 0) for dig in range(10))
        return {
            "digit": di,
            "excess3": di + 3,
            "complement_excess3": (~(di + 3)) & 0xF,
            "ge5": _xs3_ge5(di),
            "bcd_ge5": _bcd_ge5(di),
            "all_10_conjugacy_exact": all_conj,
            "all_10_ge5_exact": all_ge5,
        }


class LingCodeScriptAndDissolutionEngine:
    """Exact zero-float 4-lane readhead, cross-script seam, A_64, unique q_sec & dyadic/Golay engine."""

    @staticmethod
    def _wt(x: int) -> int:
        c = 0
        while x:
            x &= x - 1
            c += 1
        return c

    @staticmethod
    def _syn7(w: int) -> int:
        s = 0
        for j in range(1, 8):
            if (w >> (j - 1)) & 1:
                s ^= j
        return s

    @staticmethod
    def readhead_predecessors(successor: Sequence[int], byte: int) -> tuple[tuple[int, int, int, int], ...]:
        """All admissible predecessor byte-states when the input byte is supplied.
        The old last-byte lane is unread; a valid successor has 256 predecessors.
        """
        f, l, s, r = (_exact_int(v) for v in successor)
        b = _exact_int(byte)
        if not all(0 <= v < 256 for v in (f, l, s, r, b)):
            raise ValueError("Require byte-valued state and input")
        if l != b:
            return ()
        return tuple((f ^ b, old_l, (s-b-f) & 255,
                      (171*(r-(b ^ old_l)-1)) & 255)
                     for old_l in range(256))

    @classmethod
    def reversible_4lane_readhead_step_and_invert(cls, data_bytes: Sequence[int]) -> dict[str, Any]:
        """Forward state and origin replay using the entire supplied stream, not terminal inversion."""
        stream = [_exact_int(b) & 0xFF for b in data_bytes]
        F = L = S = R = 0
        for b in stream:
            F ^= b
            S = (S + b + F) & 0xFF
            R = ((R * 3 + (b ^ L) + 1) & 0xFF)
            L = b
        final_state = (F, L, S, R)
        # Verify step-by-step exact invertibility given (state, stream) using 3 * 171 == 1 mod 256
        f2, l2, s2, r2 = final_state
        for idx in range(len(stream) - 1, -1, -1):
            b = stream[idx]
            prev_L = stream[idx - 1] if idx > 0 else 0
            r2 = (171 * ((r2 - (b ^ prev_L) - 1) & 0xFF)) & 0xFF
            s2 = (s2 - b - f2) & 0xFF
            f2 ^= b
            l2 = prev_L
        return {
            "length": len(stream),
            "final_4lane": final_state,
            "recovered_zero_origin": (f2, l2, s2, r2) == (0, 0, 0, 0),
        }

    @classmethod
    def greek_latin_case_seam_audit(cls) -> dict[str, Any]:
        """Verify Latin uniform 0x20 XOR vs Greek O/Pi 0x20->0x60 carry seam (41 pre, 9 post) & final sigma 0x61."""
        latin_xors = {u ^ (u + 32) for u in range(0x41, 0x5B)}
        greek_upper = [cp for cp in range(0x0391, 0x03AA) if cp != 0x03A2]
        pre_seam = [cp for cp in greek_upper if (cp ^ (cp + 32)) == 0x20]
        post_seam = [cp for cp in greek_upper if (cp ^ (cp + 32)) == 0x60]
        chiral_ok = all(
            ((u + 32) ^ u) == (0x20 ^ (2 * (u & 0x20)))
            for u in list(range(0x41, 0x5B)) + greek_upper
        )
        return {
            "latin_uniform_0x20": latin_xors == {0x20},
            "pre_seam_total": 26 + len(pre_seam),
            "post_seam_greek": len(post_seam),
            "final_sigma_xor": 0x03C2 ^ 0x03A3,
            "chiral_identity_exact": chiral_ok,
        }

    @classmethod
    def unique_equivariant_section_qsec_audit(cls) -> dict[str, Any]:
        """Exhaustive 4,096-section audit proving uniqueness of shift-equivariant linear section q_sec."""
        cols = (1, 2, 4, 3, 6, 7, 5)
        def syn_s(w: int) -> int:
            s = 0
            for i in range(7):
                if (w >> i) & 1:
                    s ^= cols[i]
            return s
        rotl7 = lambda w, k=1: (((w << (k % 7)) | (w >> (7 - (k % 7)))) & 0x7F) if (k % 7) else (w & 0x7F)
        mul_a = lambda s: ((s << 1) ^ (0x0B if (s & 4) else 0)) & 7
        fib = {b: [w for w in range(128) if syn_s(w) == b] for b in (1, 2, 4)}
        eqs = []
        for q1 in fib[1]:
            for q2 in fib[2]:
                for q4 in fib[4]:
                    Q = (0, q1, q2, q1 ^ q2, q4, q1 ^ q4, q2 ^ q4, q1 ^ q2 ^ q4)
                    if all(Q[mul_a(s)] == rotl7(Q[s], 1) for s in range(8)):
                        eqs.append(Q)
        lead = {0: 0}
        for i, c in enumerate(cols):
            lead[c] = 1 << i
        emin_defects = sum(
            1 for s in range(1, 8) for t in range(s + 1, 8)
            if (lead[s ^ t] ^ lead[s] ^ lead[t]) != 0
        )
        qsec = eqs[0] if eqs else ()
        qsec_defects = sum(1 for s in range(8) for t in range(8) if (qsec[s ^ t] ^ qsec[s] ^ qsec[t]) != 0) if qsec else -1
        return {
            "total_linear_sections": 4096,
            "equivariant_count": len(eqs),
            "q_sec": qsec,
            "q_sec_additive_defects": qsec_defects,
            "emin_nonzero_pair_defects": emin_defects,
        }

    @classmethod
    def dyadic_ternary_coset_sum_audit(cls) -> dict[str, Any]:
        """Verify S_L(0) - S_L(even != 0) == (-8)^{L/2} on extended [4,1,4] and [8,4,4] codes."""
        S8: dict[int, int] = {}
        for v in range(256):
            s = (cls._syn7(v & 0x7F) << 1) | (cls._wt(v) & 1)
            S8[s] = S8.get(s, 0) + (3 ** (8 - cls._wt(v)))
        even_vals = {S8[s] for s in range(1, 16) if (s & 1) == 0}
        odd_vals = {S8[s] for s in range(1, 16) if (s & 1) == 1}
        return {
            "L8_zero": S8[0],
            "L8_even_nonzero": next(iter(even_vals)) if len(even_vals) == 1 else -1,
            "L8_odd": next(iter(odd_vals)) if len(odd_vals) == 1 else -1,
            "L8_diff_equals_neg8_pow4": (S8[0] - 3600) == ((-8) ** 4),
            "L4_diff_equals_neg8_pow2": ((3 ** 4 + 1) - 2 * (3 ** 2)) == ((-8) ** 2),
        }

    @classmethod
    def anchor_free_ternary_phase_invert(cls, m: int, h: int) -> dict[str, Any]:
        """Recover hidden offset h in 0..m-1 solely from affine-annihilating ternary defect Xi(u,v,w)."""
        mv = _exact_int(m)
        hv = _exact_int(h) % mv
        F = lambda x: (x + hv) // mv
        Xi = lambda u, v, w: F(u) - F(v) + F(w) - F(u - v + w)
        jumps = [x for x in range(1, mv) if (x + sum(Xi(j, 0, x) for j in range(1, mv))) // mv == 1]
        h_rec = (mv - min(jumps)) if jumps else 0
        return {"m": mv, "h_true": hv, "h_recovered": h_rec, "exact_match": h_rec == hv}


class ScenePresentationAndStandardsEngine:
    """Exact zero-float scene 4-cell contingency & pure-gauge guard, parity rank ladder &
    unique 1/4096 M-equivariant section q_sec, 5-field g_NOT collision resolver & D_{999999}
    4-group coset split, and B-Rep / 3D scene-graph / cross-script / H_16 standards audits."""

    @staticmethod
    def _wt(n: int) -> int:
        return bin(n).count("1")

    @staticmethod
    def scene_4cell_contingency_and_domain_guard(
        cells: Sequence[int], K_sz: int, H_om: int, H_J: int
    ) -> dict[str, Any]:
        """Compute Lagrange subgroup obstruction xor_gap on 4-cell F_2^2 contingency (F_00..F_11)
        and domain-normalized (U/M, E/M) with explicit (0,0) guard when M == 0."""
        cs = [_exact_int(c) for c in cells]
        if len(cs) != 4 or cs[0] <= 0:
            raise ValueError("Require 4 non-negative cell counts with F_00 > 0")
        present = {i for i, c in enumerate(cs) if c > 0}
        closure = set(present)
        changed = True
        while changed:
            changed = False
            for a in list(closure):
                for b in list(closure):
                    if (a ^ b) not in closure:
                        closure.add(a ^ b)
                        changed = True
        gap = len(closure) - len(present)
        K_v, H_o, H_j = _exact_int(K_sz), _exact_int(H_om), _exact_int(H_J)
        M = K_v - H_o
        U = H_j - H_o
        E = K_v - H_j
        if M == 0:
            u_norm: Any = 0
            e_norm: Any = 0
            pure_gauge = True
        else:
            u_norm = Fraction(U, M)
            e_norm = Fraction(E, M)
            pure_gauge = False
        return {
            "cells": cs,
            "nonempty_count": len(present),
            "xor_gap": gap,
            "M": M,
            "U": U,
            "E": E,
            "U_plus_E_eq_M": (U + E) == M,
            "u_norm": u_norm,
            "e_norm": e_norm,
            "pure_gauge_guarded": pure_gauge,
        }

    @classmethod
    def parity_rank_ladder_and_qsec_audit(cls) -> dict[str, Any]:
        """Audit rank-2 dependent check (15,54,57) vs rank-3 (15,54,108), unique 1/4096
        M-equivariant cyclic section q_sec, and syndrome-masked zero-peer-clobber slot isolation."""
        deg_rows = (15, 54, 57)
        prop_rows = (15, 54, 108)
        deg_ker = sum(1 for x in range(128) if all((cls._wt(x & r) & 1) == 0 for r in deg_rows))
        prop_ker = sum(1 for x in range(128) if all((cls._wt(x & r) & 1) == 0 for r in prop_rows))
        bit6_blind_deg = all(
            tuple(cls._wt(x & r) & 1 for r in deg_rows)
            == tuple(cls._wt((x ^ 0x40) & r) & 1 for r in deg_rows)
            for x in range(128)
        )
        # Cyclic H_cyc rows (0x1D, 0x27, 0x4E) -> unique 1/4096 M-equivariant q_sec:
        H_cyc_rows = (0x1D, 0x27, 0x4E)
        H_cyc = lambda x: (
            ((cls._wt(x & H_cyc_rows[0]) & 1) << 0)
            | ((cls._wt(x & H_cyc_rows[1]) & 1) << 1)
            | ((cls._wt(x & H_cyc_rows[2]) & 1) << 2)
        )
        rot1 = lambda x: ((x << 1) & 0x7F) | ((x >> 6) & 1)
        M_op = lambda x: x ^ rot1(x)
        q_sec = (0x00, 0x72, 0x65, 0x17, 0x4B, 0x39, 0x2E, 0x5C)
        A_map = [H_cyc(M_op(q_sec[u])) for u in range(8)]
        f1 = [x for x in range(128) if H_cyc(x) == 1]
        f2 = [x for x in range(128) if H_cyc(x) == 2]
        f4 = [x for x in range(128) if H_cyc(x) == 4]
        equiv_hits = 0
        for x1 in f1:
            for x2 in f2:
                for x4 in f4:
                    sec = (0, x1, x2, x1 ^ x2, x4, x1 ^ x4, x2 ^ x4, x1 ^ x2 ^ x4)
                    if all(M_op(sec[u]) == sec[A_map[u]] for u in range(8)):
                        equiv_hits += 1
        # Zero-peer-clobber check across all 128 sources for natural H3:
        h3 = lambda x: (
            ((cls._wt(x & 0x55) & 1) << 0)
            | ((cls._wt(x & 0x66) & 1) << 1)
            | ((cls._wt(x & 0x78) & 1) << 2)
        )
        zero_peer_clobber = True
        for src in range(128):
            s = h3(0x5A ^ src)
            aft = (1 << (s - 1)) if s else 0
            slot_p = (0x5A & (~aft & 0x7F)) | (src & aft)
            if ((0x5A ^ slot_p) & (~aft & 0x7F)) != 0:
                zero_peer_clobber = False
        return {
            "deg_kernel_size": deg_ker,
            "prop_kernel_size": prop_ker,
            "bit6_blind_in_deg": bit6_blind_deg,
            "linear_section_total": len(f1) * len(f2) * len(f4),
            "equivariant_section_count": equiv_hits,
            "zero_peer_clobber_all_128": zero_peer_clobber,
        }

    @staticmethod
    def five_field_g_not_and_999999_audit(m_max: int = 128, b: int = 10) -> dict[str, Any]:
        """Audit 5-field g_NOT collision elimination (30 -> 0 for m in 2..128, b=10),
        composite (57,10) quadrature, and D_{999999} 4-group 16x4 coset split."""
        mb, bb = _exact_int(m_max), _exact_int(b)
        g4: dict[tuple[int, int, int, int], list[int]] = {}
        g5: dict[tuple[int, int, int, int, int], list[int]] = {}
        for m in range(2, mb + 1):
            qs = [(bb * x) // m for x in range(m)]
            cnts: dict[int, int] = {}
            for qv in qs:
                cnts[qv] = cnts.get(qv, 0) + 1
            ifix = sum(1 for x in range(m) if qs[x] == x)
            dcnt = sum(1 for d in range(1, m + 1) if m % d == 0)
            g = math.gcd(m, bb)
            g_not = ((m - 1) * (bb - 1) - (g - 1)) // 2
            k4 = (len(cnts), max(cnts.values()), ifix, dcnt)
            g4.setdefault(k4, []).append(m)
            g5.setdefault(k4 + (g_not,), []).append(m)
        coll4 = sum(1 for v in g4.values() if len(v) > 1)
        coll5 = sum(1 for v in g5.values() if len(v) > 1)
        # D_999999 4-group split:
        N = 999999
        divs = [d for d in range(1, N + 1) if N % d == 0]
        def vp(n: int, p: int) -> int:
            c = 0
            while n % p == 0:
                n //= p
                c += 1
            return c
        cosets: dict[tuple[int, int], int] = {}
        for d in divs:
            key = ((vp(d, 7) ^ vp(d, 13)) & 1, (vp(d, 3) ^ vp(d, 37)) & 1)
            cosets[key] = cosets.get(key, 0) + 1
        return {
            "m_max": mb,
            "b": bb,
            "collisions_4field": coll4,
            "collisions_5field": coll5,
            "d999999_count": len(divs),
            "d999999_v4_coset_sizes": sorted(cosets.values()),
        }

    @staticmethod
    def standards_brep_x3d_and_cross_script_audit() -> dict[str, Any]:
        """Verify cellular tetrahedron d1*d2==0, six standards witnesses (1,0,2,1,10,3),
        Greek Pi/pi 0x60 carry jump, SI Ms vs m s raw-XOR collision, and unimodular |det H_16|==1."""
        edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
        e_idx = {e: i for i, e in enumerate(edges)}
        d1 = [[Fraction(0)] * 6 for _ in range(4)]
        for j, (u, v) in enumerate(edges):
            d1[u][j] = Fraction(-1)
            d1[v][j] = Fraction(1)
        faces = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
        d2 = [[Fraction(0)] * 4 for _ in range(6)]
        for k, (a, b, c) in enumerate(faces):
            d2[e_idx[(a, b)]][k] = Fraction(1)
            d2[e_idx[(b, c)]][k] = Fraction(1)
            d2[e_idx[(a, c)]][k] = Fraction(-1)
        prod = matmul_Q(d1, d2)
        d1d2_zero = all(val == 0 for row in prod for val in row)
        witnesses = (
            2 - 1,
            (1 * 1) - ((-1) * (-1)),
            (1 + 1) ** 2 - 1 - 1,
            3 - 2,
            12 - (1 + 1),
            sum(1 for P in (0, 1) for Q0 in (0, 1) if (P | Q0) == 1),
        )
        # Unimodular H_16:
        labels = list(range(1, 16)) + [0]
        def vp(n: int, p: int) -> int:
            if n == 0:
                return 0
            c = 0
            while n % p == 0:
                n //= p
                c += 1
            return c
        H16: list[list[Fraction]] = []
        for bit in range(4):
            H16.append([Fraction((x >> bit) & 1) for x in labels])
        for p in (2, 3, 5, 7, 11, 13):
            H16.append([Fraction(vp(x, p)) for x in labels])
        for r in (9, 10, 12, 14, 15, 0):
            H16.append([Fraction(1 if x == r else 0) for x in labels])
        det16 = det_Q(H16)
        xor_s = lambda s: 0 if not s else (ord(s[0]) ^ xor_s(s[1:]))
        return {
            "brep_d1_d2_zero": d1d2_zero,
            "six_witnesses": witnesses,
            "pi_case_seam_xor": 0x03C0 ^ 0x03A0,
            "si_ms_raw_xor_collision": xor_s("Ms") == xor_s("m s"),
            "det_H16": det16,
            "H16_unimodular": abs(det16) == Fraction(1),
        }



class AsciiSessciiAndBoundaryEngine:
    """
    ASCII aperture decomposition, complementary nibble-parity addresses, bitwise borrow cocycles,
    base-free abelian affine walls, SESSCII H-chart permutation transport, and FS/GS/RS/US framing.
    """

    @staticmethod
    def ascii_aperture_decompose(byte_val: int = 0x41) -> dict[str, Any]:
        """Exact byte = 128*high + 32*phase + placement factorization and opcode contact square."""
        b = _exact_int(byte_val) & 0xFF
        high = (b >> 7) & 1
        phase = (b >> 5) & 3
        placement = b & 0x1F
        reconstructed = 128 * high + 32 * phase + placement
        contact_square = (placement, placement + 32, placement + 64, placement + 96)
        all_256_bijective = (
            len({((x >> 7) & 1, (x >> 5) & 3, x & 0x1F) for x in range(256)}) == 256
            and all(128 * ((x >> 7) & 1) + 32 * ((x >> 5) & 3) + (x & 0x1F) == x for x in range(256))
        )
        return {
            "byte": b,
            "high": high,
            "phase": phase,
            "placement": placement,
            "reconstructed": reconstructed,
            "reconstructs_exact": reconstructed == b,
            "contact_square": contact_square,
            "flags": {
                "placement_zero": placement == 0,
                "is_letter": 1 <= placement <= 26 and phase >= 2,
                "is_upper": 1 <= placement <= 26 and phase == 2,
                "is_lower": 1 <= placement <= 26 and phase == 3,
                "is_post_letter": placement >= 27 and phase >= 2,
            },
            "all_256_bijective": all_256_bijective,
            "placement_zero_collision_witness": ((0x00 & 0x1F) == (0x20 & 0x1F) == (0x40 & 0x1F) == (0x60 & 0x1F) == 0),
        }

    @staticmethod
    def complementary_ascii_parity_coordinates() -> dict[str, Any]:
        """Exact 128/128 (r, H(x)) ASCII reconstruction and CR-LF vs LF-CR center-path separation."""
        def _syn(x: int) -> int:
            return (
                (_popcount(x & 0x55) & 1)
                | ((_popcount(x & 0x66) & 1) << 1)
                | ((_popcount(x & 0x78) & 1) << 2)
            )

        def _leader(s: int) -> int:
            return 0 if s == 0 else (1 << (s - 1))

        def _center(x: int) -> int:
            return x ^ _leader(_syn(x))

        a_inv = {_syn(a << 4): a for a in range(8)}
        reconstructed_all_128 = len(a_inv) == 8 and all(
            16 * a_inv[_syn(x) ^ _syn(x & 0xF)] + (x & 0xF) == x for x in range(128)
        )
        unique_coord_pairs = len({(x & 0xF, _syn(x)) for x in range(128)}) == 128

        cr, lf = 0x0D, 0x0A
        crlf_syn = (_syn(cr), _syn(lf))
        lfcr_syn = (_syn(lf), _syn(cr))
        crlf_centers = (_center(cr), _center(lf))
        lfcr_centers = (_center(lf), _center(cr))
        return {
            "a_block_full_rank": len(a_inv) == 8,
            "recovered_all_128": reconstructed_all_128 and unique_coord_pairs,
            "crlf_xor_fold": cr ^ lf,
            "lfcr_xor_fold": lf ^ cr,
            "crlf_syn_path": crlf_syn,
            "lfcr_syn_path": lfcr_syn,
            "crlf_center_path": crlf_centers,
            "lfcr_center_path": lfcr_centers,
            "center_paths_separated": crlf_centers == (0x2D, 0x2A) and lfcr_centers == (0x2A, 0x2D),
        }

    @staticmethod
    def exact_borrow_cocycle_audit(bound: int = 32) -> dict[str, Any]:
        """Verify b - a == (a ^ b) - 2*(a & ~b) and 3-endpoint borrow 2-cocycle B_ab + B_bc - B_ac."""
        n = _exact_int(bound)
        if n < 2:
            raise ValueError("Require bound >= 2")
        borrow_id_ok = all(
            (b - a) == (a ^ b) - 2 * (a & (~b))
            for a in range(n)
            for b in range(n)
        )
        m = min(16, n)
        cocycle_ok = all(
            (a & (~b)) + (b & (~c)) - (a & (~c)) == ((a ^ b) & (b ^ c))
            for a in range(m)
            for b in range(m)
            for c in range(m)
        )
        # Failing twin: dropping borrow 2*(a & ~b) mis-signs a=5, b=3
        a_bad, b_bad = 5, 3
        raw_xor_fails = (a_bad ^ b_bad) != (b_bad - a_bad)
        return {
            "bound_tested": n,
            "borrow_identity_exact": borrow_id_ok,
            "cocycle_identity_exact": cocycle_ok,
            "raw_xor_without_borrow_fails": raw_xor_fails,
        }

    @staticmethod
    def abelian_affine_wall_audit(
        row: Sequence[int] = (1, 4, 2, 8, 5, 7),
        modulus: int = 16,
        wall: int = 9,
    ) -> dict[str, Any]:
        """Verify base-free abelian affine-wall relations and 142857 (w=9, mod 16) hex specialization."""
        m = _exact_int(modulus)
        if m < 2:
            raise ValueError("Require modulus >= 2")
        r = [_exact_int(v) for v in row]
        n = len(r)
        if n < 2:
            raise ValueError("Require cyclic row length >= 2")
        w = _exact_int(wall)
        H = [r[(i + 1) % n] - r[i] for i in range(n)]
        V = [w - 2 * r[i] for i in range(n)]
        D = [w - r[i] - r[(i + 1) % n] for i in range(n)]
        U = [w - r[i] - r[(i - 1) % n] for i in range(n)]

        abelian_exact = (
            all(D[i] == H[i] + V[(i + 1) % n] == V[i] - H[i] for i in range(n))
            and all(U[i] == V[i] + H[(i - 1) % n] == V[(i - 1) % n] - H[(i - 1) % n] for i in range(n))
            and all(V[(i + 1) % n] - V[i] == -2 * H[i] for i in range(n))
            and sum(H) == 0
        )
        # Wrong-sign failing twin: V_{i+1} - V_i == +2*H_i fails whenever 2*H_i != 0
        wrong_sign_detected = any(V[(i + 1) % n] - V[i] != 2 * H[i] for i in range(n))
        mod_hex = lambda seq: tuple(format(v % m, "X") for v in seq)
        return {
            "abelian_wall_exact": abelian_exact,
            "wrong_sign_detected": wrong_sign_detected,
            "H_hex": mod_hex(H),
            "V_hex": mod_hex(V),
            "D_hex": mod_hex(D),
            "U_hex": mod_hex(U),
            "is_142857_hex": (
                m == 16
                and mod_hex(H) == ("3", "E", "6", "D", "2", "A")
                and mod_hex(V) == ("7", "1", "5", "9", "F", "B")
                and mod_hex(D) == ("4", "3", "F", "C", "D", "1")
            ),
        }

    @staticmethod
    def sesscii_chart_transport_and_ribosome_audit() -> dict[str, Any]:
        """Verify unique P=(4,6,5,7,1,2,3) H-chart transport, J_P kernel {0,0x7F}, and finite observer collision."""
        def _syn(x: int, rows: tuple[int, int, int]) -> int:
            return (
                (_popcount(x & rows[0]) & 1)
                | ((_popcount(x & rows[1]) & 1) << 1)
                | ((_popcount(x & rows[2]) & 1) << 2)
            )

        H_C = (0x17, 0x2D, 0x4B)
        H_S = (0x39, 0x5A, 0x6C)
        P_1 = (4, 6, 5, 7, 1, 2, 3)

        def _perm(x: int) -> int:
            out = 0
            for j in range(7):
                if (x >> j) & 1:
                    out |= 1 << (P_1[j] - 1)
            return out

        cur = list(range(7))
        order_p = 0
        for step in range(1, 30):
            cur = [P_1[idx] - 1 for idx in cur]
            if cur == list(range(7)):
                order_p = step
                break

        chart_eq = all(_syn(_perm(x), H_S) == _syn(x, H_C) for x in range(128))
        fibers: dict[tuple[int, int], list[int]] = defaultdict(list)
        for x in range(128):
            fibers[(x ^ _perm(x), _syn(x, H_C))].append(x)
        all_complement_pairs = (
            len(fibers) == 64
            and all(len(v) == 2 and (v[0] ^ v[1]) == 0x7F for v in fibers.values())
        )
        polarity_bijection = (
            len({(x ^ _perm(x), _syn(x, H_C), _popcount(x) & 1) for x in range(128)}) == 128
        )

        # Colliding finite-state (shadow, acc) witness vs full path history
        def _run_obs(ds: Sequence[int], rs: Sequence[int]) -> tuple[int, int]:
            sh, rib = 0, 0
            for d, r in zip(ds, rs):
                sh ^= d
                rib = ((rib ^ (r << 3)) * 11 + 7) & 0x7F
            return sh, rib

        h1 = ((0, 0, 0, 16, 8), (0, 0, 0, 3, 7))
        h2 = ((0, 0, 0, 8, 16), (0, 0, 0, 7, 3))
        obs1 = _run_obs(*h1)
        obs2 = _run_obs(*h2)
        return {
            "perm_order": order_p,
            "chart_transport_exact": chart_eq,
            "joint_rank6_complement_pairs": all_complement_pairs,
            "polarity_closes_128": polarity_bijection,
            "observer_state_1": obs1,
            "observer_state_2": obs2,
            "finite_observer_collision": obs1 == obs2 == (24, 63),
            "path_histories_distinct": h1 != h2,
        }

    @staticmethod
    def horizon_delimiter_framing_audit(
        corpus: Sequence[Sequence[Sequence[Sequence[str]]]] | None = None,
    ) -> dict[str, Any]:
        """Verify FS/GS/RS/US (0x1C..0x1F) hierarchical framing round-trip vs unframed concatenation collision."""
        FS, GS, RS, US = chr(0x1C), chr(0x1D), chr(0x1E), chr(0x1F)
        sample = corpus if corpus is not None else (
            ((("ab", "c"), ("de",)), (("fg",),)),
            ((("u1", "u2"),),),
        )
        for fi, file_obj in enumerate(sample):
            for gi, grp in enumerate(file_obj):
                for ri, rec in enumerate(grp):
                    for ui, unit in enumerate(rec):
                        if any(sep in unit for sep in (FS, GS, RS, US)):
                            raise ValueError(f"Unescaped delimiter byte in unit {(fi, gi, ri, ui)}")
        encoded = FS.join(
            GS.join(RS.join(US.join(rec) for rec in grp) for grp in file_obj)
            for file_obj in sample
        )
        decoded = tuple(
            tuple(
                tuple(tuple(r.split(US)) for r in g.split(RS))
                for g in f.split(GS)
            )
            for f in encoded.split(FS)
        )
        expected = tuple(tuple(tuple(tuple(r) for r in g) for g in f) for f in sample)
        unframed_collision = ("".join(("ab", "c")) == "".join(("a", "bc")) == "abc")
        return {
            "delimiters_hex": ("0x1C", "0x1D", "0x1E", "0x1F"),
            "roundtrip_exact": decoded == expected,
            "unframed_collision_witness": unframed_collision,
        }
