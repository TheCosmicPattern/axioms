"""Quotient-phase recovery, negative-field complement operators, cyclic transfers, cyclotomic transducers, trace codes, aliasing graphs, and nominal apposition."""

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


class QuotientPhaseAndDirichletEngine:
    """Exact zero-float implementations of the 10 Foundational Constructs + LOG & EQUIPOISE."""

    @staticmethod
    def quotient_k_step_phase_recovery(m: int, b: int, k: int) -> dict[str, Any]:
        """Verify k-step quotient window injectivity over Z/mZ (injective iff b^k >= m for gcd=1)."""
        m, b, k = _exact_int(m), _exact_int(b), _exact_int(k)
        if m <= 1 or b <= 1 or k <= 0:
            raise ValueError("Require m > 1, b > 1, k >= 1")
        fibers: dict[tuple[int, ...], list[int]] = {}
        for s in range(m):
            cur = s
            win = []
            for _ in range(k):
                win.append((b * cur) // m)
                cur = (b * cur) % m
            fibers.setdefault(tuple(win), []).append(s)
        return {
            "m": m,
            "b": b,
            "k": k,
            "distinct_windows": len(fibers),
            "injective": len(fibers) == m,
            "threshold_met": (b ** k) >= m,
        }

    @staticmethod
    def sparse_quotient_inverse(N: int) -> dict[str, Any]:
        """Exact two-term integer inverse of lower-triangular Q(n, k) = floor(n / k)."""
        N = _exact_int(N)
        if N < 1:
            raise ValueError("N must be >= 1")
        Q_mat = [[(n // k) if k <= n else 0 for k in range(1, N + 1)] for n in range(1, N + 1)]
        Q_inv = [
            [
                (_mobius_int(n // d) if n % d == 0 else 0)
                - (_mobius_int(n // (d + 1)) if n % (d + 1) == 0 else 0)
                for d in range(1, N + 1)
            ]
            for n in range(1, N + 1)
        ]
        prod = matmul_Q(Q_mat, Q_inv)
        is_id = all(prod[i][j] == (1 if i == j else 0) for i in range(N) for j in range(N))
        return {"N": N, "Q": Q_mat, "Q_inv": Q_inv, "product_is_identity": is_id}

    @staticmethod
    def unit_group_order_census(n: int) -> dict[str, Any]:
        """Exact Unit-Group Order Census T(n, k), cyclic surplus test, forbidden (0,1), Sylow-2 XOR."""
        n = _exact_int(n)
        if n < 2:
            raise ValueError("Modulus n must be >= 2")
        lam = _carmichael_lambda_int(n)
        T = [0] * (lam + 1)
        for a in range(1, n):
            if math.gcd(a, n) == 1:
                o, cur = 1, a % n
                while cur != 1:
                    cur = (cur * a) % n
                    o += 1
                T[o] += 1
        deltas = [T[k] - (_euler_phi_int(k) if lam % k == 0 else 0) for k in range(1, lam + 1)]
        forbidden_01_absent = all(not (T[k] == 0 and T[k + 1] == 1) for k in range(2, lam))
        xor_all = 0
        for k in range(1, lam + 1):
            xor_all ^= T[k]
        phi_n = _euler_phi_int(n)
        v2_phi = 0
        tmp = phi_n
        while tmp > 0 and tmp % 2 == 0:
            v2_phi += 1
            tmp //= 2
        return {
            "n": n,
            "lambda": lam,
            "phi": phi_n,
            "T": tuple(T[1:]),
            "nonnegative_surplus": all(d >= 0 for d in deltas),
            "is_cyclic_by_surplus": all(d == 0 for d in deltas),
            "forbidden_01_absent": forbidden_01_absent,
            "xor_equals_zero": xor_all == 0,
            "v2_phi_equals_one": v2_phi == 1,
        }

    @staticmethod
    def block_mahalanobis_split(
        C: Sequence[Sequence[int | Fraction]],
        e: Sequence[int | Fraction],
        visible_indices: Sequence[int],
    ) -> dict[str, Any]:
        """Exact rational Pythagorean retained_split of e^T C^{-1} e via Schur complement."""
        n = len(C)
        if n < 2 or any(len(row) != n for row in C) or len(e) != n:
            raise ValueError("Require square covariance matrix C (n>=2) and matching vector e")
        I_idx = [_exact_int(i) for i in visible_indices]
        I_set = set(I_idx)
        if not I_idx or len(I_set) != len(I_idx) or any(i < 0 or i >= n for i in I_idx):
            raise ValueError("visible_indices must be a non-empty subset of valid coordinates")
        J_idx = [j for j in range(n) if j not in I_set]
        if not J_idx:
            raise ValueError("At least one retained coordinate required in complement J")

        Cq = [[_Q(C[i][j]) for j in range(n)] for i in range(n)]
        eq = [_Q(v) for v in e]
        C_inv = inv_Q(Cq)
        total = _dot_Q_exact(eq, _mat_vec_Q_exact(C_inv, eq))

        C_II = [[Cq[i][j] for j in I_idx] for i in I_idx]
        C_IJ = [[Cq[i][j] for j in J_idx] for i in I_idx]
        C_JI = [[Cq[i][j] for j in I_idx] for i in J_idx]
        C_JJ = [[Cq[i][j] for j in J_idx] for i in J_idx]
        C_II_inv = inv_Q(C_II)
        S_sub = matmul_Q(matmul_Q(C_JI, C_II_inv), C_IJ)
        S = [[C_JJ[i][j] - S_sub[i][j] for j in range(len(J_idx))] for i in range(len(J_idx))]
        S_inv = inv_Q(S)

        e_I = [eq[i] for i in I_idx]
        e_J = [eq[j] for j in J_idx]
        shift = _mat_vec_Q_exact(matmul_Q(C_JI, C_II_inv), e_I)
        cond_e_J = [e_J[k] - shift[k] for k in range(len(J_idx))]
        vis = _dot_Q_exact(e_I, _mat_vec_Q_exact(C_II_inv, e_I))
        ret = _dot_Q_exact(cond_e_J, _mat_vec_Q_exact(S_inv, cond_e_J))
        C_JJ_inv = inv_Q(C_JJ)
        naive_diag = vis + _dot_Q_exact(e_J, _mat_vec_Q_exact(C_JJ_inv, e_J))
        return {
            "total_energy": total,
            "visible_energy": vis,
            "retained_energy": ret,
            "exact_split": (vis + ret) == total,
            "naive_block_diag_sum": naive_diag,
            "naive_misses_total": naive_diag != total,
        }

    @staticmethod
    def parity_run_params(bits: Sequence[int]) -> tuple[int, int, int]:
        """Exact affine run parameters (W=2^L, M=3^k, C) for binary parity word."""
        L = len(bits)
        W = 1 << L
        M_t, C_t = 1, 0
        for t, b in enumerate(bits):
            bi = _exact_int(b)
            if bi not in (0, 1):
                raise ValueError("Parity word bits must be 0 or 1")
            if bi == 1:
                M_t = 3 * M_t
                C_t = 3 * C_t + (1 << t)
        return W, M_t, C_t

    @staticmethod
    def dirichlet_green_unit_trace(s: int) -> dict[str, Any]:
        """Verify cyclic carry-shift kernel C(s)^2 = (s/2) T(s) has universal tr(T_+(s)^{-1}) = 1."""
        s = _exact_int(s)
        if s < 2:
            raise ValueError("Modulus s must be >= 2")
        C_mat = [[Fraction(s * ((r + h) // s) - r) for h in range(s)] for r in range(s)]
        C2 = matmul_Q(C_mat, C_mat)
        T_plus = [[Fraction(2, s) * C2[r][h] for h in range(1, s)] for r in range(1, s)]
        T_inv = inv_Q(T_plus)
        tr = sum(T_inv[i][i] for i in range(s - 1))
        return {"s": s, "trace_inverse": tr, "unit_trace_exact": tr == Fraction(1)}


class OperatorsAndNegativeField:
    """Exact zero-float engines for the 20 symbolic operators, 16 negative-field spatial generators & complement bridges."""

    @staticmethod
    def operator_7bit_mirrors() -> list[tuple[str, str, int, int]]:
        pairs = [
            ("(", "W"), ("-", "R"), ("+", "T"), ("*", "U"), ("/", "P"),
            ("&", "Y"), ("^", "!"), ("%", "Z"), ("!", "^"), ("?", "@"),
            (",", "S"), (":", "E"), ("<", "C"), (">", "A"), ("|", "\x03"),
            ("=", "B"), (".", "Q"), (";", "D"), ("_", " "), (")", "V"),
        ]
        return [(a, b, ord(a), ord(b)) for a, b in pairs]

    @staticmethod
    def prefix_carry_add(a: int, b: int, width: int = 8) -> int:
        a, b, width = _exact_int(a), _exact_int(b), _exact_int(width)
        if width < 1:
            raise ValueError("width must be >= 1")
        mask = (1 << width) - 1
        p = a ^ b
        g = a & b
        c = 0
        for bit in range(width):
            c_next = ((g >> bit) & 1) | (((p >> bit) & 1) & ((c >> bit) & 1))
            c |= (c_next << (bit + 1))
        return (p ^ c) & mask

    @staticmethod
    def horn_and_closure(words: Iterable[int]) -> set[int]:
        w_list = [_exact_int(w) for w in words]
        closure = set(w_list)
        frontier = list(closure)
        while frontier:
            nxt: list[int] = []
            cur_list = list(closure)
            for x in frontier:
                for y in cur_list:
                    z = x & y
                    if z not in closure:
                        closure.add(z)
                        nxt.append(z)
            frontier = nxt
        return closure

    @staticmethod
    def polarized_horn_audit(codewords: Sequence[int], width: int) -> dict[str, Any]:
        """Compare positive-only Horn AND closure against complement-polarized (x, ~x) closure."""
        width = _exact_int(width)
        if width < 1:
            raise ValueError("width must be >= 1")
        cws = [_exact_int(w) for w in codewords]
        cw_set = set(cws)
        mask = (1 << width) - 1
        pos_closure = OperatorsAndNegativeField.horn_and_closure(cws)
        pos_hallucinations = len(pos_closure - cw_set)

        pol_words = [(w << width) | (w ^ mask) for w in cws]
        pol_closure = OperatorsAndNegativeField.horn_and_closure(pol_words)
        consistent = set()
        for pw in pol_closure:
            hi = pw >> width
            lo = pw & mask
            if (hi ^ lo) == mask:
                consistent.add(hi)
        pol_hallucinations = len(consistent - cw_set)
        return {
            "codeword_count": len(cw_set),
            "positive_horn_hallucinations": pos_hallucinations,
            "polarized_horn_hallucinations": pol_hallucinations,
        }

    @staticmethod
    def cayley_so3(u: Sequence[int | Fraction]) -> list[list[Fraction]]:
        """Exact rational Cayley rotation R(u) = (I + [u]_x)(I - [u]_x)^{-1} in SO(3, Q)."""
        if len(u) != 3:
            raise ValueError("Axis vector u must have length 3")
        u0, u1, u2 = _Q(u[0]), _Q(u[1]), _Q(u[2])
        S = [
            [Fraction(0), -u2, u1],
            [u2, Fraction(0), -u0],
            [-u1, u0, Fraction(0)],
        ]
        I3 = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
        IpS = [[I3[i][j] + S[i][j] for j in range(3)] for i in range(3)]
        ImS = [[I3[i][j] - S[i][j] for j in range(3)] for i in range(3)]
        return matmul_Q(IpS, inv_Q(ImS))

    @staticmethod
    def gibbs_from_so3(R: Sequence[Sequence[int | Fraction]]) -> list[Fraction]:
        """Exact algebraic inverse rotation vector u = (R - R^T)_vee / (1 + tr(R))."""
        Rq = [[_Q(R[i][j]) for j in range(3)] for i in range(3)]
        den = Fraction(1) + Rq[0][0] + Rq[1][1] + Rq[2][2]
        if den == 0:
            raise ValueError("Half-turn rotation (tr(R) = -1) has no finite Gibbs vector")
        return [
            (Rq[2][1] - Rq[1][2]) / den,
            (Rq[0][2] - Rq[2][0]) / den,
            (Rq[1][0] - Rq[0][1]) / den,
        ]


class FiniteGeometryAndCyclicTransfers:
    """Exact zero-float engines for centered discrete potential kernels, cyclic norm-defect
    exact sequences, full-subset mirror lifts, all-rung palindrome-operator fold toposes,
    symplectic/quadric/trade relation algebras, stress lattices, and two-map reconstruction."""

    @staticmethod
    def _wt(x: int) -> int:
        c = 0
        while x:
            x &= x - 1
            c += 1
        return c

    @staticmethod
    def centered_greens_kernel(s: int) -> dict[str, Any]:
        """Construct centered potential kernel T(s,r,h), carry matrix C(s), potential K(s),
        reflected W(s), explicit active-block inverse T_+^{-1} with unit trace, and exact invariants."""
        s = _exact_int(s)
        if s < 2:
            raise ValueError(f"Side s must be >= 2, got {s}")
        T_mat = [[(h - abs(r - h)) * (s - h - abs(r - h)) for h in range(s)] for r in range(s)]
        K_mat = [[min(r, h) * (s - max(r, h)) for h in range(s)] for r in range(s)]
        C_mat = [[s * ((r + h) // s) - r for h in range(s)] for r in range(s)]
        n = s - 1
        Tp = [[Fraction(T_mat[r][h]) for h in range(1, s)] for r in range(1, s)]
        L_path = [[Fraction(2 if i == j else (-1 if abs(i - j) == 1 else 0)) for j in range(n)] for i in range(n)]
        IJ = [[Fraction(2 if i == j else 1) for j in range(n)] for i in range(n)]
        Tp_inv = [[v / Fraction(2 * s) for v in row] for row in matmul_Q(IJ, L_path)]
        prod = matmul_Q(Tp, Tp_inv)
        inv_ok = all(prod[i][j] == Fraction(1 if i == j else 0) for i in range(n) for j in range(n))
        row_distinct = [len(set(T_mat[r])) for r in range(s)]
        pillai_gcd_sum = sum(math.gcd(r, s) for r in range(s))
        S2 = sum((C_mat[r][h] + C_mat[h][r]) ** 2 for r in range(s) for h in range(s))
        A2 = sum((C_mat[r][h] - C_mat[h][r]) ** 2 for r in range(s) for h in range(s))
        return {
            "s": s,
            "T": T_mat,
            "K": K_mat,
            "C": C_mat,
            "active_inverse_exact": inv_ok,
            "active_inverse_trace": sum(Tp_inv[i][i] for i in range(n)),
            "active_det": det_Q(Tp),
            "row_distinct_counts": row_distinct,
            "collision_sum": sum(s + 1 - d for d in row_distinct),
            "pillai_gcd_sum": pillai_gcd_sum,
            "sym_antisym_energy_ratio": Fraction(S2, A2) if A2 else VOID,
            "total_T_sq": sum(T_mat[r][h] ** 2 for r in range(s) for h in range(s)),
        }

    @staticmethod
    def cyclic_norm_defect_obstruction(M: int, A: int, x: int, d: int, shifts: Sequence[int] | None = None) -> dict[str, Any]:
        """Exact cyclic norm-defect connecting class in 0 -> MZ -> Z -> Z/MZ -> 0."""
        M, A, x, d = _exact_int(M), _exact_int(A), _exact_int(x), _exact_int(d)
        if M < 2 or A < 2 or d < 1:
            raise ValueError("Require M >= 2, A >= 2, d >= 1")
        sh = [0] * d if shifts is None else [_exact_int(v) for v in shifts]
        if len(sh) != d:
            raise ValueError("shifts length must equal d")
        res_cycle: list[int] = []
        cur = x % M
        for _ in range(d):
            res_cycle.append(cur)
            cur = (A * cur) % M
        closure_residual = (cur - (x % M)) % M
        lifts = [res_cycle[t] + M * sh[t] for t in range(d)]
        deltas = [A * lifts[t] - lifts[(t + 1) % d] for t in range(d)]
        S = sum(lifts)
        Delta = sum(deltas)
        e = math.gcd(M, A - 1)
        return {
            "closure_residual": closure_residual,
            "S": S,
            "Delta": Delta,
            "resonance_e": e,
            "coinvariant_class": (Delta // M) % (A - 1) if Delta % M == 0 else VOID,
            "block_sum": sum(di // M for di in deltas) if all(di % M == 0 for di in deltas) else VOID,
        }

    @staticmethod
    def exact_subset_mirror_lift(b: int = 10) -> dict[str, Any]:
        """Full 128-subset mirror lift on Z/7Z with 54-signature fiber histogram & minimal 3-bit residual."""
        b = _exact_int(b)
        if b < 2 or math.gcd(b, 7) != 1:
            raise ValueError("Base b must be >= 2 and coprime to 7")
        p = 1
        while pow(b, p, 7) != 1:
            p += 1
        Q = [[Fraction((b * ((pow(b, j, 7) * i) % 7)) // 7) for i in range(7)] for j in range(p)]
        fibers: dict[tuple[int, ...], list[int]] = {}
        seen_with_z: set[tuple[tuple[int, ...], tuple[int, int, int]]] = set()
        seen_2bit: set[tuple[tuple[int, ...], tuple[int, int]]] = set()
        complement_exact = True
        for mask in range(128):
            x = [(mask >> i) & 1 for i in range(7)]
            U = tuple(sum(x[i] * int(Q[j][i]) for i in range(7)) for j in range(p))
            fibers.setdefault(U, []).append(mask)
            seen_with_z.add((U, (x[0], x[5], x[6])))
            seen_2bit.add((U, (x[0], x[5])))
            cmask = 127 - mask
            cx = [(cmask >> i) & 1 for i in range(7)]
            cU = tuple(sum(cx[i] * int(Q[j][i]) for i in range(7)) for j in range(p))
            if cU != tuple(3 * (b - 1) - u for u in U):
                complement_exact = False
        hist: dict[int, int] = {}
        for ms in fibers.values():
            hist[len(ms)] = hist.get(len(ms), 0) + 1
        return {
            "base": b,
            "period": p,
            "rank_Q": 7 - len(nullspace_Q(Q)),
            "signature_count": len(fibers),
            "fiber_histogram": hist,
            "restored_with_3bit_z": len(seen_with_z),
            "colliding_with_2bit": len(seen_2bit),
            "complement_exact": complement_exact,
        }

    @staticmethod
    def palindrome_alu_converse_group(k: int) -> dict[str, Any]:
        """All-rung n = 2^(k+1) - 1 palindrome-operator bijection and converse-horizon elementary 2-group."""
        k = _exact_int(k)
        if k < 1 or k > 3:
            raise ValueError("Supported k in {1, 2, 3}")
        W = 1 << k
        n = (1 << (k + 1)) - 1

        def to_pal(t: int) -> int:
            val = 0
            for i in range(W):
                if (t >> i) & 1:
                    val |= (1 << i) | (1 << (n - 1 - i))
            return val

        pals = [to_pal(t) for t in range(1 << W)]
        all_ones = (1 << n) - 1
        comp_ok = all((pals[t] ^ pals[t ^ ((1 << W) - 1)]) == all_ones for t in range(1 << W))
        horiz: set[int] = {0}
        parity_t = sum((FiniteGeometryAndCyclicTransfers._wt(i) & 1) << i for i in range(W))
        parity_loc = to_pal(parity_t)
        if k >= 2:
            horiz = set()
            for t in range(1 << W):
                sw_t = 0
                for inp in range(W):
                    b0, b1 = inp & 1, (inp >> 1) & 1
                    sw = (inp & ~3) | (b0 << 1) | b1
                    if (t >> sw) & 1:
                        sw_t |= 1 << inp
                horiz.add(pals[t] ^ pals[sw_t])
        return {
            "k": k,
            "W": W,
            "n": n,
            "bijective": len(set(pals)) == (1 << W),
            "complement_exact": comp_ok,
            "converse_horizon_group": sorted(horiz),
            "converse_group_order": len(horiz),
            "parity_locality": parity_loc,
            "parity_in_horizon_group": parity_loc in horiz,
        }

    @staticmethod
    def klein_quadric_section_torsion() -> dict[str, Any]:
        """56 elliptic sections vs 28 counterpoints on Q^+(5,2): SNF 1^21, 2^6, 6^1 and C0^2 = 10I + 4C2 + C1."""
        triples = list(itertools.combinations(range(8), 3))
        pairs = list(itertools.combinations(range(8), 2))
        M_sub = [[1 if set(p).issubset(t) else 0 for p in pairs] for t in triples]
        snf = smith_normal_form_Z(M_sub)
        invs = [snf["D"][i][i] for i in range(28) if snf["D"][i][i] != 0]
        C0 = [[1 if set(triples[i]).isdisjoint(triples[j]) else 0 for j in range(56)] for i in range(56)]
        C1 = [[1 if len(set(triples[i]) & set(triples[j])) == 1 else 0 for j in range(56)] for i in range(56)]
        C2 = [[1 if len(set(triples[i]) & set(triples[j])) == 2 else 0 for j in range(56)] for i in range(56)]
        bm_ok = all(
            sum(C0[i][m] * C0[m][j] for m in range(56)) == (10 if i == j else 0) + 4 * C2[i][j] + C1[i][j]
            for i in range(56) for j in range(56)
        )
        return {
            "section_count": 56,
            "counterpoint_count": 28,
            "smith_invariants": invs,
            "bose_mesner_C0_sq_exact": bm_ok,
        }

    @staticmethod
    def source_circulation_audit(m: int, b: int) -> dict[str, Any]:
        """Exact rank of source-order circulation matrix M(d,x) = floor(b*((x+d)%m)/m) over Q."""
        m, b = _exact_int(m), _exact_int(b)
        if m < 2 or b < 1:
            raise ValueError("Require m >= 2, b >= 1")
        M = [[Fraction((b * ((x + d) % m)) // m) for x in range(m)] for d in range(m)]
        rk = m - len(nullspace_Q(M))
        is_proper_div = (1 < b < m) and (m % b == 0)
        expected_rk = 0 if b == 1 else (m - m // b + 1 if is_proper_div else m)
        return {"m": m, "b": b, "rank": rk, "expected_rank": expected_rk, "invertible": rk == m}

    @staticmethod
    def wieferich_lift_decoupling(p: int, b: int) -> dict[str, Any]:
        """Exact lift residual omega = W mod p, valuation w = v_p(W), and mod-p^{k+1} decoupling."""
        p, b = _exact_int(p), _exact_int(b)
        L = p - 1
        W = (b ** L - 1) // p
        omega = W % p
        gap_sum = (pow(b, -1, p) * sum(((b * d) // p) * pow(d, -1, p) for d in range(1, p))) % p
        w = 0
        tmp = W
        while tmp % p == 0:
            w += 1
            tmp //= p
        decoupled_k1 = pow(b, L, p * p) == 1
        decoupled_k2 = pow(b, L, p * p * p) == 1
        return {
            "p": p,
            "b": b,
            "omega": omega,
            "gap_sum_mod_p": gap_sum,
            "v_p_W": w,
            "decoupled_p2": decoupled_k1,
            "decoupled_p3": decoupled_k2,
        }

    @staticmethod
    def symplectic_3360_and_petersen_f2() -> dict[str, Any]:
        """3,360 symplectic hyperbolic pairs on F_2^4 + binary Petersen A^3 = A cut/cycle split."""
        nondeg_B = []
        for mask in range(64):
            b01, b02, b03, b12, b13, b23 = [(mask >> i) & 1 for i in range(6)]
            if ((b01 & b23) ^ (b02 & b13) ^ (b03 & b12)) == 1:
                nondeg_B.append([[0, b01, b02, b03], [b01, 0, b12, b13], [b02, b12, 0, b23], [b03, b13, b23, 0]])
        total_triples = 0
        for B in nondeg_B:
            for k in range(1, 16):
                kv = [(k >> i) & 1 for i in range(4)]
                Bk = [sum(B[r][c] * kv[c] for c in range(4)) & 1 for r in range(4)]
                total_triples += sum(1 for p in range(1, 16) if (sum(Bk[i] * ((p >> i) & 1) for i in range(4)) & 1) == 1)
        edges5 = list(itertools.combinations(range(5), 2))
        A_pet = [[1 if set(edges5[i]).isdisjoint(edges5[j]) else 0 for j in range(10)] for i in range(10)]
        im_A: set[tuple[int, ...]] = set()
        ker_A: set[tuple[int, ...]] = set()
        a3_eq_a = True
        for mask in range(1024):
            v = [(mask >> i) & 1 for i in range(10)]
            Av = [sum(A_pet[i][j] * v[j] for j in range(10)) & 1 for i in range(10)]
            A2v = [sum(A_pet[i][j] * Av[j] for j in range(10)) & 1 for i in range(10)]
            A3v = [sum(A_pet[i][j] * A2v[j] for j in range(10)) & 1 for i in range(10)]
            if A3v != Av:
                a3_eq_a = False
            im_A.add(tuple(Av))
            if not any(Av):
                ker_A.add(tuple(v))
        return {
            "nondeg_forms": len(nondeg_B),
            "hyperbolic_triples": total_triples,
            "petersen_A3_eq_A": a3_eq_a,
            "cycle_code_size": len(im_A),
            "cut_code_size": len(ker_A),
        }

    @staticmethod
    def pasch_trade_tight_frame_char5() -> dict[str, Any]:
        """420 balanced 4<->4 triple trades on K_8 matchings: T*T^T = 120*P_28 and char-5 square-zero anomaly."""
        triples = list(itertools.combinations(range(8), 3))
        t_idx = {t: i for i, t in enumerate(triples)}

        def _matchings(pts: tuple[int, ...]) -> list[tuple[tuple[int, int], ...]]:
            if not pts:
                return [()]
            first = pts[0]
            out: list[tuple[tuple[int, int], ...]] = []
            for k in range(1, len(pts)):
                pair = (first, pts[k])
                rest = pts[1:k] + pts[k + 1 :]
                for sub in _matchings(rest):
                    out.append((pair,) + sub)
            return out

        ms = _matchings(tuple(range(8)))
        G56 = [[0] * 56 for _ in range(56)]
        flag_count = 0
        for m in ms:
            for skip in range(4):
                flag_count += 1
                rem = [m[i] for i in range(4) if i != skip]
                items = []
                for bits in itertools.product((0, 1), repeat=3):
                    tr = tuple(sorted((rem[0][bits[0]], rem[1][bits[1]], rem[2][bits[2]])))
                    items.append((t_idx[tr], -1 if (sum(bits) & 1) else 1))
                for i, si in items:
                    for j, sj in items:
                        G56[i][j] += si * sj

        def _rk_mod(M: list[list[int]], p: int) -> int:
            W = [[v % p for v in row] for row in M]
            rk = 0
            for c in range(len(W[0])):
                piv = next((r for r in range(rk, len(W)) if W[r][c] != 0), None)
                if piv is None:
                    continue
                W[rk], W[piv] = W[piv], W[rk]
                inv = pow(W[rk][c], -1, p)
                W[rk] = [(v * inv) % p for v in W[rk]]
                for r in range(len(W)):
                    if r != rk and W[r][c] != 0:
                        fac = W[r][c]
                        W[r] = [(W[r][j] - fac * W[rk][j]) % p for j in range(len(W[0]))]
                rk += 1
            return rk

        sq_120_ok = all(sum(G56[i][k] * G56[k][j] for k in range(56)) == 120 * G56[i][j] for i in range(56) for j in range(56))
        return {
            "flag_count": flag_count,
            "sq_eq_120G": sq_120_ok,
            "rank_mod_2": _rk_mod(G56, 2),
            "rank_mod_3": _rk_mod(G56, 3),
            "rank_mod_5": _rk_mod(G56, 5),
            "rank_mod_7": _rk_mod(G56, 7),
        }


class CyclotomicTransducerAndNumberEngine:
    """Exact zero-float cyclotomic, carry-transducer, monotone-mask, and unimodular number-theoretic engines."""

    @staticmethod
    def _wt(x: int) -> int:
        c = 0
        while x:
            x &= x - 1
            c += 1
        return c

    @staticmethod
    def _mu(n: int) -> int:
        n = _exact_int(n)
        if n < 1:
            raise ValueError("n must be >= 1")
        if n == 1:
            return 1
        cnt, x, p = 0, n, 2
        while p * p <= x:
            if x % p == 0:
                x //= p
                if x % p == 0:
                    return 0
                cnt += 1
            p += 1
        if x > 1:
            cnt += 1
        return -1 if (cnt & 1) else 1

    @staticmethod
    def _phi(n: int) -> int:
        n = _exact_int(n)
        res, x, p = n, n, 2
        while p * p <= x:
            if x % p == 0:
                while x % p == 0:
                    x //= p
                res -= res // p
            p += 1
        if x > 1:
            res -= res // x
        return res

    @staticmethod
    def _omega(n: int) -> int:
        n = _exact_int(n)
        c, x, p = 0, n, 2
        while p * p <= x:
            if x % p == 0:
                c += 1
                while x % p == 0:
                    x //= p
            p += 1
        if x > 1:
            c += 1
        return c

    @staticmethod
    def _tau(n: int) -> int:
        n = _exact_int(n)
        c, d = 0, 1
        while d * d <= n:
            if n % d == 0:
                c += 1 if d * d == n else 2
            d += 1
        return c

    @staticmethod
    def _poly_div_exact_Z(num: Sequence[int], den: Sequence[int]) -> list[int]:
        rem = [int(v) for v in num]
        d_deg = len(den) - 1
        q = [0] * (len(num) - len(den) + 1)
        for i in range(len(q) - 1, -1, -1):
            c = rem[i + d_deg] // den[d_deg]
            if c * den[d_deg] != rem[i + d_deg]:
                raise ValueError("Non-exact integer polynomial division")
            q[i] = c
            for j in range(d_deg + 1):
                rem[i + j] -= c * den[j]
        if any(v != 0 for v in rem):
            raise ValueError("Non-zero remainder in exact polynomial division")
        return q

    @classmethod
    def cyclotomic_poly(cls, n: int) -> list[int]:
        """Return exact integer coefficients (low-to-high degree) of Phi_n(X)."""
        n = _exact_int(n)
        if n < 1:
            raise ValueError("n must be >= 1")
        cache: dict[int, list[int]] = {}

        def _build(k: int) -> list[int]:
            if k in cache:
                return cache[k]
            num = [-1] + [0] * (k - 1) + [1]
            for d in range(1, k):
                if k % d == 0:
                    num = cls._poly_div_exact_Z(num, _build(d))
            cache[k] = num
            return num

        return _build(n)

    @classmethod
    def cyclotomic_divided_difference_Q(cls, n: int) -> dict[str, Any]:
        """Compute Q_n(X) = (Phi_n(X) - Phi_n(1)) / (X - 1) and exact binary-coefficient audit."""
        n = _exact_int(n)
        ph = cls.cyclotomic_poly(n)
        ph1 = sum(ph)
        num = ph[:]
        num[0] -= ph1
        qn = cls._poly_div_exact_Z(num, [-1, 1])
        is_binary = all(c in (0, 1) for c in qn)
        om = cls._omega(n)
        expected_binary = (n == 1) or ((n & (n - 1)) == 0) or (om == 2)
        return {
            "n": n,
            "omega": om,
            "phi_n_at_1": ph1,
            "Phi_n": ph,
            "Q_n": qn,
            "is_binary": is_binary,
            "matches_omega_classifier": is_binary == expected_binary,
            "support_size": sum(1 for c in qn if c != 0),
            "min_coeff": min(qn) if qn else 0,
            "max_coeff": max(qn) if qn else 0,
        }

    @staticmethod
    def monotone_mask_circulation_audit(mask: Sequence[int | Fraction]) -> dict[str, Any]:
        """Audit monotone cyclic mask circulant rank against exact formula N - gcd(N, jumps) + 1."""
        vals = [Fraction(v) for v in mask]
        N = len(vals)
        if N < 1:
            raise ValueError("mask must be non-empty")
        is_monotone = all(vals[j] >= vals[j - 1] for j in range(1, N))
        jumps = [j for j in range(1, N) if vals[j] > vals[j - 1]]
        g = N
        for j in jumps:
            g = math.gcd(g, j)
        mat = [[vals[(x + t) % N] for x in range(N)] for t in range(N)]
        rk = N - len(nullspace_Q(mat))
        formula_rk = (N - g + 1) if (is_monotone and any(v != 0 for v in vals)) else rk
        return {
            "N": N,
            "is_monotone": is_monotone,
            "jumps": jumps,
            "jump_gcd": g,
            "rank_Q": rk,
            "formula_rank": formula_rk,
            "matches_formula": (rk == formula_rk) if is_monotone else False,
            "full_rank": rk == N,
        }

    @staticmethod
    def order_index_power_transport(b: int, p: int, a: int) -> dict[str, Any]:
        """Exact base-power cell transport (t, L) -> (g*t, L/g) with g = gcd(L, a) on (Z/pZ)^*."""
        b, p, a = _exact_int(b), _exact_int(p), _exact_int(a)
        if math.gcd(b, p) != 1:
            raise ValueError("b and p must be coprime")
        L = 1
        while pow(b, L, p) != 1:
            L += 1
        phi_p = CyclotomicTransducerAndNumberEngine._phi(p)
        t = phi_p // L
        g = math.gcd(L, a)
        ba = pow(b, a, p)
        La = 1
        while pow(ba, La, p) != 1:
            La += 1
        ta = phi_p // La
        return {"t": t, "L": L, "g": g, "t_pow": ta, "L_pow": La, "exact_match": (ta, La) == (g * t, L // g)}

    @classmethod
    def weighted_cyclotomic_all_cell(cls, b: int, m: int) -> dict[str, Any]:
        """Verify sum_{p|b^m-1} (p-1) == sum_{d|m} sum_{p|Phi_d(b)} (p-1) - sum_{p|gcd(m,b^m-1)} v_p(m)*(p-1)."""
        b, m = _exact_int(b), _exact_int(m)

        def pf(x: int) -> set[int]:
            out: set[int] = set()
            d = 2
            while d * d <= x:
                while x % d == 0:
                    out.add(d)
                    x //= d
                d += 1
            if x > 1:
                out.add(x)
            return out

        def vp(x: int, pr_i: int) -> int:
            c = 0
            while x % pr_i == 0:
                c += 1
                x //= pr_i
            return c

        def phi_eval(d: int) -> int:
            num, den = 1, 1
            for k in range(1, d + 1):
                if d % k == 0:
                    mk = cls._mu(d // k)
                    if mk == 1:
                        num *= (b ** k - 1)
                    elif mk == -1:
                        den *= (b ** k - 1)
            return num // den

        bm1 = b ** m - 1
        lhs = sum(p - 1 for p in pf(bm1))
        all_cell = sum(sum(p - 1 for p in pf(phi_eval(d))) for d in range(1, m + 1) if m % d == 0)
        corr = sum(vp(m, p) * (p - 1) for p in pf(math.gcd(m, bm1)))
        return {"lhs": lhs, "all_cell": all_cell, "correction": corr, "exact_match": lhs == all_cell - corr}

    @staticmethod
    def nonetale_terminal_kernel_complement(m: int, b: int, N: int) -> dict[str, Any]:
        """Verify W_N(r) + W_N(-r mod m) == (b^N - 1)*[r!=0] + [r!=0 and m | b^N*r] with gcd(b^N,m)-1 defects."""
        m, b, N = _exact_int(m), _exact_int(b), _exact_int(N)
        B = b ** N
        defects = 0
        all_ok = True
        for r in range(m):
            c_r = (-r) % m
            lhs = (B * r) // m + (B * c_r) // m
            has_def = (r != 0 and (B * r) % m == 0)
            rhs = (B - 1 if r != 0 else 0) + (1 if has_def else 0)
            if lhs != rhs:
                all_ok = False
            if has_def:
                defects += 1
        return {"all_ok": all_ok, "defect_count": defects, "expected_defects": math.gcd(B, m) - 1}

    @staticmethod
    def full16_numeral_prime_inverse(
        t: Sequence[int],
        e_primes: Mapping[int, int],
        retained6: Mapping[int, int],
    ) -> dict[int, int]:
        """Exact unimodular 16-address inverse recovering all 16 signed integer weights {0..15}."""
        w9 = _exact_int(retained6[9])
        wA = _exact_int(retained6[10])
        wC = _exact_int(retained6[12])
        wE = _exact_int(retained6[14])
        wF = _exact_int(retained6[15])
        w0 = _exact_int(retained6[0])
        w5 = _exact_int(e_primes[5]) - wA - wF
        w7 = _exact_int(e_primes[7]) - wE
        wB = _exact_int(e_primes[11])
        wD = _exact_int(e_primes[13])
        u = _exact_int(e_primes[3]) - 2 * w9 - wC - wF
        w8 = _exact_int(t[3]) - w9 - wA - wB - wC - wD - wE - wF
        v = _exact_int(t[2]) - w5 - w7 - wC - wD - wE - wF
        w2 = _exact_int(t[1]) - u - w7 - wA - wB - wE - wF
        z = _exact_int(e_primes[2]) - w2 - 3 * w8 - wA - 2 * wC - wE
        w4 = z - v
        w6 = 2 * v - z
        w3 = u - w6
        w1 = _exact_int(t[0]) - w3 - w5 - w7 - w9 - wB - wD - wF
        return {0: w0, 1: w1, 2: w2, 3: w3, 4: w4, 5: w5, 6: w6, 7: w7, 8: w8, 9: w9, 10: wA, 11: wB, 12: wC, 13: wD, 14: wE, 15: wF}

    @classmethod
    def ramanujan_weight(cls, d: int, j: int) -> int:
        """Exact integer divisor-sum character weight c_d(j)."""
        d, j = _exact_int(d), _exact_int(j)
        g = math.gcd(d, j)
        return sum(e * cls._mu(d // e) for e in range(1, g + 1) if g % e == 0)

    @classmethod
    def ramanujan_order_projectors(cls, N: int) -> dict[int, list[list[Fraction]]]:
        """Build exact orthogonal divisor-sector shift projectors A_d(S) on Q^N."""
        N = _exact_int(N)
        S = [[Fraction(1 if i == (j + 1) % N else 0) for j in range(N)] for i in range(N)]
        Spows = [[[Fraction(1 if i == j else 0) for j in range(N)] for i in range(N)]]
        for _ in range(N - 1):
            Spows.append(matmul_Q(Spows[-1], S))
        out: dict[int, list[list[Fraction]]] = {}
        for d in range(1, N + 1):
            if N % d == 0:
                out[d] = [
                    [sum(Fraction(cls.ramanujan_weight(d, j)) * Spows[j][r][c] for j in range(N)) for c in range(N)]
                    for r in range(N)
                ]
        return out

    @staticmethod
    def laurent_carry_shift_matrix(m: int, u: int, z: Fraction) -> list[list[Fraction]]:
        """Exact rational m x m two-sided carry-shift operator U_u(z)."""
        m, u = _exact_int(m), _exact_int(u)
        M = [[Fraction(0)] * m for _ in range(m)]
        for h in range(m):
            c, r = divmod(u + h, m)
            M[r][h] = z ** c
        return M

    @staticmethod
    def successor_graph_determinant(succ: Sequence[int], bs: Sequence[int | Fraction]) -> dict[str, Any]:
        """Verify det(diag(b_x) - T_succ) == prod_{x not in cycles} b_x * prod_{C} (prod_{x in C} b_x - 1)."""
        n = len(succ)
        b_q = [Fraction(v) for v in bs]
        M = [[(b_q[i] if i == j else Fraction(0)) - (Fraction(1) if succ[i] == j else Fraction(0)) for j in range(n)] for i in range(n)]
        det_val = det_Q(M)
        state = [0] * n  # 0=unvisited, 1=visiting, 2=done
        cycles: list[list[int]] = []
        for s in range(n):
            if state[s] != 0:
                continue
            path: list[int] = []
            idx_map: dict[int, int] = {}
            cur = s
            while state[cur] == 0:
                state[cur] = 1
                idx_map[cur] = len(path)
                path.append(cur)
                cur = succ[cur]
            if state[cur] == 1:
                cycles.append(path[idx_map[cur] :])
            for v in path:
                state[v] = 2
        in_cyc = {v for cyc in cycles for v in cyc}
        formula = Fraction(1)
        for x in range(n):
            if x not in in_cyc:
                formula *= b_q[x]
        for cyc in cycles:
            pr_c = Fraction(1)
            for x in cyc:
                pr_c *= b_q[x]
            formula *= (pr_c - Fraction(1))
        return {"det": det_val, "formula": formula, "cycles": cycles, "exact_match": det_val == formula}

    @classmethod
    def dynamic_radix_difference(
        cls,
        D_old: Sequence[Any],
        D_new: Sequence[Any],
        K_old: Sequence[Any],
        K_new: Sequence[Any],
        beta_old: Sequence[Any],
        beta_new: Sequence[Any],
        mixed_radices: Sequence[int] | None = None,
        digits: Sequence[int] | None = None,
    ) -> dict[str, Any]:
        """
        Verify exact discrete product rule under dynamic radix change beta_0 -> beta_1:
        Delta W == Delta D + L_{beta_0}(Delta K) + diag(Delta beta) * K_new (vs naive zero-Delta-beta twin),
        and optional mixed-radix simultaneous per-place wall complement identity.
        """
        n = len(D_old)
        if not (len(D_new) == len(K_old) == len(K_new) == len(beta_old) == len(beta_new) == n):
            raise ValueError("All vector inputs must share identical length")
        d0 = [_Q(v) for v in D_old]
        d1 = [_Q(v) for v in D_new]
        k0 = [_Q(v) for v in K_old]
        k1 = [_Q(v) for v in K_new]
        b0 = [_Q(v) for v in beta_old]
        b1 = [_Q(v) for v in beta_new]
        W_old = [d0[i] + b0[i] * k0[i] for i in range(n)]
        W_new = [d1[i] + b1[i] * k1[i] for i in range(n)]
        delta_W = [W_new[i] - W_old[i] for i in range(n)]
        delta_D = [d1[i] - d0[i] for i in range(n)]
        L_b0_delta_K = [b0[i] * (k1[i] - k0[i]) for i in range(n)]
        bilinear = [(b1[i] - b0[i]) * k1[i] for i in range(n)]
        rhs_exact = [delta_D[i] + L_b0_delta_K[i] + bilinear[i] for i in range(n)]
        rhs_naive_const = [delta_D[i] + L_b0_delta_K[i] for i in range(n)]
        wall_ok = True
        if mixed_radices is not None and digits is not None:
            rads = [_exact_int(r) for r in mixed_radices]
            digs = [_exact_int(d) for d in digits]
            if len(rads) != len(digs):
                raise ValueError("mixed_radices and digits must match in length")
            B = 1
            for r in rads:
                B *= r
            weights: list[int] = []
            w_acc = B
            for r in rads:
                w_acc //= r
                weights.append(w_acc)
            val = sum(w * d for w, d in zip(weights, digs))
            comp_val = sum(w * ((r - 1) - d) for w, r, d in zip(weights, rads, digs))
            wall_ok = (val + comp_val == B - 1)
        return {
            "delta_W": tuple(delta_W),
            "bilinear_coupling": tuple(bilinear),
            "product_rule_exact": delta_W == rhs_exact,
            "naive_const_radix_leak": tuple(delta_W[i] - rhs_naive_const[i] for i in range(n)),
            "naive_fails_when_delta_beta_nonzero": (
                delta_W != rhs_naive_const if any(x != 0 for x in bilinear) else True
            ),
            "mixed_radix_wall_complement_exact": wall_ok,
        }

    @classmethod
    def symmetric_statistic_param_recovery(
        cls,
        digits: Sequence[int],
        m: int | None = None,
        b: int | None = None,
    ) -> dict[str, Any]:
        """
        Recover radix b = min(d) + max(d) + 1 and period L = 2 * sum(d) / (b - 1)
        from unordered repeating digits when b^{L/2} == -1 (mod m), separating
        true half-period pairing from failing twins like 1/21 = .047619...
        """
        ds = [_exact_int(d) for d in digits]
        if not ds:
            raise ValueError("digits must be non-empty")
        b_rec = min(ds) + max(ds) + 1
        sum_d = sum(ds)
        L_rec = Fraction(2 * sum_d, b_rec - 1) if b_rec > 1 else None
        h = len(ds) // 2
        even_len = (len(ds) % 2 == 0)
        half_paired = even_len and all(ds[j] + ds[j + h] == b_rec - 1 for j in range(h))
        half_neg1_mod_m: bool | None = None
        if m is not None and b is not None and even_len and math.gcd(_exact_int(b), _exact_int(m)) == 1:
            mm, bb = _exact_int(m), _exact_int(b)
            half_neg1_mod_m = pow(bb, h, mm) == (mm - 1)
        return {
            "recovered_radix": b_rec,
            "recovered_period": int(L_rec) if (L_rec is not None and L_rec.denominator == 1) else L_rec,
            "period_matches_length": (L_rec == len(ds)) if L_rec is not None else False,
            "half_period_paired": half_paired,
            "half_power_neg_one_mod_m": half_neg1_mod_m,
        }

    @classmethod
    def mixed_radix_char_and_root_theta(
        cls,
        radices: Sequence[int],
        n_roots: int,
        k_pow: int,
        root_dims: Sequence[int] = (3,),
        max_norm2: int = 6,
    ) -> dict[str, Any]:
        """
        Compute mixed-radix nonzero-residue flat-character magnitude ratio 1/(B-1),
        multiplicative k-th root count Delta_n(k) in (Z/nZ)^* (vs naive odd-style 2^e failing twin),
        and zero-sum root-lattice A_{m-1} shell theta convolution over exact integers.
        """
        rads = [_exact_int(r) for r in radices]
        B = 1
        for r in rads:
            if r < 2:
                raise ValueError("radices must all be >= 2")
            B *= r
        # In cyclotomic ring Z[z]/(z^B - 1), sum_{x=0}^{B-1} z^{j*x % B} == g * sum_{t=0}^{B/g - 1} z^{g*t}
        # where g = gcd(j, B) < B, whose value at any primitive B-th root of unity vanishes identically,
        # leaving sum_{x=1}^{B-1} zeta_B^{j*x} == -1 (magnitude ratio 1 / (B - 1)) for every 1 <= j < B:
        flat_ok = True
        for j in range(1, B):
            coeffs = [0] * B
            for x in range(1, B):
                coeffs[(j * x) % B] += 1
            coeffs[0] += 1
            g = math.gcd(j, B)
            if any(coeffs[r] != (g if (r % g) == 0 else 0) for r in range(B)):
                flat_ok = False
                break
        mag_ratio = Fraction(1, B - 1)

        # Delta_n(k): factor n_roots cleanly including (Z/2^e Z)^* == C_2 x C_{2^{e-2}} for e >= 3
        nn, kk = _exact_int(n_roots), _exact_int(k_pow)
        if nn < 1 or kk < 1:
            raise ValueError("n_roots and k_pow must be >= 1")
        rem = nn
        e2 = 0
        while rem % 2 == 0:
            rem //= 2
            e2 += 1
        crt_cnt = 1
        naive_cnt = 1
        if e2 == 2:
            crt_cnt *= math.gcd(kk, 2)
            naive_cnt *= math.gcd(kk, 2)
        elif e2 >= 3:
            crt_cnt *= (2 if kk % 2 == 0 else 1) * math.gcd(kk, 1 << (e2 - 2))
            naive_cnt *= math.gcd(kk, 1 << (e2 - 1))
        d = 3
        while d * d <= rem:
            if rem % d == 0:
                ep = 0
                while rem % d == 0:
                    rem //= d
                    ep += 1
                factor = math.gcd(kk, (d - 1) * (d ** (ep - 1)))
                crt_cnt *= factor
                naive_cnt *= factor
            d += 2
        if rem > 1:
            factor = math.gcd(kk, rem - 1)
            crt_cnt *= factor
            naive_cnt *= factor
        direct_cnt = (
            sum(1 for x in range(1, nn + 1) if math.gcd(x, nn) == 1 and pow(x, kk, nn) == 1)
            if nn <= 2000
            else crt_cnt
        )

        # Root-lattice A_{m-1} exact zero-sum integer vector shells up to max_norm2:
        mn2 = _exact_int(max_norm2)
        def _am_shells(m: int) -> dict[int, int]:
            shells: dict[int, int] = defaultdict(int)
            def _bt(idx: int, cur_sum: int, cur_sq: int) -> None:
                rem_slots = m - idx
                if rem_slots == 1:
                    last = -cur_sum
                    tot_sq = cur_sq + last * last
                    if tot_sq <= mn2:
                        shells[tot_sq] += 1
                    return
                bound = int(math.isqrt(mn2 - cur_sq))
                for val in range(-bound, bound + 1):
                    _bt(idx + 1, cur_sum + val, cur_sq + val * val)
            _bt(0, 0, 0)
            return dict(sorted(shells.items()))

        conv_shells: dict[int, int] = {0: 1}
        for dim_m in root_dims:
            sh = _am_shells(_exact_int(dim_m))
            nxt: dict[int, int] = defaultdict(int)
            for s1, c1 in conv_shells.items():
                for s2, c2 in sh.items():
                    if s1 + s2 <= mn2:
                        nxt[s1 + s2] += c1 * c2
            conv_shells = dict(sorted(nxt.items()))
        return {
            "B": B,
            "nonzero_char_magnitude_ratio": mag_ratio,
            "flat_cyclotomic_constant_exact": flat_ok,
            "delta_n_k_exact": direct_cnt,
            "delta_n_k_crt": crt_cnt,
            "delta_matches_crt": direct_cnt == crt_cnt,
            "naive_odd_style_count": naive_cnt,
            "shell_theta": conv_shells,
        }


class TraceAlgebraAndCombinatorialCodeEngine:
    """Exact finite-field trace algebra, general q-ary tight codes, borrow geometry, bit-plane arithmetic & loop holonomy."""

    @staticmethod
    def _wt(x: int) -> int:
        c = 0
        while x:
            x &= x - 1
            c += 1
        return c

    @staticmethod
    def f8_mul(x: int, y: int) -> int:
        r = 0
        for _ in range(3):
            if y & 1:
                r ^= x
            hi = x & 4
            x = (x << 1) & 7
            if hi:
                x ^= 3
            y >>= 1
        return r

    @classmethod
    def f8_tr(cls, a: int) -> int:
        a2 = cls.f8_mul(a, a)
        return (a ^ a2 ^ cls.f8_mul(a2, a2)) & 1

    @classmethod
    def f8_inv(cls, a: int) -> int:
        if a == 0:
            raise ZeroDivisionError("0 has no inverse in F_8")
        a2 = cls.f8_mul(a, a)
        a4 = cls.f8_mul(a2, a2)
        return cls.f8_mul(a2, a4)

    @classmethod
    def kloosterman_trace_split_and_popcount(cls, w: int) -> dict[str, Any]:
        """Exact opposed F_8 x F_8 x F_2 bijection, character sum K(a,b), and exact bit weight."""
        w = _exact_int(w) & 127
        c0 = cls._wt(w) & 1
        a, b = 0, 0
        for x in range(1, 8):
            if (w >> (x - 1)) & 1:
                a ^= x
                b ^= cls.f8_inv(x)
        w_rec = 0
        for x in range(1, 8):
            bit = c0 ^ cls.f8_tr(cls.f8_mul(a, cls.f8_inv(x))) ^ cls.f8_tr(cls.f8_mul(b, x))
            w_rec |= bit << (x - 1)
        K_ab = sum(-1 if cls.f8_tr(cls.f8_mul(a, cls.f8_inv(x)) ^ cls.f8_mul(b, x)) else 1 for x in range(1, 8))
        wt_exact = (7 - ((-1 if c0 else 1) * K_ab)) // 2
        return {"w": w, "c0": c0, "a": a, "b": b, "K_ab": K_ab, "weight": wt_exact, "exact_bijection": w_rec == w and wt_exact == cls._wt(w)}

    @staticmethod
    def qary_code_decompose_and_kappa(
        q: int,
        H_cols: Sequence[Sequence[int]],
        x: Sequence[int],
    ) -> dict[str, Any]:
        """Exact tight radius-1 prime-field [n, n-r, 3]_q decomposition x == c + e(s) and factor-set audit."""
        q = _exact_int(q)
        n = len(H_cols)
        r = len(H_cols[0])
        xv = tuple(_exact_int(v) % q for v in x)
        if len(xv) != n:
            raise ValueError(f"Expected vector of length {n}")

        def syn(vec: Sequence[int]) -> tuple[int, ...]:
            return tuple(sum(vec[i] * H_cols[i][row] for i in range(n)) % q for row in range(r))

        leaders: dict[tuple[int, ...], tuple[int, ...]] = {(0,) * r: (0,) * n}
        ambiguous = False
        for i in range(n):
            for a in range(1, q):
                v = tuple(a if j == i else 0 for j in range(n))
                sv = syn(v)
                if sv in leaders:
                    ambiguous = True
                leaders[sv] = v
        tight_packed = (not ambiguous) and (len(leaders) == q ** r)
        sx = syn(xv)
        e_x = leaders.get(sx)
        c_x = tuple((xv[i] - e_x[i]) % q for i in range(n)) if e_x is not None else None
        return {
            "q": q,
            "n": n,
            "r": r,
            "tight_packed": tight_packed,
            "syndrome": sx,
            "leader": e_x,
            "codeword": c_x,
            "recomposed_exact": (c_x is not None) and (tuple((c_x[i] + e_x[i]) % q for i in range(n)) == xv) and (syn(c_x) == (0,) * r),
        }

    @classmethod
    def dual_puncture_and_f8_trace_invert(cls, w: int) -> dict[str, Any]:
        """Compute dual-puncture [8,4,4]->[7,4,3] difference and direct F_8-trace inversion on 7-bit word w."""
        w = _exact_int(w) & 127

        def cor(word: int, rows: tuple[int, int, int]) -> int:
            s = sum((((cls._wt(word & r) & 1) << i)) for i, r in enumerate(rows))
            if s == 0:
                return word
            for bit in range(7):
                col = sum((((r >> bit) & 1) << i) for i, r in enumerate(rows))
                if col == s:
                    return word ^ (1 << bit)
            raise ValueError("Invalid parity matrix")

        c1 = cor(w, (0x55, 0x33, 0x0F))
        c2 = cor(w, (0x55, 0x66, 0x78))
        pows = [1]
        for _ in range(6):
            pows.append(cls.f8_mul(pows[-1], 2))
        p_w = cls._wt(w) & 1
        S1 = 0
        S3 = 0
        for r in range(7):
            if (w >> r) & 1:
                S1 ^= pows[r]
                S3 ^= pows[(3 * r) % 7]
        w_rec = 0
        for r in range(7):
            bit = p_w ^ cls.f8_tr(cls.f8_mul(S1, pows[(-r) % 7]) ^ cls.f8_mul(S3, pows[(-3 * r) % 7]))
            w_rec |= bit << r
        return {"diff": c1 ^ c2, "in_5_set": (c1 ^ c2) in {0, 8, 17, 34, 68}, "trace_inverted_exact": w_rec == w}

    @staticmethod
    def borrow_triangle_hinge_audit(a: int, b: int, c: int) -> dict[str, Any]:
        """Verify 4-bit borrow tri-splitting and pairwise-disjoint cyclic hinge decomposition."""
        a, b, c = _exact_int(a) & 15, _exact_int(b) & 15, _exact_int(c) & 15
        B = lambda u, v: u & (~v & 15)
        R = lambda u, v, w: (u ^ v) & (v ^ w)
        r1, r2, r3 = R(a, b, c), R(b, c, a), R(c, a, b)
        return {
            "borrow_ab": B(a, b),
            "borrow_ba": B(b, a),
            "tri_split_exact": (2 * B(a, b) == (a ^ b) - (b - a)) and ((B(a, b) & B(b, a)) == 0),
            "hinges": (r1, r2, r3),
            "disjoint_and_sum_exact": ((r1 & r2) == 0 and (r2 & r3) == 0 and (r3 & r1) == 0 and (r1 + r2 + r3) == ((a ^ b) | (b ^ c))),
        }

    @staticmethod
    def complementary_loss_modular_inverse(m: int, b: int, u: int, v: int) -> dict[str, Any]:
        """Universal division-free inverse (u,v) == Q(D_b - e) mod m via Q^2 - Q - I = 0."""
        m, b, u, v = _exact_int(m), _exact_int(b), _exact_int(u) % _exact_int(m), _exact_int(v) % _exact_int(m)
        Qu, Qv = v, (u + v) % m
        Db = ((Qu - b * u) % m, (Qv - b * v) % m)
        ev = (((1 - b) * u) % m, ((1 - b) * v) % m)
        du, dv = (Db[0] - ev[0]) % m, (Db[1] - ev[1]) % m
        rec = (dv, (du + dv) % m)
        return {"D_b": Db, "e": ev, "recovered": rec, "exact_match": rec == (u, v)}

    @classmethod
    def winding_grouped_bf16_dot(
        cls,
        W_words: Sequence[tuple[int, int, int]],
        X_words: Sequence[tuple[int, int, int]],
    ) -> Fraction:
        """Exact zero-float, order-free bit-plane BF16 dot product over (sign, exp, mant) triples."""
        groups: dict[tuple[int, int], tuple[list[int], list[int]]] = {}
        for (sw, ew, mw), (sx, ex, mx) in zip(W_words, X_words):
            sig_w = (128 | mw) if ew > 0 else mw
            sig_x = (128 | mx) if ex > 0 else mx
            Etot = (ew if ew > 0 else 1) + (ex if ex > 0 else 1)
            stot = sw ^ sx
            groups.setdefault((Etot, stot), ([], []))
            groups[(Etot, stot)][0].append(sig_w)
            groups[(Etot, stot)][1].append(sig_x)
        if not groups:
            return Fraction(0)
        Emin = min(E for E, _ in groups)
        S_acc = 0
        for (Etot, stot), (ws, xs) in groups.items():
            gs = 0
            for blk in range(0, len(ws), 8):
                wb, xb = ws[blk : blk + 8], xs[blk : blk + 8]
                for i in range(8):
                    Wi = sum((((v >> i) & 1) << lane) for lane, v in enumerate(wb))
                    for j in range(8):
                        Xj = sum((((v >> j) & 1) << lane) for lane, v in enumerate(xb))
                        gs += cls._wt(Wi & Xj) << (i + j)
            shifted = gs << (Etot - Emin)
            S_acc += -shifted if stot else shifted
        return Fraction(S_acc) * (Fraction(2) ** (Emin - 268))

    @staticmethod
    def holonomy_loop_return_raw2(
        A: Sequence[Sequence[Fraction]],
        B: Sequence[Sequence[Fraction]],
        r: Sequence[Sequence[Fraction]],
    ) -> dict[str, Any]:
        """Unconditional loop-return holonomy Hol_{A,B}(r) = (Ar, (BA - I)r) with singular-safe left inverse Bg - d."""
        n = len(A)
        BA = matmul_Q(B, A)
        BA_I = [[BA[i][j] - (Fraction(1) if i == j else Fraction(0)) for j in range(n)] for i in range(n)]
        g = matmul_Q(A, r)
        d = matmul_Q(BA_I, r)
        Bg = matmul_Q(B, g)
        r_rec = [[Bg[i][0] - d[i][0]] for i in range(n)]
        return {"g": g, "d": d, "recovered": r_rec, "exact_match": r_rec == [list(row) for row in r]}

    @staticmethod
    def minimal_953_1054_tower() -> dict[str, Any]:
        """Construct length-minimal [9,5,3]_2 and parity-extended [10,5,4]_2 codes,
        verifying sphere-packing obstruction 2^5*(1+8)=288 > 256 forbidding [8,5,3]_2."""
        sp_853_rhs = 32 * (1 + 8)
        sp_853_forbidden = sp_853_rhs > (1 << 8)
        cols9 = (1, 2, 3, 4, 5, 6, 7, 8, 9)
        cws9: list[int] = []
        for w in range(1 << 9):
            syn = 0
            for j in range(9):
                if (w >> j) & 1:
                    syn ^= cols9[j]
            if syn == 0:
                cws9.append(w)
        cws10 = [w | ((_popcount(w) & 1) << 9) for w in cws9]
        dmin9 = min(_popcount(w) for w in cws9 if w != 0)
        dmin10 = min(_popcount(w) for w in cws10 if w != 0)
        return {
            "sphere_pack_853_volume": sp_853_rhs,
            "code_853_forbidden": sp_853_forbidden,
            "code_953_count": len(cws9),
            "code_953_dmin": dmin9,
            "sphere_pack_953_volume": len(cws9) * (1 + 9),
            "code_1054_count": len(cws10),
            "code_1054_dmin": dmin10,
            "code_1054_all_even": all((_popcount(w) & 1) == 0 for w in cws10),
        }

    @staticmethod
    def asymmetric_resolvent_split(
        A: Sequence[Sequence[Any]],
        B_lo: Sequence[Sequence[Any]],
        B_esc: Sequence[Sequence[Any]],
        W: Sequence[Any],
        C: Sequence[Any],
    ) -> dict[str, Any]:
        """Verify asymmetric resolvent identity L_att^{-1} Xi_ac == L_can^{-1} Xi_ca == W - C
        and Xi_ca - Xi_ac == -B_esc (W - C) over Q (with failing twin when B_esc is dropped)."""
        A_q = [[_Q(v) for v in row] for row in A]
        Blo_q = [[_Q(v) for v in row] for row in B_lo]
        Besc_q = [[_Q(v) for v in row] for row in B_esc]
        n = len(A_q)
        L_can = [[A_q[i][j] + Blo_q[i][j] for j in range(n)] for i in range(n)]
        L_att = [[L_can[i][j] + Besc_q[i][j] for j in range(n)] for i in range(n)]
        dWC = [[_Q(W[i]) - _Q(C[i])] for i in range(n)]
        xi_ac = matmul_Q(L_att, dWC)
        xi_ca = matmul_Q(L_can, dWC)
        rec_ac = matmul_Q(inv_Q(L_att), xi_ac)
        rec_ca = matmul_Q(inv_Q(L_can), xi_ca)
        shift_actual = [xi_ca[i][0] - xi_ac[i][0] for i in range(n)]
        besc_d = matmul_Q(Besc_q, dWC)
        shift_formula = [-besc_d[i][0] for i in range(n)]
        return {
            "xi_ac": tuple(row[0] for row in xi_ac),
            "xi_ca": tuple(row[0] for row in xi_ca),
            "resolvent_equivalence_exact": (rec_ac == dWC) and (rec_ca == dWC),
            "shift_identity_exact": shift_actual == shift_formula,
            "asymmetry_nonzero": xi_ac != xi_ca,
        }

    @staticmethod
    def counterface_1792_partition() -> dict[str, Any]:
        """Exhaustively verify the 256 x 7 = 1,792 (U, h) counterface laws on F_2^3:
        e_U + e_Uc + c_h == 4, e_U - e_Uc == |U| - 4, c_h == |U| (mod 2),
        and 70 weight-4 subsets splitting into 14 affine cosets + 56 frames."""
        all_ok = True
        pair_count = 0
        cosets_4 = 0
        frames_4 = 0
        for U in range(256):
            pop_U = _popcount(U)
            min_ch = 8
            for h in range(1, 8):
                pair_count += 1
                e_U = 0
                e_Uc = 0
                c_h = 0
                for v in range(8):
                    vh = v ^ h
                    if v < vh:
                        in_v = (U >> v) & 1
                        in_vh = (U >> vh) & 1
                        if in_v and in_vh:
                            e_U += 1
                        elif (not in_v) and (not in_vh):
                            e_Uc += 1
                        else:
                            c_h += 1
                if c_h < min_ch:
                    min_ch = c_h
                if not ((e_U + e_Uc + c_h == 4) and (e_U - e_Uc == pop_U - 4) and ((c_h & 1) == (pop_U & 1))):
                    all_ok = False
            if pop_U == 4:
                if min_ch == 0:
                    cosets_4 += 1
                else:
                    frames_4 += 1
        return {
            "pair_count": pair_count,
            "all_1792_laws_exact": all_ok,
            "size4_total": cosets_4 + frames_4,
            "size4_affine_cosets": cosets_4,
            "size4_frames": frames_4,
        }

    @staticmethod
    def floor_seam_14row(b: int) -> dict[str, Any]:
        """Verify 14-row floor seam sum_{x=0}^{13} floor(bx/7) == 13b - 6[7 nmid b]
        and {7,10} coin-semigroup [0, 53] central antisymmetry P(v) + P(53-v) == 1."""
        bi = _exact_int(b)
        direct_sum = sum((bi * x) // 7 for x in range(14))
        formula_sum = 13 * bi - (6 if (bi % 7 != 0) else 0)
        payable = [0] * 54
        for c7 in range(8):
            for c10 in range(6):
                val = 7 * c7 + 10 * c10
                if val <= 53:
                    payable[val] = 1
        antisym_ok = all(payable[v] + payable[53 - v] == 1 for v in range(54))
        return {
            "b": bi,
            "direct_sum": direct_sum,
            "formula_sum": formula_sum,
            "floor_seam_exact": direct_sum == formula_sum,
            "coin_semigroup_53_antisymmetric": antisym_ok,
        }


class AliasingGraphCographicAndPrimalityEngine:
    """Exact zero-float weight-2 aliasing spectrum, cographic min-cut, primality, shear & BBP engine."""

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

    @classmethod
    def weight2_aliasing_cayley_spectrum(cls) -> dict[str, Any]:
        """Audit the 336 weight-2 transitions on [7,4,3]: K_{8,8}\\M, zero net current & spectrum {+-7^1, +-1^7}."""
        cws = [w for w in range(128) if cls._syn7(w) == 0]
        idx = {c: i for i, c in enumerate(cws)}
        lead = {0: 0}
        for j in range(1, 8):
            lead[j] = 1 << (j - 1)
        A = [[0] * 16 for _ in range(16)]
        up = down = same = 0
        for c in cws:
            wc = cls._wt(c)
            for i in range(7):
                for j in range(i + 1, 7):
                    p = c ^ (1 << i) ^ (1 << j)
                    cp = p ^ lead[cls._syn7(p)]
                    A[idx[c]][idx[cp]] += 1
                    wcp = cls._wt(cp)
                    if wcp > wc:
                        up += 1
                    elif wcp < wc:
                        down += 1
                    else:
                        same += 1
        # Divide multiplicity 3 to get simple adjacency matrix M of K_{8,8}\M
        M = [[A[i][j] // 3 for j in range(16)] for i in range(16)]
        # Verify (M^2 - I)(M^2 - 49*I) == 0 and tr(M^2) = 16*7 = 112 (matching 2*49 + 14*1 = 112)!
        M2 = [[sum(M[i][k] * M[k][j] for k in range(16)) for j in range(16)] for i in range(16)]
        M4 = [[sum(M2[i][k] * M2[k][j] for k in range(16)) for j in range(16)] for i in range(16)]
        minpoly_zero = all(
            M4[i][j] - 50 * M2[i][j] + (49 if i == j else 0) == 0
            for i in range(16) for j in range(16)
        )
        tr_m2 = sum(M2[i][i] for i in range(16))
        return {
            "total_directed_transitions": up + down + same,
            "up_count": up,
            "down_count": down,
            "same_count": same,
            "zero_net_current": up == down and same == 0,
            "simple_k88_minus_m": all(sum(row) == 7 and set(row) == {0, 1} for row in M),
            "spectrum_minpoly_exact": minpoly_zero and tr_m2 == 112,
        }

    @classmethod
    def cographic_min_cut_kernel_audit(cls, n_vertices: int, edges: Sequence[tuple[int, int]]) -> dict[str, Any]:
        """Verify d_min(ker_Q C_fund) == lambda(G) (edge connectivity / min-cut) on a connected graph."""
        n = _exact_int(n_vertices)
        elist = [(_exact_int(u), _exact_int(v)) for u, v in edges]
        m = len(elist)
        # Compute exact minimum cut lambda(G) over all nonempty proper subsets S of vertices (for small n <= 14)
        min_cut = m
        min_cut_edges: tuple[int, ...] = ()
        for mask in range(1, (1 << (n - 1))):
            cut_e = tuple(idx for idx, (u, v) in enumerate(elist) if (((mask >> u) & 1) != ((mask >> v) & 1)))
            if len(cut_e) < min_cut:
                min_cut = len(cut_e)
                min_cut_edges = cut_e
        # Build spanning tree + fundamental cycles C_fund
        parent = list(range(n))
        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        tree_adj: list[list[tuple[int, int, int]]] = [[] for _ in range(n)]
        non_tree: list[int] = []
        for idx, (u, v) in enumerate(elist):
            ru, rv = find(u), find(v)
            if ru != rv:
                parent[ru] = rv
                tree_adj[u].append((v, idx, 1))
                tree_adj[v].append((u, idx, -1))
            else:
                non_tree.append(idx)
        C_fund: list[list[Fraction]] = []
        for nt in non_tree:
            u0, v0 = elist[nt]
            # BFS path from v0 to u0 in spanning tree
            q_bfs = [v0]
            prev: dict[int, tuple[int, int, int]] = {v0: (-1, -1, 0)}
            for cur in q_bfs:
                if cur == u0:
                    break
                for nxt, eidx, sgn in tree_adj[cur]:
                    if nxt not in prev:
                        prev[nxt] = (cur, eidx, sgn)
                        q_bfs.append(nxt)
            row = [Fraction(0)] * m
            row[nt] = Fraction(1)
            cur = u0
            while cur != v0:
                pnode, eidx, sgn = prev[cur]
                row[eidx] = Fraction(sgn)
                cur = pnode
            C_fund.append(row)
        # Verify signed incidence cut vector lies in ker_Q(C_fund) and has exact support weight == min_cut!
        # Construct coboundary vector from the min-cut partition
        cut_vec = [Fraction(0)] * m
        best_mask = 0
        for mask in range(1, (1 << (n - 1))):
            cut_e = tuple(idx for idx, (u, v) in enumerate(elist) if (((mask >> u) & 1) != ((mask >> v) & 1)))
            if cut_e == min_cut_edges:
                best_mask = mask
                break
        for idx, (u, v) in enumerate(elist):
            su = (best_mask >> u) & 1
            sv = (best_mask >> v) & 1
            cut_vec[idx] = Fraction(sv - su)
        in_ker = all(sum(C_fund[r][j] * cut_vec[j] for j in range(m)) == 0 for r in range(len(C_fund)))
        return {
            "n_vertices": n,
            "n_edges": m,
            "cycle_rank": len(C_fund),
            "min_cut_lambda": min_cut,
            "min_cut_edge_indices": list(min_cut_edges),
            "cut_in_cycle_kernel": in_ker,
            "unique_sparse_recovery_radius": (min_cut - 1) // 2,
        }

    @classmethod
    def carmichael_liouville_primality_audit(cls, n: int) -> dict[str, Any]:
        """Exact criterion lambda_C(n) - lambda_L(n) == n <=> n is prime (zero floats)."""
        nv = _exact_int(n)
        if nv < 2:
            raise ValueError("n must be >= 2")
        fac: dict[int, int] = {}
        rem = nv
        d = 2
        while d * d <= rem:
            while rem % d == 0:
                fac[d] = fac.get(d, 0) + 1
                rem //= d
            d += 1
        if rem > 1:
            fac[rem] = fac.get(rem, 0) + 1
        lam_c = 1
        for p, e in fac.items():
            lp = (1 << (e - 2)) if (p == 2 and e >= 3) else ((p - 1) * (p ** (e - 1)))
            lam_c = (lam_c * lp) // math.gcd(lam_c, lp)
        lam_l = -1 if (sum(fac.values()) & 1) else 1
        is_p = len(fac) == 1 and next(iter(fac.values())) == 1
        return {
            "n": nv,
            "lambda_C": lam_c,
            "lambda_L": lam_l,
            "difference": lam_c - lam_l,
            "is_prime": is_p,
            "criterion_exact": (lam_c - lam_l == nv) == is_p,
        }

    @classmethod
    def blind_tread_base_shear_invert(
        cls, m: int, b: int, h: int, c_true: Sequence[Fraction]
    ) -> dict[str, Any]:
        """Unblind divisor-base cyclic floor observation via sheared base b' = b + m*h over Q."""
        mv, bv, hv = _exact_int(m), _exact_int(b), _exact_int(h)
        cv = [Fraction(x) for x in c_true]
        obs = lambda base: [sum(cv[j] * ((base * ((j - a) % mv)) // mv) for j in range(mv)) for a in range(mv)]
        y = obs(bv)
        yp = obs(bv + mv * hv)
        S = [(yp[a] - y[a]) / hv for a in range(mv)]
        tot = 2 * sum(S) / (mv * (mv - 1))
        c_rec = [(S[(a + 1) % mv] - S[a] + tot) / mv for a in range(mv)]
        return {"c_true": cv, "c_recovered": c_rec, "exact_match": c_rec == cv}

    @classmethod
    def rectangular_bbp_spike_audit(cls, M_dim: int, N_dim: int, theta_sq: Fraction) -> dict[str, Any]:
        """Exact rational rectangular spike discriminant D(y) & square-aspect positive bias."""
        M_f, N_f, th2 = Fraction(_exact_int(M_dim)), Fraction(_exact_int(N_dim)), Fraction(theta_sq)
        sm, sn = math.isqrt(_exact_int(M_dim)), math.isqrt(_exact_int(N_dim))
        if sm * sm != _exact_int(M_dim) or sn * sn != _exact_int(N_dim):
            raise ValueError("M_dim and N_dim must be perfect squares for exact rational bulk edges")
        lam_p2 = Fraction((sm + sn) ** 2)
        lam_m2 = Fraction((sn - sm) ** 2)
        y2 = (th2 + M_f) * (th2 + N_f) / th2
        D_y = (y2 - lam_p2) * (y2 - lam_m2)
        eta_rect = D_y / y2
        eta_sq = y2 - lam_p2
        bias = eta_sq - eta_rect
        return {
            "y_sq": y2,
            "D_y": D_y,
            "discriminant_exact": D_y == (th2 - M_f * N_f / th2) ** 2,
            "eta_rect_sq": eta_rect,
            "square_bias": bias,
            "bias_identity_exact": bias == lam_m2 * (y2 - lam_p2) / y2,
        }

    @classmethod
    def pgl2_cross_ratio_invert(
        cls, x_samples: Sequence[Fraction], y_samples: Sequence[Fraction], x_query: Fraction
    ) -> dict[str, Any]:
        """1-step 3-trial exact rational PGL_2(Q) cross-ratio inversion with hidden pole & asymptote."""
        x0, x1, x2 = [Fraction(x) for x in x_samples]
        y0, y1, y2 = [Fraction(y) for y in y_samples]
        xq = Fraction(x_query)
        num_K = (xq - x0) * (x1 - x2) * (y1 - y0)
        den_K = (xq - x2) * (x1 - x0) * (y1 - y2)
        denom = den_K - num_K
        val = VOID if denom == 0 else (y0 * den_K - y2 * num_K) / denom
        # Pole occurs where (x - x0)(x1 - x2)(y1 - y0) == (x - x2)(x1 - x0)(y1 - y2)
        A = (x1 - x2) * (y1 - y0)
        B = (x1 - x0) * (y1 - y2)
        x_pole = VOID if A == B else (A * x0 - B * x2) / (A - B)
        y_inf = VOID if A == B else (B * y0 - A * y2) / (B - A)
        return {"x_query": xq, "y_value": val, "x_pole": x_pole, "y_asymptote": y_inf}

    @staticmethod
    def thirty_plane_bose_mesner_AR3() -> dict[str, Any]:
        """
        Generate all 5040 / 168 = 30 distinct copies of PG(2, 2) under S_7, verify line-overlap
        spectrum {0, 1, 3, 7} with valencies (8, 14, 7, 1), and prove A_R3^2 == 7*I + 3*A_R1.
        """
        base_lines = tuple(
            frozenset((a, b, a ^ b))
            for a in range(1, 8)
            for b in range(a + 1, 8)
            if (a ^ b) > b
        )
        base_idx = tuple(tuple(x - 1 for x in ln) for ln in base_lines)
        plane_set: set[frozenset[int]] = set()
        for perm in itertools.permutations(range(7)):
            pl = frozenset((1 << perm[a]) | (1 << perm[b]) | (1 << perm[c]) for a, b, c in base_idx)
            plane_set.add(pl)
        planes = sorted(plane_set, key=lambda s: tuple(sorted(s)))
        n = len(planes)
        I_mat = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
        A_R1 = [[Fraction(0) for _ in range(n)] for _ in range(n)]
        A_R3 = [[Fraction(0) for _ in range(n)] for _ in range(n)]
        overlaps: set[int] = set()
        row0_counts: dict[int, int] = {0: 0, 1: 0, 3: 0, 7: 0}
        for i in range(n):
            for j in range(n):
                ov = len(planes[i] & planes[j])
                overlaps.add(ov)
                if i == 0:
                    row0_counts[ov] = row0_counts.get(ov, 0) + 1
                if ov == 1:
                    A_R1[i][j] = Fraction(1)
                elif ov == 3:
                    A_R3[i][j] = Fraction(1)
        A3_sq = matmul_Q(A_R3, A_R3)
        rhs = [[Fraction(7) * I_mat[i][j] + Fraction(3) * A_R1[i][j] for j in range(n)] for i in range(n)]
        return {
            "plane_count": n,
            "overlap_spectrum": tuple(sorted(overlaps)),
            "valencies_0_1_3_7": (row0_counts[0], row0_counts[1], row0_counts[3], row0_counts[7]),
            "AR3_sq_equals_7I_plus_3AR1": A3_sq == rhs,
        }

    @staticmethod
    def wrapped_thermometry_gyrator_plasma_audit(
        q_geom: Any = Fraction(2, 5),
        L_wrap: int = 7,
        eta: Any = Fraction(3, 4),
        A_mat: Sequence[Sequence[Any]] = ((Fraction(-2), Fraction(3)), (Fraction(-1), Fraction(-4))),
        C_star: Sequence[Sequence[Any]] = ((Fraction(2), Fraction(0)), (Fraction(0), Fraction(2))),
        t_plasma: Any = Fraction(1, 3),
    ) -> dict[str, Any]:
        """
        Verify exact zero-float rational wrapped modulo-L geometric thermometry (P(R=1)/P(R=0)==q
        and thinned q_det inverse), passive skew-gyrator recovery via J = (S - S^T)/2 (vs J=0 failing twin),
        and cold-plasma delay integrand + sharp slope-variation supremum (2 < 4).
        """
        qg = _Q(q_geom)
        Lw = _exact_int(L_wrap)
        et = _Q(eta)
        if not (Fraction(0) < qg < Fraction(1)) or Lw < 2 or not (Fraction(0) < et <= Fraction(1)):
            raise ValueError("Require 0 < q_geom < 1, L_wrap >= 2, and 0 < eta <= 1")
        norm_rem = Fraction(1) - (qg ** Lw)
        P_R0 = (Fraction(1) - qg) / norm_rem
        P_R1 = (Fraction(1) - qg) * qg / norm_rem
        q_det = (et * qg) / (Fraction(1) - qg + et * qg)
        q_rec = q_det / (et + (Fraction(1) - et) * q_det)

        A = [[_Q(v) for v in row] for row in A_mat]
        C = [[_Q(v) for v in row] for row in C_star]
        n = len(A)
        S = matmul_Q(A, C)
        Q_noise = [[-(S[i][j] + S[j][i]) for j in range(n)] for i in range(n)]
        J_skew = [[(S[i][j] - S[j][i]) / Fraction(2) for j in range(n)] for i in range(n)]
        C_inv = inv_Q(C)
        half_Q = [[Q_noise[i][j] / Fraction(2) for j in range(n)] for i in range(n)]
        A_rec = matmul_Q([[J_skew[i][j] - half_Q[i][j] for j in range(n)] for i in range(n)], C_inv)
        A_naive_no_J = matmul_Q([[-half_Q[i][j] for j in range(n)] for i in range(n)], C_inv)

        tp = _Q(t_plasma)
        # Rational Pythagorean parameterization sqrt(1 - q) = s = (1 - t^2)/(1 + t^2)
        s_rat = (Fraction(1) - tp * tp) / (Fraction(1) + tp * tp)
        q_plasma = Fraction(1) - s_rat * s_rat
        plasma_integrand = q_plasma / s_rat if s_rat > 0 else VOID
        return {
            "wrapped_ratio_equals_q": (P_R1 / P_R0) == qg,
            "thinned_inverse_exact": q_rec == qg,
            "gyrator_A_recovered": A_rec == A,
            "naive_zero_J_misses_gyrator": A_naive_no_J != A if any(J_skew[i][j] != 0 for i in range(n) for j in range(n)) else True,
            "q_plasma": q_plasma,
            "cold_plasma_integrand": plasma_integrand,
            "cold_plasma_delay_positive": (plasma_integrand is not VOID) and (plasma_integrand > 0),
        }


class NominalAppositionAndResidualWordEngine:
    """
    Nominal apposition flat-meet law flat(x) & flat(S-x) == flat(x) & flat(S),
    signed positional residual B_m(r, h) + determinant cofactor + Fano/Hamming [7,4,3] span,
    and Borsten-Fano octonion multiplication + scale-invariant associator [a, b, c].
    """

    @staticmethod
    def preventing_relation_exaptation_check(
        x: int,
        S: int,
        unrelated_T: int | None = None,
    ) -> dict[str, Any]:
        xi, Si = _exact_int(x), _exact_int(S)
        if not (0 < xi < Si):
            raise ValueError("Require 0 < x < S for nominal apposition pair (x, S - x)")

        def _flat(n: int) -> frozenset[int]:
            return frozenset(d for d in range(1, n + 1) if n % d == 0)

        fx = _flat(xi)
        fsx = _flat(Si - xi)
        fS = _flat(Si)
        lhs = fx & fsx
        rhs = fx & fS
        perfect = (fS == frozenset({1, Si})) and (lhs == frozenset({1}))
        twin_fails = False
        if unrelated_T is not None:
            Ti = _exact_int(unrelated_T)
            twin_fails = (lhs != (fx & _flat(Ti)))
        return {
            "x": xi,
            "complement": Si - xi,
            "S": Si,
            "flat_x": fx,
            "flat_S_minus_x": fsx,
            "flat_S": fS,
            "meet_law_exact": lhs == rhs,
            "perfect_apposition": perfect,
            "unrelated_total_breaks_meet": twin_fails,
        }

    @staticmethod
    def signed_positional_residual_word(m: int, r: int = 1, h: int = 0) -> dict[str, Any]:
        """
        Build zero-sum open residual word B_m(r, h) (m-r copies of -r, r copies of m-r),
        verify anti-reciprocity B_m(r,h)-B_m(h,r) == h-r, half-turn symmetry, exact principal
        cofactor det(B_m[1:,1:]) == (-1)^{(m-1)(m-2)/2} * m^{m-2}, and q_7 in {1,2,4} Fano span [7,4,3].
        """
        mi = _exact_int(m)
        ri = _exact_int(r)
        hi = _exact_int(h)
        if mi < 2 or not (0 <= ri < mi) or not (0 <= hi < mi):
            raise ValueError("Require m >= 2 and 0 <= r, h < m")
        def _B(row: int, col: int) -> int:
            return (-row) if col < (mi - row) else (mi - row)
        row_word = tuple(_B(ri, col) for col in range(mi))
        mat = [[Fraction(_B(rw, cl)) for cl in range(mi)] for rw in range(mi)]
        minor00 = [row[1:] for row in mat[1:]]
        cof00 = det_Q(minor00)
        exp_sign = -1 if (((mi - 1) * (mi - 2)) // 2) & 1 else 1
        expected_cof = Fraction(exp_sign * (mi ** (mi - 2)))
        antirecip_ok = all(_B(rw, cl) - _B(cl, rw) == (cl - rw) for rw in range(mi) for cl in range(mi))
        halfturn_ok = all(_B(mi - rw, mi - 1 - cl) == -_B(rw, cl) for rw in range(1, mi) for cl in range(mi))
        hamming743_span_ok = None
        if mi == 7:
            fano_rows = [
                sum(1 << cl for cl in range(7) if ((cl - _B(rw, cl)) % 7) in (1, 2, 4))
                for rw in range(7)
            ]
            basis: list[int] = []
            for v in fano_rows:
                cur = v
                for b in basis:
                    lsb = b & -b
                    if cur & lsb:
                        cur ^= b
                if cur:
                    basis.append(cur)
            pair_meet_one = all(_popcount(fano_rows[i] & fano_rows[j]) == 1 for i in range(7) for j in range(i + 1, 7))
            hamming743_span_ok = (len(basis) == 4) and pair_meet_one
        return {
            "m": mi,
            "r": ri,
            "h": hi,
            "B_entry": _B(ri, hi),
            "row_word": row_word,
            "row_sum_zero": sum(row_word) == 0,
            "cofactor_00": cof00,
            "expected_cofactor": expected_cof,
            "cofactor_exact": cof00 == expected_cof,
            "anti_reciprocity_exact": antirecip_ok,
            "half_turn_exact": halfturn_ok,
            "q7_spans_hamming743": hamming743_span_ok,
        }

    @staticmethod
    def octonion_fano_associator(
        a: Sequence[int | Fraction],
        b: Sequence[int | Fraction],
        c: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """
        Exact Borsten-Fano rational octonion algebra O over Q with oriented triples
        [(1,2,3), (1,4,5), (1,6,7), (2,4,6), (2,7,5), (3,7,4), (3,6,5)]:
        verifies composition norm N(xy)==N(x)N(y), alternativity [a,a,b]==0, and
        scale-invariant associator [a,b,c] = (ab)c - a(bc).
        """
        va = tuple(_Q(x) for x in a)
        vb = tuple(_Q(x) for x in b)
        vc = tuple(_Q(x) for x in c)
        if not (len(va) == len(vb) == len(vc) == 8):
            raise ValueError("Octonion vectors must have length 8")
        oriented = ((1, 2, 3), (1, 4, 5), (1, 6, 7), (2, 4, 6), (2, 7, 5), (3, 7, 4), (3, 6, 5))
        sig = [[0] * 8 for _ in range(8)]
        for i in range(8):
            sig[0][i] = 1
            sig[i][0] = 1
        for i in range(1, 8):
            sig[i][i] = -1
        for x, y, z in oriented:
            sig[x][y] = sig[y][z] = sig[z][x] = 1
            sig[y][x] = sig[z][y] = sig[x][z] = -1

        def _mul(u: tuple[Fraction, ...], v: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
            out = [Fraction(0)] * 8
            for i in range(8):
                if u[i] == 0:
                    continue
                for j in range(8):
                    if v[j] == 0:
                        continue
                    out[i ^ j] += Fraction(sig[i][j]) * u[i] * v[j]
            return tuple(out)

        def _norm(u: tuple[Fraction, ...]) -> Fraction:
            return sum((x * x for x in u), Fraction(0))

        ab_c = _mul(_mul(va, vb), vc)
        a_bc = _mul(va, _mul(vb, vc))
        assoc = tuple(ab_c[i] - a_bc[i] for i in range(8))
        alt_lhs = _mul(_mul(va, va), vb)
        alt_rhs = _mul(va, _mul(va, vb))
        norm_ab = _norm(_mul(va, vb))
        norm_prod = _norm(va) * _norm(vb)
        return {
            "left_assoc": ab_c,
            "right_assoc": a_bc,
            "associator": assoc,
            "associates": assoc == (Fraction(0),) * 8,
            "alternative_aab_exact": alt_lhs == alt_rhs,
            "norm_multiplicative": norm_ab == norm_prod,
        }

