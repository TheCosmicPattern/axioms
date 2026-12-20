"""Spectral response routing, boundary/cavity equipoise, Jacobi/Loewner positivity, measure concentration, complex/harmonic DFT, and discrete PDEs."""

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

from .kernel import Whole
from .incidence_and_codes import CyclotomicTransducerAndNumberEngine
from .completion_info_and_logic import CertifiedInterval

class SpectralResponseAndRoutingEngine:
    """Exact zero-float engines for reversible bare-metal transfer semigroups, two-sided
    evolution-refinement nabla, block coercivity, metric-adjoint causal operators,
    Gram-inverse leverage, directed covering, rate lumping, formation rank, and Euler mode recovery."""

    @staticmethod
    def bare_metal_flex_transfer_audit() -> dict[str, Any]:
        """Exact reversible 14-bit flex transducer on 16,384 states with full BFS transitivity."""
        gens = ((0, 0), (1, 16), (2, 32), (4, 64), (8, 112), (16, 48), (32, 64), (64, 64))

        def F(d: int, k: int, s: int, r: int) -> tuple[int, int]:
            s2 = s ^ d
            return s2, (11 * (r ^ s2 ^ k) + 7) & 127

        def Finv(d: int, k: int, s2: int, r2: int) -> tuple[int, int]:
            return s2 ^ d, ((35 * (r2 - 7)) & 127) ^ s2 ^ k

        inv_ok = all(Finv(d, k, *F(d, k, s, r)) == (s, r) for d, k in gens for s in range(0, 128, 19) for r in range(0, 128, 23))
        visited = bytearray(16384)
        q = [0]
        visited[0] = 1
        head = 0
        while head < len(q):
            st = q[head]
            head += 1
            s, r = st >> 7, st & 127
            for d, k in gens:
                s2, r2 = F(d, k, s, r)
                nxt = (s2 << 7) | r2
                if not visited[nxt]:
                    visited[nxt] = 1
                    q.append(nxt)
        return {"state_count": 16384, "reachable": len(q), "transitive": len(q) == 16384, "inverse_exact": inv_ok}

    @staticmethod
    def gram_leverage_and_directed_cover(vectors: Sequence[Sequence[Any]]) -> dict[str, Any]:
        """Exact rational squared leave-one-out orthogonal residual 1/(G^{-1})_{kk} and asymmetric R^2(i|j)."""
        X = [[_Q(v) for v in row] for row in vectors]
        n = len(X)
        if n < 2:
            raise ValueError("Need at least 2 vectors")
        d = len(X[0])
        if any(len(row) != d for row in X):
            raise ValueError("Ragged vector matrix")
        G = [[sum(X[i][c] * X[j][c] for c in range(d)) for j in range(n)] for i in range(n)]
        det_G = det_Q(G)
        G_inv = inv_Q(G) if det_G != 0 else None
        leverage_resid_sq = [Fraction(1) / G_inv[k][k] for k in range(n)] if G_inv is not None else None
        # Pairwise asymmetric directed covering residual R^2(i | j) = ||v_i||^2 - <v_i, v_j>^2 / ||v_j||^2
        directed_cover_sq: list[list[Any]] = []
        for i in range(n):
            row_r: list[Any] = []
            for j in range(n):
                if i == j or G[j][j] == 0:
                    row_r.append(Fraction(0) if i == j else VOID)
                else:
                    row_r.append(G[i][i] - (G[i][j] * G[i][j]) / G[j][j])
            directed_cover_sq.append(row_r)
        is_symmetric = all(directed_cover_sq[i][j] == directed_cover_sq[j][i] for i in range(n) for j in range(n))
        return {
            "n": n,
            "d": d,
            "gram_invertible": det_G != 0,
            "leverage_resid_sq": leverage_resid_sq,
            "directed_cover_sq": directed_cover_sq,
            "directed_cover_symmetric": is_symmetric,
        }

    @staticmethod
    def affine_formation_compatibility(positions: Sequence[Sequence[Any]], velocities: Sequence[Sequence[Any]]) -> dict[str, Any]:
        """Exact rational rank test: V_i = A X_i + c iff rank([1, X, V]) == rank([1, X])."""
        X = [[_Q(v) for v in row] for row in positions]
        V = [[_Q(v) for v in row] for row in velocities]
        if len(X) != len(V) or not X:
            raise ValueError("positions and velocities must be nonempty and equal length")
        M_base = [[Fraction(1)] + row for row in X]
        M_joint = [[Fraction(1)] + X[i] + V[i] for i in range(len(X))]
        rk_base = len(M_base[0]) - len(nullspace_Q(M_base))
        rk_joint = len(M_joint[0]) - len(nullspace_Q(M_joint))
        return {
            "body_count": len(X),
            "rank_1X": rk_base,
            "rank_1XV": rk_joint,
            "rank_defect": rk_joint - rk_base,
            "affine_compatible": rk_joint == rk_base,
        }

    @staticmethod
    def markov_lumping_audit(Q: Sequence[Sequence[Any]], P: Sequence[Sequence[Any]], B: Sequence[Sequence[Any]]) -> dict[str, Any]:
        """Exact continuous-time Markov lumping closure check Q*P == P*B."""
        Qm = [[_Q(v) for v in r] for r in Q]
        Pm = [[_Q(v) for v in r] for r in P]
        Bm = [[_Q(v) for v in r] for r in B]
        QP = matmul_Q(Qm, Pm)
        PB = matmul_Q(Pm, Bm)
        defect = [[QP[i][j] - PB[i][j] for j in range(len(PB[0]))] for i in range(len(PB))]
        closed = all(v == 0 for row in defect for v in row)
        return {"closed": closed, "defect_matrix": defect}

    @staticmethod
    def euler_mode_multiplicity_recovery(p_seq: Sequence[Any]) -> list[Fraction]:
        """Exact Mobius recovery of mode multiplicities g(1..N) from P(x) = prod (1 - x^j)^{-g(j)}."""
        ps = [_Q(v) for v in p_seq]
        if len(ps) < 2 or ps[0] != 1:
            raise ValueError("Require p_seq[0] == 1 and len >= 2")
        N = len(ps) - 1
        C = [Fraction(0)] * (N + 1)
        for n in range(1, N + 1):
            C[n] = Fraction(n) * ps[n] - sum(C[k] * ps[n - k] for k in range(1, n))
        mu = [0] * (N + 1)
        mu[1] = 1
        for i in range(1, N + 1):
            for j in range(2 * i, N + 1, i):
                mu[j] -= mu[i]
        return [sum(mu[d] * C[n // d] for d in range(1, n + 1) if n % d == 0) / Fraction(n) for n in range(1, N + 1)]

    @staticmethod
    def pack_prime_powers(seq: Sequence[int]) -> int:
        """Non-positional framed prime-power packing 2^{k+1} * prod p_{j+1}^{v_j + 1}."""
        vals = [_exact_int(v) for v in seq]
        if any(v < 0 for v in vals):
            raise ValueError("Sequence entries must be nonnegative integers")
        primes: list[int] = [2]
        cand = 3
        while len(primes) < len(vals) + 1:
            if all(cand % pr_i != 0 for pr_i in primes):
                primes.append(cand)
            cand += 2
        acc = 2 ** (len(vals) + 1)
        for j, v in enumerate(vals):
            acc *= primes[j + 1] ** (v + 1)
        return acc

    @staticmethod
    def unpack_prime_powers(packed: int) -> list[int]:
        """Exact valuation inverse rejecting extraneous prime factors."""
        rem = _exact_int(packed)
        if rem < 2 or rem % 2 != 0:
            raise ValueError("Invalid packed integer")
        k2 = 0
        while rem % 2 == 0:
            rem //= 2
            k2 += 1
        k_len = k2 - 1
        primes: list[int] = [2]
        cand = 3
        while len(primes) < k_len + 1:
            if all(cand % pr_i != 0 for pr_i in primes):
                primes.append(cand)
            cand += 2
        out: list[int] = []
        for j in range(k_len):
            pj = primes[j + 1]
            e = 0
            while rem % pj == 0:
                rem //= pj
                e += 1
            if e < 1:
                raise ValueError(f"Missing required prime factor {pj}")
            out.append(e - 1)
        if rem != 1:
            raise ValueError(f"Extraneous prime factor residual {rem}")
        return out

    @classmethod
    def causal_spectral_action(
        cls,
        a_vals: Sequence[Any],
        tau: Any = 20,
        overlap_a: Any = Fraction(1, 20),
        p_mix: Any = Fraction(1, 2),
        k_orth: int = 4,
    ) -> dict[str, Any]:
        """
        Causal spectral action L(X, Y) = sum a_i^2 - (sum a_i)^2 / (2n) == sum_{i,j}(a_i - a_j)^2 / (4n)
        and exact 2-direction / k-orthogonal rank-1 overlap action S(p) over Q.
        """
        a = [_Q(v) for v in a_vals]
        m = len(a)
        if m < 2 or (m % 2) != 0:
            raise ValueError("a_vals must be padded to even length 2n >= 2")
        sum_a = sum(a, Fraction(0))
        L_direct = sum(x * x for x in a) - (sum_a * sum_a) / Fraction(m)
        L_pairwise = sum((a[i] - a[j]) ** 2 for i in range(m) for j in range(m)) / Fraction(2 * m)
        T = _Q(tau)
        a_ov = _Q(overlap_a)
        p = _Q(p_mix)
        T4 = T ** 4
        half_T4 = T4 / Fraction(2)
        S_quad = T4 * (((Fraction(1) + a_ov) / Fraction(4)) + (Fraction(1) - a_ov) * ((p - Fraction(1, 2)) ** 2))
        K_mat = [[half_T4, half_T4 * a_ov], [half_T4 * a_ov, half_T4]]
        p_vec = [p, Fraction(1) - p]
        S_bilin = sum(K_mat[i][j] * p_vec[i] * p_vec[j] for i in range(2) for j in range(2))
        S_single = half_T4
        S_orth_k = half_T4 / Fraction(_exact_int(k_orth))
        return {
            "L_direct": L_direct,
            "L_pairwise": L_pairwise,
            "spectral_action_identity_exact": (L_direct == L_pairwise) and (L_direct >= 0),
            "vanishes_iff_all_equal": (L_direct == 0) == (len(set(a)) <= 1),
            "S_p_quadratic": S_quad,
            "S_p_bilinear": S_bilin,
            "rank1_overlap_identity_exact": S_quad == S_bilin,
            "S_single_dirac": S_single,
            "S_orthogonal_k": S_orth_k,
        }


class BoundarySpectralAndPhysicalResponseEngine:
    """Exact boundary-triple, moment-butterfly, hypocoercive observability, lumping refinement & chart-jet engines."""

    @staticmethod
    def dither_residual_decode(
        L: Sequence[Sequence[Fraction]],
        F0: Sequence[Sequence[Fraction]],
        b: Sequence[Sequence[Fraction]],
        D: Sequence[Sequence[Fraction]],
    ) -> dict[str, Any]:
        """Solve unique dither residual r in col(D) for L(F0 + r) == b iff LD is invertible."""
        LD = matmul_Q(L, D)
        if det_Q(LD) == Fraction(0):
            return {"unique": False, "residual": None}
        LF0 = matmul_Q(L, F0)
        rhs = [[b[i][0] - LF0[i][0]] for i in range(len(b))]
        alpha = matmul_Q(inv_Q(LD), rhs)
        r_dec = matmul_Q(D, alpha)
        check_b = matmul_Q(L, [[F0[i][0] + r_dec[i][0]] for i in range(len(F0))])
        return {"unique": True, "residual": r_dec, "exact_match": check_b == [list(row) for row in b]}

    @staticmethod
    def cyclic_block_monodromy_audit(
        Ts: Sequence[Sequence[Sequence[Fraction]]],
        z: Fraction,
    ) -> dict[str, Any]:
        """Verify det(I_{Ld} - z Phi_cyclic) == det(I_d - z^L M_0) for L cyclic d x d transition blocks."""
        L = len(Ts)
        d = len(Ts[0])
        Phi = [[Fraction(0)] * (L * d) for _ in range(L * d)]
        for i in range(L):
            ni = (i + 1) % L
            for r in range(d):
                for c in range(d):
                    Phi[d * ni + r][d * i + c] = Ts[i][r][c]
        M0 = [list(row) for row in Ts[L - 1]]
        for i in range(L - 2, -1, -1):
            M0 = matmul_Q(M0, Ts[i])
        lhs = det_Q([[(Fraction(1) if r == c else Fraction(0)) - z * Phi[r][c] for c in range(L * d)] for r in range(L * d)])
        rhs = det_Q([[(Fraction(1) if r == c else Fraction(0)) - (z ** L) * M0[r][c] for c in range(d)] for r in range(d)])
        return {"lhs": lhs, "rhs": rhs, "monodromy": M0, "exact_match": lhs == rhs}

    @staticmethod
    def desnanot_jacobi_qd_audit(moments: Sequence[Fraction], n: int, s: int) -> dict[str, Any]:
        """Verify shifted moment-determinant butterfly Delta_{n,s}*Delta_{n,s+2} - Delta_{n,s+1}^2 == Delta_{n+1,s}*Delta_{n-1,s+2}."""
        def hdet(sz: int, sh: int) -> Fraction:
            if sz == 0:
                return Fraction(1)
            return det_Q([[moments[sh + i + j] for j in range(sz)] for i in range(sz)])

        lhs = hdet(n, s) * hdet(n, s + 2) - (hdet(n, s + 1) ** 2)
        rhs = hdet(n + 1, s) * hdet(n - 1, s + 2)
        return {"lhs": lhs, "rhs": rhs, "exact_match": lhs == rhs}

    @staticmethod
    def hypocoercive_observability_audit(
        A: Sequence[Sequence[Fraction]],
        c_row: Sequence[Fraction],
    ) -> dict[str, Any]:
        """Compute exact rational observability rank of [c; cA; ...; cA^{n-1}]."""
        n = len(A)
        rows = [list(c_row)]
        cur = [list(c_row)]
        for _ in range(n - 1):
            cur = matmul_Q(cur, A)
            rows.append(cur[0])
        rk = n - len(nullspace_Q(rows))
        return {"dim": n, "observability_rank": rk, "fully_observable": rk == n}

    @staticmethod
    def markov_lumping_coarsest_refinement(
        n_states: int,
        arcs: Sequence[tuple[int, int]],
        init_part: Sequence[int],
    ) -> dict[str, Any]:
        """Compute exact coarsest lumpable refinement cascade from an initial partition on a directed graph."""
        n_states = _exact_int(n_states)
        adj: list[list[int]] = [[] for _ in range(n_states)]
        for u, v in arcs:
            adj[_exact_int(u)].append(_exact_int(v))
        part = [_exact_int(c) for c in init_part]
        counts = [len(set(part))]
        while True:
            sigs = []
            for x in range(n_states):
                row_c: dict[int, int] = {}
                for y in adj[x]:
                    cl = part[y]
                    row_c[cl] = row_c.get(cl, 0) + 1
                sigs.append((part[x], tuple(sorted(row_c.items()))))
            uniq = {s: idx for idx, s in enumerate(sorted(set(sigs)))}
            new_part = [uniq[s] for s in sigs]
            if len(set(new_part)) == len(set(part)):
                break
            part = new_part
            counts.append(len(set(part)))
        return {"class_count_cascade": counts, "final_class_count": counts[-1], "initial_lumpable": len(counts) == 1}

    @staticmethod
    def c6_helical_emergent_equipoise(
        kap: Sequence[Fraction],
        F_vec: Sequence[Fraction],
    ) -> dict[str, Any]:
        """Verify D_3^2 = -3I and 3/2 cosine-sine emergent equipoise on the zero-sum plane 1^perp in Q^3."""
        k_col = [[Fraction(v)] for v in kap]
        F_col = [[Fraction(v)] for v in F_vec]
        U3 = [[Fraction(0), Fraction(0), Fraction(1)], [Fraction(1), Fraction(0), Fraction(0)], [Fraction(0), Fraction(1), Fraction(0)]]
        U3i = [[Fraction(0), Fraction(1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(1)], [Fraction(1), Fraction(0), Fraction(0)]]
        D3 = [[U3[i][j] - U3i[i][j] for j in range(3)] for i in range(3)]
        D3sq_k = matmul_Q(matmul_Q(D3, D3), k_col)
        complex_ok = D3sq_k == [[-Fraction(3) * k_col[i][0]] for i in range(3)]
        k_rots = [k_col, matmul_Q(U3, k_col), matmul_Q(U3i, k_col)]
        D3F = matmul_Q(D3, F_col)
        sum_cos2 = sum(sum(kr[i][0] * F_col[i][0] for i in range(3)) ** 2 for kr in k_rots)
        sum_sin2 = sum(sum(kr[i][0] * D3F[i][0] for i in range(3)) ** 2 for kr in k_rots) / Fraction(3)
        target = Fraction(3, 2) * sum(k_col[i][0] ** 2 for i in range(3)) * sum(F_col[i][0] ** 2 for i in range(3))
        return {"complex_structure_ok": complex_ok, "sum_cos2": sum_cos2, "sum_sin2_scaled": sum_sin2, "target": target, "equipoise_exact": complex_ok and sum_cos2 == sum_sin2 == target}

    @staticmethod
    def symmetric_hessian_consistency_audit(
        dA: Sequence[Fraction],
        dB: Sequence[Fraction],
        d_plus: Sequence[Fraction],
        d_minus: Sequence[Fraction],
    ) -> dict[str, Any]:
        """Verify exact parallelogram consistency d(u+v) + d(u-v) == 2*d(u) + 2*d(v) for a common symmetric curvature."""
        lhs = tuple(Fraction(p) + Fraction(m) for p, m in zip(d_plus, d_minus))
        rhs = tuple(2 * Fraction(a) + 2 * Fraction(b) for a, b in zip(dA, dB))
        defect = tuple(l - r for l, r in zip(lhs, rhs))
        return {"consistent": lhs == rhs, "defect": defect}

    @staticmethod
    def seked_rwy_rational_circle_and_reciprocity(t: Fraction) -> dict[str, Any]:
        """Exact rational circle point ((1-t^2)/(1+t^2), 2t/(1+t^2)) and squared frequency-shift factor."""
        t = Fraction(t)
        x = (1 - t * t) / (1 + t * t)
        y = (2 * t) / (1 + t * t)
        k_sq = (1 + x) / (1 - x) if x != 1 else VOID
        return {"x": x, "y": y, "on_unit_circle": (x * x + y * y) == Fraction(1), "k_sq": k_sq}

    @staticmethod
    def probe_harmonic_degeneracy_audit(
        configs: Sequence[tuple[Sequence[tuple[Any, Any]], Any]] | None = None,
    ) -> dict[str, Any]:
        """
        Audit multi-species linear probe characteristics I(U) = -(J_tot + S_e) + sum(J_i / W_i)*U,
        proving distinct microscopic mixtures share identical intercept & slope.
        """
        if configs is None:
            configs = (
                ([(10, 10)], 2),
                ([(8, 8)], 4),
                ([(2, 4), (3, 10), (5, 25)], 2),
            )
        rows = []
        sigs = set()
        micros = set()
        for pairs, s_e in configs:
            se_q = _Q(s_e)
            norm_pairs = tuple((_Q(j_i), _Q(w_i)) for j_i, w_i in pairs)
            j_tot = sum((j_i for j_i, _ in norm_pairs), Fraction(0))
            intercept = -(j_tot + se_q)
            slope = sum((j_i / w_i for j_i, w_i in norm_pairs), Fraction(0))
            sigs.add((intercept, slope))
            micros.add((norm_pairs, se_q))
            rows.append({"pairs": norm_pairs, "S_e": se_q, "intercept": intercept, "slope": slope})
        return {
            "configs": tuple(rows),
            "macro_signatures": tuple(sorted(sigs)),
            "distinct_macro_signatures": len(sigs),
            "distinct_micro_configs": len(micros),
            "degenerate_fiber": len(sigs) == 1 and len(micros) > 1,
        }

    @staticmethod
    def thermal_cov_and_occupancy_ceiling(
        weights: Sequence[Any] = (1, 2, 3, 4),
        coords: Sequence[Sequence[Any]] = ((0, 0), (0, 1), (1, 0), (1, 1)),
        q: Any = Fraction(1, 2),
    ) -> dict[str, Any]:
        """
        Compute exact integer/rational scaled covariance Z^2 * Cov(weights, coords),
        determinant, and algebraic single-occupancy thermal variance ceiling 4q(1-q) == 1 - (2q-1)^2 <= 1.
        """
        ws = [_Q(w) for w in weights]
        xs = [[_Q(v) for v in pt] for pt in coords]
        if not ws or len(ws) != len(xs):
            raise ValueError("weights and coords must have equal positive length")
        d = len(xs[0])
        Z = sum(ws, Fraction(0))
        if Z == 0:
            raise ValueError("Total weight Z must be nonzero")
        means = [sum(ws[k] * xs[k][a] for k in range(len(ws))) for a in range(d)]
        Z2_cov = [
            [
                Z * sum(ws[k] * xs[k][a] * xs[k][b] for k in range(len(ws))) - means[a] * means[b]
                for b in range(d)
            ]
            for a in range(d)
        ]
        det_cov = det_Q(Z2_cov)
        qq = _Q(q)
        var_q = Fraction(4) * qq * (Fraction(1) - qq)
        ceiling_rhs = Fraction(1) - (Fraction(2) * qq - Fraction(1)) ** 2
        in_unit = (Fraction(0) <= qq <= Fraction(1))
        return {
            "Z": Z,
            "Z2_cov": Z2_cov,
            "det_Z2_cov": det_cov,
            "q": qq,
            "normalized_var_4q1mq": var_q,
            "ceiling_identity_exact": var_q == ceiling_rhs,
            "le_1_on_unit_interval": (var_q <= Fraction(1)) if in_unit else False,
            "saturates_at_half": (var_q == Fraction(1)) and (qq == Fraction(1, 2)),
        }

    @staticmethod
    def two_chart_jet_chain_rule(
        L: Sequence[Sequence[Any]],
        M: Sequence[Sequence[Sequence[Any]]],
        J: Sequence[Sequence[Any]],
        K: Sequence[Sequence[Sequence[Any]]],
        v: Sequence[Any],
        a: Sequence[Any],
    ) -> dict[str, Any]:
        """
        Verify exact 2-chart second-order jet composition (L, M) o (J, K) == (L*J, L*K + M[J., J.]),
        state inversion back to (v, a), and failing twin omitting M[Jv, Jv].
        """
        n = len(J)
        Jq = [[_Q(x) for x in row] for row in J]
        Lq = [[_Q(x) for x in row] for row in L]
        Kq = [[[_Q(x) for x in r2] for r2 in r1] for r1 in K]
        Mq = [[[_Q(x) for x in r2] for r2 in r1] for r1 in M]
        vq = [_Q(x) for x in v]
        aq = [_Q(x) for x in a]

        def _mv(mat: list[list[Fraction]], vec: list[Fraction]) -> list[Fraction]:
            return [sum(mat[i][j] * vec[j] for j in range(n)) for i in range(n)]

        def _bilin(T: list[list[list[Fraction]]], u1: list[Fraction], u2: list[Fraction]) -> list[Fraction]:
            return [sum(T[c][i][j] * u1[i] * u2[j] for i in range(n) for j in range(n)) for c in range(n)]

        w = _mv(Jq, vq)
        b_kvv = _bilin(Kq, vq, vq)
        b = [x + y for x, y in zip(_mv(Jq, aq), b_kvv)]
        z_step = _mv(Lq, w)
        m_ww = _bilin(Mq, w, w)
        c_step = [x + y for x, y in zip(_mv(Lq, b), m_ww)]

        LJ = matmul_Q(Lq, Jq)
        C_curv = [
            [
                [
                    sum(Lq[r][p] * Kq[p][i][j] for p in range(n))
                    + sum(Mq[r][p][q] * Jq[p][i] * Jq[q][j] for p in range(n) for q in range(n))
                    for j in range(n)
                ]
                for i in range(n)
            ]
            for r in range(n)
        ]
        z_comp = _mv(LJ, vq)
        c_comp = [x + y for x, y in zip(_mv(LJ, aq), _bilin(C_curv, vq, vq))]
        c_naive_omit_M = [x + y for x, y in zip(_mv(LJ, aq), _mv(Lq, b_kvv))]

        LJ_inv = inv_Q(LJ)
        v_rec = _mv(LJ_inv, z_comp)
        a_rec = _mv(LJ_inv, [c_comp[i] - _bilin(C_curv, v_rec, v_rec)[i] for i in range(n)])
        return {
            "z_step": tuple(z_step),
            "c_step": tuple(c_step),
            "chain_rule_exact": (z_step == z_comp) and (c_step == c_comp),
            "inversion_exact": (v_rec == vq) and (a_rec == aq),
            "naive_omits_M_diff": tuple(c_step[i] - c_naive_omit_M[i] for i in range(n)),
        }


class ContinuousEquipoiseAndCavitationEngine:
    """Exact zero-float continuous pair-vs-rest equipoise, one-way smooth seams,
    substance-times-relation moment determinants, rank-1 positive-definite lifts,
    3-state out-of-scope character filtering, and 2D flat-view stretch-curl identities."""

    @staticmethod
    def _to_Q(x: Any) -> Fraction:
        if isinstance(x, bool) or not isinstance(x, (int, Fraction)):
            raise TypeError(f"Expected exact int or Fraction, got {type(x).__name__}")
        return x if isinstance(x, Fraction) else Fraction(x)

    @classmethod
    def pair_rest_equipoise_and_seam_audit(cls, a: Any, b: Any, R_ext: Any, c_lead: Any = 1) -> dict[str, Any]:
        """Compute exact pair-vs-rest balance e = 2*g*R, dg/dtau = 2*(1 - e),
        one-way smooth seam at g = 0, rest slope jump v_b - v_a, and Q[u] seam discriminant 16*c^2*g."""
        fa, fb = cls._to_Q(a), cls._to_Q(b)
        R = cls._to_Q(R_ext)
        c = cls._to_Q(c_lead)
        delta = fb - fa
        if delta == 0:
            raise ValueError("Roots a and b must be distinct for Delta != 0")
        g = (delta * delta) / Fraction(4)
        e = Fraction(2) * g * R
        dg_dtau = Fraction(2) * (Fraction(1) - e)
        v_diff = (Fraction(4) / delta) * (Fraction(1) - e)
        disc_u = Fraction(16) * c * c * g
        return {
            "delta": delta,
            "g": g,
            "equipoise_e": e,
            "dg_dtau": dg_dtau,
            "one_way_seam_at_g0": Fraction(2),
            "v_b_minus_v_a": v_diff,
            "e_from_slope_exact": (Fraction(1) - (delta / Fraction(4)) * v_diff) == e,
            "disc_u": disc_u,
            "disc_u_positive": disc_u > 0,
        }

    @classmethod
    def substance_relation_moment_det(cls, nodes: Sequence[Any], weights: Sequence[Any], order_n: int) -> dict[str, Any]:
        """Compute the determinant of H[i,j] = sum(w*t**(i+j)) over Q.

        A minor contributes its product of weights times its squared
        Vandermonde determinant. With nonnegative weights every term is
        nonnegative, and a term is positive exactly when its n locations
        are distinct and occupied by positive weights. Signed weights may cancel.
        """
        ts = [cls._to_Q(t) for t in nodes]
        ws = [cls._to_Q(w) for w in weights]
        n = _exact_int(order_n)
        if len(ts) != len(ws) or n < 1 or n > len(ts):
            raise ValueError("Require len(nodes) == len(weights) >= order_n >= 1")
        m = len(ts)
        H = [
            [sum(ws[k] * (ts[k] ** (i + j)) for k in range(m)) for j in range(n)]
            for i in range(n)
        ]
        det_direct = det_Q(H)
        det_cb = Fraction(0)
        for comb in itertools.combinations(range(m), n):
            prod_w = Fraction(1)
            for idx in comb:
                prod_w *= ws[idx]
            prod_rel = Fraction(1)
            for a_i in range(n):
                for b_i in range(a_i + 1, n):
                    diff = ts[comb[a_i]] - ts[comb[b_i]]
                    prod_rel *= diff * diff
            det_cb += prod_w * prod_rel
        return {
            "order_n": n,
            "det_moment": det_direct,
            "det_substance_relation": det_cb,
            "exact_match": det_direct == det_cb,
            "strictly_positive": det_direct > 0,
        }

    @classmethod
    def rank1_boundary_lift_and_off_character_audit(
        cls, H_mat: Sequence[Sequence[Any]], y_vec: Sequence[Any], mod_q: int = 12
    ) -> dict[str, Any]:
        """Compute exact rank-1 lift K_N = 1 + y^T H^{-1} y over Q and verify true
        multiplicative 3-state Dirichlet character orthogonality vs naive non-unit inclusion."""
        H = [[cls._to_Q(v) for v in row] for row in H_mat]
        y = [cls._to_Q(v) for v in y_vec]
        H_inv = inv_Q(H)
        quad = sum(y[i] * H_inv[i][j] * y[j] for i in range(len(y)) for j in range(len(y)))
        K_N = Fraction(1) + quad
        q = _exact_int(mod_q)
        if q < 3:
            raise ValueError("mod_q must be >= 3 to admit a nontrivial real Dirichlet character")
        # Construct genuine nontrivial real (quadratic) multiplicative character mod q
        # via prime-power factorization: chi_4 on 2^e (e >= 2) and Legendre symbol (a|p) on odd primes p|q.
        rem = q
        odd_primes: list[int] = []
        if rem % 2 == 0:
            while rem % 2 == 0:
                rem //= 2
        d = 3
        while d * d <= rem:
            if rem % d == 0:
                odd_primes.append(d)
                while rem % d == 0:
                    rem //= d
            d += 2
        if rem > 1:
            odd_primes.append(rem)
        use_chi4 = (q % 4 == 0)

        def _chi(a: int) -> int:
            if math.gcd(a, q) != 1:
                return 0
            val = 1
            if use_chi4:
                if (a % 4) == 3:
                    val = -val
            for p in odd_primes:
                leg = pow(a % p, (p - 1) // 2, p)
                if leg == p - 1:
                    val = -val
            return val

        units = [a for a in range(q) if math.gcd(a, q) == 1]
        chi_map: dict[int, int] = {a: _chi(a) for a in units}
        sum_filtered = sum(chi_map.get(a, 0) for a in range(q))
        sum_naive_off_as_one = sum(chi_map.get(a, 1) for a in range(q))
        sample_pairs = [(a, b) for a in range(min(q, 24)) for b in range(min(q, 24))]
        if q > 24 and len(units) >= 2:
            sample_pairs.extend((u, v) for u in units[-4:] for v in units[-4:])
        mult_exact = all(_chi(a) * _chi(b) == _chi((a * b) % q) for a, b in sample_pairs)
        return {
            "K_N": K_N,
            "quad_form": quad,
            "lift_ge_1": K_N >= Fraction(1),
            "filtered_char_sum": sum_filtered,
            "naive_off_as_one_sum": sum_naive_off_as_one,
            "nontrivial_character": any(v == -1 for v in chi_map.values()),
            "multiplicative_exact": mult_exact,
            "chi_map": chi_map,
            "off_filter_separates": (sum_filtered == 0) and (sum_naive_off_as_one != 0) and mult_exact,
        }

    @classmethod
    def flat_view_stretch_curl_audit(cls, J_2x2: Sequence[Sequence[Any]]) -> dict[str, Any]:
        """Verify 2D flat-view identities:
        tr(J)^2 + 4*det(W) == tr(M) + 2*det(J) and (a-d)^2 + (b+c)^2 == tr(M) - 2*det(J)."""
        a, b = cls._to_Q(J_2x2[0][0]), cls._to_Q(J_2x2[0][1])
        c, d = cls._to_Q(J_2x2[1][0]), cls._to_Q(J_2x2[1][1])
        tr_J = a + d
        det_J = a * d - b * c
        tr_M = a * a + b * b + c * c + d * d
        # W = (J - J^T)/2 = [[0, (b-c)/2], [(c-b)/2, 0]] -> 4*det(W) = (b - c)^2
        four_det_W = (b - c) * (b - c)
        id1_lhs = tr_J * tr_J + four_det_W
        id1_rhs = tr_M + Fraction(2) * det_J
        id2_lhs = (a - d) * (a - d) + (b + c) * (b + c)
        id2_rhs = tr_M - Fraction(2) * det_J
        return {
            "tr_J": tr_J,
            "det_J": det_J,
            "tr_M": tr_M,
            "four_det_W": four_det_W,
            "identity_1_exact": id1_lhs == id1_rhs,
            "identity_2_exact": id2_lhs == id2_rhs,
            "flipped_orientation_breaks": (det_J != 0) and (id1_lhs != tr_M - Fraction(2) * det_J),
        }

    @staticmethod
    def nested_void_euler_cavitation(
        S_primes: Sequence[int],
        m_list: Sequence[int],
        transitions: Sequence[tuple[int, str]] | None = None,
        out_of_scope: Sequence[int] = (),
    ) -> dict[str, Any]:
        """
        4-state constructive nested-void Euler cavitation machine across typed states
        {ACTIVE, EXCLUDED, RE_INCLUDED, OUT_OF_SCOPE}. Computes exact multiplicative product
        M_S(2m) / zeta(2m) = prod_{g in excised} (1 - g^{-2m}) over Q and detects collapsing
        OUT_OF_SCOPE generators into excised or active roles.
        """
        valid_states = ("ACTIVE", "EXCLUDED", "RE_INCLUDED", "OUT_OF_SCOPE")
        out_set = {_exact_int(x) for x in out_of_scope}
        state_map: dict[int, str] = {}
        for p in S_primes:
            pi = _exact_int(p)
            if pi < 2:
                raise ValueError("Generator primes must be >= 2")
            state_map[pi] = "OUT_OF_SCOPE" if pi in out_set else "ACTIVE"
        if transitions is not None:
            for g_raw, target_state in transitions:
                g = _exact_int(g_raw)
                if target_state not in valid_states:
                    raise ValueError(f"Unknown cavitation state: {target_state}")
                if g in out_set and target_state != "OUT_OF_SCOPE":
                    raise ValueError(f"Generator {g} is OUT_OF_SCOPE and cannot enter {target_state}")
                state_map[g] = target_state
        excised = tuple(sorted(g for g, st in state_map.items() if st in ("ACTIVE", "RE_INCLUDED")))
        naive_with_oos = tuple(sorted(g for g, st in state_map.items() if st in ("ACTIVE", "RE_INCLUDED", "OUT_OF_SCOPE")))
        ratios: dict[int, Fraction] = {}
        naive_ratios: dict[int, Fraction] = {}
        for m_raw in m_list:
            m = _exact_int(m_raw)
            if m < 1:
                raise ValueError("Euler exponent m must be >= 1")
            prod_q = Fraction(1)
            for g in excised:
                prod_q *= (Fraction(1) - Fraction(1, g ** (2 * m)))
            ratios[m] = prod_q
            naive_q = prod_q
            for g in naive_with_oos:
                if g not in excised:
                    naive_q *= (Fraction(1) - Fraction(1, g ** (2 * m)))
            naive_ratios[m] = naive_q
        return {
            "state_map": dict(state_map),
            "excised_generators": excised,
            "euler_ratios": ratios,
            "naive_with_oos_ratios": naive_ratios,
            "oos_filter_separates": (ratios != naive_ratios) if out_set else True,
        }


class ConstructiveLoewnerAndJacobiEngine:
    """
    Square-root-free monic Jacobi bond-flux & Sturm 3-count timing,
    exact rational Loewner/Pick Sylvester minor positivity separation, and irredundant
    view-join / zero-overshoot flush.
    """

    @staticmethod
    def monic_jacobi_bond_flux_and_sturm(
        atoms_pos: Sequence[int | Fraction],
        weights_pos: Sequence[int | Fraction],
        a_probe: int | Fraction,
        trunc_n: int | None = None,
    ) -> dict[str, Any]:
        """
        Compute square-root-free monic orthogonal chain for symmetric measure
        sum (w_j/2)(delta_{+x_j} + delta_{-x_j}) over Q (x_j > 0, sum w_j == 1):
        verifies bond-flux f_k + f_{k+1} == a^2 p_k(a)^2 / h_k, reciprocal Stieltjes sum
        sum_{k=1}^n 1/f_k == q_n^{(2)}(a)/(a p_n(a)), and Sturm 3-count K(a) = z_n + g_n + t_n == 2M.
        """
        xs = [_Q(x) for x in atoms_pos]
        ws = [_Q(w) for w in weights_pos]
        if not xs or len(xs) != len(ws) or any(x <= 0 for x in xs) or any(w <= 0 for w in ws):
            raise ValueError("Require matching positive atoms and weights")
        if sum(ws, Fraction(0)) != Fraction(1):
            raise ValueError("Positive weights must sum to 1")
        M = len(xs)
        deg_max = 2 * M
        n_check = deg_max if trunc_n is None else _exact_int(trunc_n)
        if not (1 <= n_check <= deg_max):
            raise ValueError(f"trunc_n must lie in 1..{deg_max}")
        a = _Q(a_probe)
        if a == 0:
            raise ValueError("a_probe must be nonzero for bond-flux reciprocal ratios")

        # Polynomials represented as coeff lists [c_0, c_1, ...]
        def _eval(poly: Sequence[Fraction], t: Fraction) -> Fraction:
            val = Fraction(0)
            for coef in reversed(poly):
                val = val * t + coef
            return val

        p_polys: list[list[Fraction]] = [[Fraction(1)], [Fraction(0), Fraction(1)]]
        q2_polys: list[list[Fraction]] = [[Fraction(0)], [Fraction(1)]]
        h_vals: list[Fraction] = [
            sum((ws[j] * (_eval(p_polys[0], xs[j]) ** 2) for j in range(M)), Fraction(0)),
            sum((ws[j] * (_eval(p_polys[1], xs[j]) ** 2) for j in range(M)), Fraction(0)),
        ]
        b_vals: list[Fraction] = [Fraction(0), h_vals[1] / h_vals[0]]
        for k in range(1, deg_max):
            bk = b_vals[k]
            pk = p_polys[k]
            pkm = p_polys[k - 1]
            # p_{k+1}(t) = t*p_k(t) - bk*p_{k-1}(t)
            nxt = [Fraction(0)] + list(pk)
            for idx, coef in enumerate(pkm):
                nxt[idx] -= bk * coef
            p_polys.append(nxt)
            qk = q2_polys[k]
            qkm = q2_polys[k - 1]
            nq = [Fraction(0)] + list(qk)
            for idx, coef in enumerate(qkm):
                nq[idx] -= bk * coef
            q2_polys.append(nq)
            if k + 1 < deg_max:
                hnxt = sum((ws[j] * (_eval(nxt, xs[j]) ** 2) for j in range(M)), Fraction(0))
                h_vals.append(hnxt)
                b_vals.append(hnxt / h_vals[k])
            else:
                h_vals.append(Fraction(0))

        # Verify termination at p_{2M}(t): vanishes identically on all atoms +-x_j
        terminates_2M = all(_eval(p_polys[deg_max], xj) == 0 for xj in xs) and h_vals[deg_max] == 0
        pa = [_eval(p_polys[k], a) for k in range(n_check + 1)]
        if any(v == 0 for v in pa[:n_check]):
            raise ValueError("a_probe hits an intermediate orthogonal root p_k(a)==0")
        fluxes = [
            a * pa[k] * pa[k - 1] / h_vals[k - 1]
            for k in range(1, min(n_check + 1, deg_max))
        ]
        site_pop_ok = True
        for k in range(1, len(fluxes)):
            lhs = fluxes[k - 1] + fluxes[k]
            rhs = (a * a * pa[k] * pa[k]) / h_vals[k]
            if lhs != rhs:
                site_pop_ok = False
        recip_sum = sum((Fraction(1) / fk for fk in fluxes), Fraction(0))
        q2_n_a = _eval(q2_polys[len(fluxes)], a)
        stieltjes_rhs = q2_n_a / (a * pa[len(fluxes)])
        # Sturm 3-count on (p_0(a), ..., p_{n_check}(a)) + tail t_n = 2M - n_check
        z_n = sum(1 for k in range(1, n_check + 1) if pa[k - 1] * pa[k] < 0)
        g_n = sum(1 for k in range(1, n_check + 1) if pa[k - 1] * pa[k] > 0)
        t_n = deg_max - n_check
        # When n_check == 2M and a > max(xs), p_{2M}(a) > 0 gives z_n + g_n == 2M; for n_check < 2M, t_n accounts for the tail.
        k_total = z_n + g_n + t_n
        return {
            "M": M,
            "total_modes_2M": deg_max,
            "trunc_n": n_check,
            "terminates_at_2M": terminates_2M,
            "b_coeffs": tuple(b_vals[1:deg_max]),
            "site_population_identity_exact": site_pop_ok,
            "stieltjes_reciprocal_exact": recip_sum == stieltjes_rhs,
            "sturm_counts": {"z_n": z_n, "g_n": g_n, "t_n": t_n, "K_total": k_total},
            "three_count_exact": (k_total == deg_max),
            "omitting_tail_loses_modes": (z_n + g_n) < deg_max if t_n > 0 else False,
        }

    @staticmethod
    def loewner_pick_positivity_witness(
        nodes: Sequence[int | Fraction],
        values: Sequence[int | Fraction],
        derivs: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """Exact rational Loewner matrix L_ij = (f(x_i)-f(x_j))/(x_i-x_j) (L_ii = f'(x_i)) + Sylvester minor audit."""
        xs = [_Q(x) for x in nodes]
        fs = [_Q(f) for f in values]
        df = [_Q(d) for d in derivs]
        n = len(xs)
        if not (n == len(fs) == len(df)) or n == 0 or len(set(xs)) != n:
            raise ValueError("Require distinct nodes matching values and derivs lengths")
        L = [
            [
                df[i] if i == j else (fs[i] - fs[j]) / (xs[i] - xs[j])
                for j in range(n)
            ]
            for i in range(n)
        ]
        minors = [det_Q([row[:k] for row in L[:k]]) for k in range(1, n + 1)]
        strict_pd = all(m > 0 for m in minors)
        neg_witness = next((m for m in minors if m < 0), None)
        return {
            "loewner_matrix": L,
            "leading_minors": tuple(minors),
            "strictly_positive_definite": strict_pd,
            "negative_minor_witness": neg_witness,
        }

    @staticmethod
    def irredundant_view_join_and_zero_overshoot_flush(
        whole: Whole,
        views: Sequence[str],
        target: str,
        capacities: Sequence[int | Fraction] | None = None,
        arrival_work: int | Fraction | None = None,
    ) -> dict[str, Any]:
        """
        Verify irredundant view-join (joint defect == 0 while dropping any single view
        strictly increases defect) and exact zero-overshoot flush boundary sum(caps) - arrival >= 0.
        """
        vw = list(views)
        d_all = whole.defect_size(vw, target)
        drop_defects = {
            v: whole.defect_size([u for u in vw if u != v], target)
            for v in vw
        }
        irredundant = (d_all == 0) and all(d > 0 for d in drop_defects.values())
        flush_info: dict[str, Any] = {}
        if capacities is not None and arrival_work is not None:
            caps = [_Q(c) for c in capacities]
            arr = _Q(arrival_work)
            rem = arr
            used = []
            for c in caps:
                take = min(c, rem)
                used.append(take)
                rem -= take
            flush_info = {
                "zero_overshoot": rem == 0,
                "remaining_overflow": rem,
                "dispatched": tuple(used),
            }
        return {
            "joint_defect": d_all,
            "single_drop_defects": drop_defects,
            "irredundant_join": irredundant,
            "flush": flush_info,
        }


class RealMeasureAndConcentrationEngine:
    """Exact finite-carrier signed measures, rational concentration bounds, Doob martingales & Darboux brackets (MSC 26, 28, 60)."""

    @staticmethod
    def signed_jordan_hahn_and_lebesgue(
        signed_weights: Sequence[int | Fraction],
        step_values: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """Exact Hahn carrier split mu = mu^+ - mu^- and cell-vs-level Lebesgue integral equality."""
        ws = [_Q(w) for w in signed_weights]
        fs = [_Q(v) for v in step_values]
        if not ws or len(ws) != len(fs):
            raise ValueError("signed_weights and step_values must have identical nonzero length")
        pos_carrier = tuple(i for i, w in enumerate(ws) if w > 0)
        neg_carrier = tuple(i for i, w in enumerate(ws) if w < 0)
        mu_plus = sum((w for w in ws if w > 0), Fraction(0))
        mu_minus = sum((-w for w in ws if w < 0), Fraction(0))
        total_variation = mu_plus + mu_minus
        net_mass = abs(sum(ws, Fraction(0)))
        cell_integral = sum((w * f for w, f in zip(ws, fs)), Fraction(0))
        level_integral = sum(
            (val * sum((w for w, f in zip(ws, fs) if f == val), Fraction(0)) for val in sorted(set(fs))),
            Fraction(0),
        )
        return {
            "positive_carrier": pos_carrier,
            "negative_carrier": neg_carrier,
            "carriers_disjoint": set(pos_carrier).isdisjoint(set(neg_carrier)),
            "mu_plus": mu_plus,
            "mu_minus": mu_minus,
            "total_variation": total_variation,
            "net_mass": net_mass,
            "signed_cancellation_gap": total_variation - net_mass,
            "cell_integral": cell_integral,
            "level_integral": level_integral,
            "integrals_agree": cell_integral == level_integral,
        }

    @staticmethod
    def jensen_holder_markov_chebyshev(
        u_vals: Sequence[int | Fraction],
        v_vals: Sequence[int | Fraction],
        weights: Sequence[int | Fraction],
        markov_a: int | Fraction,
        cheby_t: int | Fraction,
    ) -> dict[str, Any]:
        """Exact rational Jensen, Cauchy-Schwarz/Holder, Markov, Chebyshev & kurtosis moment inequalities."""
        us = [_Q(x) for x in u_vals]
        vs = [_Q(x) for x in v_vals]
        ws = [_Q(w) for w in weights]
        if not us or len(us) != len(vs) or len(us) != len(ws):
            raise ValueError("u_vals, v_vals, weights must share positive length")
        if any(w <= 0 for w in ws) or sum(ws, Fraction(0)) != 1:
            raise ValueError("weights must be strictly positive and sum to 1")
        a_thr = _Q(markov_a)
        t_thr = _Q(cheby_t)
        if a_thr <= 0 or t_thr <= 0:
            raise ValueError("Thresholds must be strictly positive")
        eu = sum((w * u for w, u in zip(ws, us)), Fraction(0))
        eu2 = sum((w * (u * u) for w, u in zip(ws, us)), Fraction(0))
        ev2 = sum((w * (v * v) for w, v in zip(ws, vs)), Fraction(0))
        var_u = sum((w * ((u - eu) ** 2) for w, u in zip(ws, us)), Fraction(0))
        e_abs_uv = sum((w * abs(u) * abs(v) for w, u, v in zip(ws, us, vs)), Fraction(0))
        holder_lhs = e_abs_uv * e_abs_uv
        holder_rhs = eu2 * ev2
        nonneg = all(u >= 0 for u in us)
        markov_prob = sum((w for u, w in zip(us, ws) if u >= a_thr), Fraction(0)) if nonneg else None
        markov_bound = (eu / a_thr) if nonneg else None
        cheby_prob = sum((w for u, w in zip(us, ws) if abs(u - eu) >= t_thr), Fraction(0))
        cheby_bound = var_u / (t_thr * t_thr)
        e4 = sum((w * ((u - eu) ** 4) for w, u in zip(ws, us)), Fraction(0))
        return {
            "expectation": eu,
            "variance": var_u,
            "jensen_x2_holds": eu2 >= eu * eu and eu2 - eu * eu == var_u,
            "holder_2_holds": holder_lhs <= holder_rhs,
            "markov_holds": (markov_prob <= markov_bound) if nonneg else False,
            "markov_prob": markov_prob,
            "markov_bound": markov_bound,
            "chebyshev_holds": cheby_prob <= cheby_bound,
            "chebyshev_prob": cheby_prob,
            "chebyshev_bound": cheby_bound,
            "fourth_moment_ge_var_sq": e4 >= var_u * var_u,
        }

    @staticmethod
    def doob_meyer_and_optional_stopping(
        paths: Sequence[Sequence[int | Fraction]],
        probs: Sequence[int | Fraction],
        stopping_times: Sequence[int],
        anticipative_times: Sequence[int] | None = None,
    ) -> dict[str, Any]:
        """Exact Doob-Meyer adapted decomposition X_t - X_0 = M_t + A_t with optional-stopping vs anticipative witness."""
        ps = [[_Q(v) for v in row] for row in paths]
        pr = [_Q(p) for p in probs]
        taus = [_exact_int(t) for t in stopping_times]
        if not ps or len(ps) != len(pr) or len(ps) != len(taus):
            raise ValueError("paths, probs, stopping_times must align")
        if any(p <= 0 for p in pr) or sum(pr, Fraction(0)) != 1:
            raise ValueError("probs must be strictly positive and sum to 1")
        horizon = len(ps[0]) - 1
        if horizon < 1 or any(len(row) != horizon + 1 for row in ps):
            raise ValueError("All paths must share length >= 2")
        if any(t < 0 or t > horizon for t in taus):
            raise ValueError("Stopping times must lie in [0, horizon]")

        n_paths = len(ps)
        M_paths = [[Fraction(0)] * (horizon + 1) for _ in range(n_paths)]
        A_paths = [[Fraction(0)] * (horizon + 1) for _ in range(n_paths)]
        for s in range(horizon):
            buckets: dict[tuple[Fraction, ...], list[int]] = {}
            for i in range(n_paths):
                buckets.setdefault(tuple(ps[i][: s + 1]), []).append(i)
            for idxs in buckets.values():
                p_tot = sum((pr[i] for i in idxs), Fraction(0))
                comp_step = sum((pr[i] * (ps[i][s + 1] - ps[i][s]) for i in idxs), Fraction(0)) / p_tot
                for i in idxs:
                    dx = ps[i][s + 1] - ps[i][s]
                    A_paths[i][s + 1] = A_paths[i][s] + comp_step
                    M_paths[i][s + 1] = M_paths[i][s] + (dx - comp_step)

        def _is_stopping(times: Sequence[int]) -> bool:
            for t in range(horizon + 1):
                pref_vals: dict[tuple[Fraction, ...], set[bool]] = {}
                for i in range(n_paths):
                    pref_vals.setdefault(tuple(ps[i][: t + 1]), set()).add(times[i] == t)
                if any(len(s_flags) > 1 for s_flags in pref_vals.values()):
                    return False
            return True

        e_m_tau = sum((pr[i] * M_paths[i][taus[i]] for i in range(n_paths)), Fraction(0))
        ant_exp: Fraction | None = None
        ant_adapted: bool | None = None
        if anticipative_times is not None:
            sigmas = [_exact_int(t) for t in anticipative_times]
            ant_adapted = _is_stopping(sigmas)
            ant_exp = sum((pr[i] * M_paths[i][sigmas[i]] for i in range(n_paths)), Fraction(0))

        reconstructs = all(
            ps[i][t] - ps[i][0] == M_paths[i][t] + A_paths[i][t]
            for i in range(n_paths)
            for t in range(horizon + 1)
        )
        return {
            "reconstructs_exact": reconstructs,
            "stopping_time_adapted": _is_stopping(taus),
            "expected_M_tau": e_m_tau,
            "optional_stopping_holds": _is_stopping(taus) and e_m_tau == 0,
            "anticipative_adapted": ant_adapted,
            "anticipative_expected_M": ant_exp,
            "anticipative_breaks_martingale": (ant_adapted is False) and (ant_exp != 0),
        }

    @staticmethod
    def darboux_monotone_bracket(
        coarse_cells: Sequence[tuple[int | Fraction, int | Fraction, int | Fraction]],
        fine_cells: Sequence[tuple[int | Fraction, int | Fraction, int | Fraction]],
    ) -> dict[str, Any]:
        """Exact lower/upper Darboux CertifiedInterval sums on (dx, f_lo, f_hi) partitions."""
        def _bracket(cells: Sequence[tuple[int | Fraction, int | Fraction, int | Fraction]]) -> CertifiedInterval:
            lo = Fraction(0)
            hi = Fraction(0)
            for dx, fl, fh in cells:
                dxq, flq, fhq = _Q(dx), _Q(fl), _Q(fh)
                if dxq <= 0 or flq > fhq:
                    raise ValueError("Each cell requires dx > 0 and f_lo <= f_hi")
                lo += dxq * flq
                hi += dxq * fhq
            return CertifiedInterval(lo, hi)

        c_iv = _bracket(coarse_cells)
        f_iv = _bracket(fine_cells)
        nested = c_iv.lo <= f_iv.lo and f_iv.hi <= c_iv.hi and f_iv.width < c_iv.width
        return {
            "coarse": c_iv.to_dict(),
            "fine": f_iv.to_dict(),
            "nested_refinement": nested,
        }


class ComplexAndHarmonicAnalysisEngine:
    """Exact algebraic Laurent residues, Gaussian-rational Mobius cross-ratios & Q(zeta_N) DFT Donoho-Stark (MSC 30, 32, 42, 43)."""

    @staticmethod
    def rational_laurent_residue(
        num_coeffs: Sequence[int | Fraction],
        z0: int | Fraction,
        pole_order: int,
        rest_den_coeffs: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """Exact Q Taylor jet division computing Res_{z=z0} P(z)/((z-z0)^m * Q_rest(z))."""
        m = _exact_int(pole_order)
        if m < 1:
            raise ValueError("pole_order must be >= 1")
        z0_q = _Q(z0)
        p_c = [_Q(c) for c in num_coeffs]
        q_c = [_Q(c) for c in rest_den_coeffs]

        def _shift_poly(coeffs: list[Fraction]) -> list[Fraction]:
            out = [Fraction(0)] * m
            # Evaluate P(z0 + h) = sum_k c_k (z0 + h)^k truncated to deg < m
            for k, c in enumerate(coeffs):
                if c == 0:
                    continue
                pow_k = [Fraction(1)]
                for _ in range(k):
                    nxt = [Fraction(0)] * min(m, len(pow_k) + 1)
                    for i, v in enumerate(pow_k):
                        if i < len(nxt):
                            nxt[i] += v * z0_q
                        if i + 1 < len(nxt):
                            nxt[i + 1] += v
                    pow_k = nxt
                for i, v in enumerate(pow_k[:m]):
                    out[i] += c * v
            return out

        ps = _shift_poly(p_c)
        qs = _shift_poly(q_c)
        if qs[0] == 0:
            raise ValueError("Q_rest(z0) must be nonzero; include full multiplicity in pole_order")
        # Series division ps / qs mod h^m
        inv_q = [Fraction(0)] * m
        inv_q[0] = Fraction(1) / qs[0]
        for k in range(1, m):
            acc = sum((qs[j] * inv_q[k - j] for j in range(1, k + 1)), Fraction(0))
            inv_q[k] = -acc / qs[0]
        jet = [sum((ps[j] * inv_q[k - j] for j in range(k + 1)), Fraction(0)) for k in range(m)]
        return {
            "taylor_jet_mod_hm": jet,
            "residue": jet[m - 1],
            "order1_truncation_twin": jet[0],
            "higher_pole_order1_fails": m >= 2 and jet[0] != jet[m - 1],
        }

    @staticmethod
    def _qi_add(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (a[0] + b[0], a[1] + b[1])

    @staticmethod
    def _qi_sub(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (a[0] - b[0], a[1] - b[1])

    @staticmethod
    def _qi_mul(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    @staticmethod
    def _qi_div(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        norm2 = b[0] * b[0] + b[1] * b[1]
        if norm2 == 0:
            raise ZeroDivisionError("Zero division in Q[i]")
        return ((a[0] * b[0] + a[1] * b[1]) / norm2, (a[1] * b[0] - a[0] * b[1]) / norm2)

    @classmethod
    def mobius_cross_ratio_invariance(
        cls,
        z_quad: Sequence[tuple[int | Fraction, int | Fraction]],
        abcd: Sequence[tuple[int | Fraction, int | Fraction]],
    ) -> dict[str, Any]:
        """Exact Gaussian-rational Q[i] cross-ratio invariance under GL(2, Q[i]) fractional linear maps."""
        if len(z_quad) != 4 or len(abcd) != 4:
            raise ValueError("Need 4 points and 4 coefficients (a,b,c,d)")
        zs = [(_Q(re), _Q(im)) for re, im in z_quad]
        a, b, c, d = [(_Q(re), _Q(im)) for re, im in abcd]
        det = cls._qi_sub(cls._qi_mul(a, d), cls._qi_mul(b, c))

        def _cr(pts: list[tuple[Fraction, Fraction]]) -> tuple[Fraction, Fraction]:
            n = cls._qi_mul(cls._qi_sub(pts[0], pts[2]), cls._qi_sub(pts[1], pts[3]))
            de = cls._qi_mul(cls._qi_sub(pts[0], pts[3]), cls._qi_sub(pts[1], pts[2]))
            return cls._qi_div(n, de)

        cr_before = _cr(zs)
        if det == (Fraction(0), Fraction(0)):
            return {
                "det": det,
                "singular_transform": True,
                "cross_ratio_before": cr_before,
                "cross_ratio_invariant": False,
            }
        w_pts = [cls._qi_div(cls._qi_add(cls._qi_mul(a, z), b), cls._qi_add(cls._qi_mul(c, z), d)) for z in zs]
        cr_after = _cr(w_pts)
        return {
            "det": det,
            "singular_transform": False,
            "cross_ratio_before": cr_before,
            "cross_ratio_after": cr_after,
            "cross_ratio_invariant": cr_before == cr_after,
        }

    @staticmethod
    def exact_cyclotomic_dft_and_donoho_stark(
        signal: Sequence[int | Fraction],
        subgrid_step: int | None = None,
    ) -> dict[str, Any]:
        """Exact Q(zeta_N) DFT via Phi_N(t) proving Parseval, Poisson summation & Donoho-Stark |supp(x)||supp(xhat)| >= N."""
        x = [_Q(v) for v in signal]
        n = len(x)
        if n < 2:
            raise ValueError("Signal length N must be >= 2")
        phi = [Fraction(c) for c in CyclotomicTransducerAndNumberEngine.cyclotomic_poly(n)]
        deg = len(phi) - 1

        def _rem_phi(poly: list[Fraction]) -> tuple[Fraction, ...]:
            p = list(poly)
            while len(p) > deg:
                top = p.pop()
                if top != 0:
                    shift = len(p) - deg
                    for j in range(deg):
                        p[shift + j] -= top * phi[j]
            out = p[:deg] + [Fraction(0)] * max(0, deg - len(p))
            return tuple(out)

        def _cyc_add(a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
            return tuple(a[i] + b[i] for i in range(deg))

        def _cyc_mul(a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
            prod = [Fraction(0)] * (2 * deg)
            for i, ai in enumerate(a):
                if ai == 0:
                    continue
                for j, bj in enumerate(b):
                    prod[i + j] += ai * bj
            return _rem_phi(prod)

        # Precompute zeta^r and zeta^{-r} in Q[t]/(Phi_N(t))
        z_pows: list[tuple[Fraction, ...]] = []
        for r in range(n):
            vec = [Fraction(0)] * (r + 1)
            vec[r] = Fraction(1)
            z_pows.append(_rem_phi(vec))

        xhat: list[tuple[Fraction, ...]] = []
        for xi in range(n):
            acc = (Fraction(0),) * deg
            for k in range(n):
                if x[k] != 0:
                    zp = z_pows[(-k * xi) % n]
                    acc = _cyc_add(acc, tuple(x[k] * c for c in zp))
            xhat.append(acc)

        # Parseval: N * sum x_k^2 == sum xhat_xi * conj(xhat_xi)
        # Note conj(sum c_j zeta^j) = sum c_j zeta^{(N - j) % N}
        def _conj(el: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
            acc = (Fraction(0),) * deg
            for j, cj in enumerate(el):
                if cj != 0:
                    zp = z_pows[(-j) % n]
                    acc = _cyc_add(acc, tuple(cj * c for c in zp))
            return acc

        freq_energy = (Fraction(0),) * deg
        for xh in xhat:
            freq_energy = _cyc_add(freq_energy, _cyc_mul(xh, _conj(xh)))
        spatial_energy = tuple([Fraction(n) * sum((xk * xk for xk in x), Fraction(0))] + [Fraction(0)] * (deg - 1))
        parseval_exact = freq_energy == spatial_energy

        supp_x = sum(1 for xk in x if xk != 0)
        supp_xhat = sum(1 for xh in xhat if any(c != 0 for c in xh))
        nonzero = supp_x > 0
        ds_product = supp_x * supp_xhat
        ds_holds = nonzero and ds_product >= n

        poisson_exact: bool | None = None
        if subgrid_step is not None:
            m_step = _exact_int(subgrid_step)
            if m_step <= 0 or n % m_step != 0:
                raise ValueError("subgrid_step M must divide signal length N")
            dual_step = n // m_step
            lhs_val = sum((x[r] for r in range(0, n, m_step)), Fraction(0))
            lhs = tuple([Fraction(m_step) * lhs_val] + [Fraction(0)] * (deg - 1))
            rhs = (Fraction(0),) * deg
            for j in range(0, n, dual_step):
                rhs = _cyc_add(rhs, xhat[j])
            poisson_exact = lhs == rhs

        return {
            "N": n,
            "phi_degree": deg,
            "supp_x": supp_x,
            "supp_xhat": supp_xhat,
            "donoho_stark_product": ds_product,
            "donoho_stark_tight": ds_product == n,
            "donoho_stark_holds": ds_holds,
            "parseval_exact": parseval_exact,
            "poisson_exact": poisson_exact,
        }


class FunctionalAnalysisAndPDEEngine:
    """Exact rational Gram-Schmidt, commutator, Lax-Milgram Cea optimality & Grönwall/CFL stencils (MSC 34, 35, 46, 47)."""

    @staticmethod
    def _dot(u: Sequence[Fraction], v: Sequence[Fraction]) -> Fraction:
        return sum((a * b for a, b in zip(u, v)), Fraction(0))

    @classmethod
    def rational_gram_schmidt_and_commutator(
        cls,
        vectors: Sequence[Sequence[int | Fraction]],
        A: Sequence[Sequence[int | Fraction]],
        B: Sequence[Sequence[int | Fraction]],
    ) -> dict[str, Any]:
        """Square-root-free orthogonal basis over Q, projection idempotence, sym/skew split & [A,B]."""
        vs = [[_Q(x) for x in vec] for vec in vectors]
        if not vs:
            raise ValueError("vectors must be nonempty")
        dim = len(vs[0])
        ortho: list[list[Fraction]] = []
        for v in vs:
            if len(v) != dim:
                raise ValueError("Vector dimension mismatch")
            cur = list(v)
            for u in ortho:
                uu = cls._dot(u, u)
                if uu == 0:
                    continue
                coeff = cls._dot(u, cur) / uu
                cur = [cur[k] - coeff * u[k] for k in range(dim)]
            if any(c != 0 for c in cur):
                ortho.append(cur)

        orthogonal_exact = all(
            cls._dot(ortho[i], ortho[j]) == 0
            for i in range(len(ortho))
            for j in range(i + 1, len(ortho))
        )

        # Projection matrix P = sum u u^T / (u^T u)
        P = [[Fraction(0)] * dim for _ in range(dim)]
        for u in ortho:
            uu = cls._dot(u, u)
            for r in range(dim):
                for c in range(dim):
                    P[r][c] += (u[r] * u[c]) / uu
        P2 = matmul_Q(P, P)

        Aq = [[_Q(x) for x in row] for row in A]
        Bq = [[_Q(x) for x in row] for row in B]
        m = len(Aq)
        AT = [[Aq[j][i] for j in range(m)] for i in range(m)]
        A_sym = [[(Aq[i][j] + AT[i][j]) / 2 for j in range(m)] for i in range(m)]
        A_skew = [[(Aq[i][j] - AT[i][j]) / 2 for j in range(m)] for i in range(m)]
        split_ok = [[A_sym[i][j] + A_skew[i][j] for j in range(m)] for i in range(m)] == Aq
        AB = matmul_Q(Aq, Bq)
        BA = matmul_Q(Bq, Aq)
        comm = [[AB[i][j] - BA[i][j] for j in range(len(AB[0]))] for i in range(len(AB))]
        return {
            "orthogonal_count": len(ortho),
            "orthogonal_exact": orthogonal_exact,
            "projection_idempotent": P2 == P,
            "sym_skew_split_exact": split_ok,
            "commutator": comm,
            "commutes": all(val == 0 for row in comm for val in row),
        }

    @classmethod
    def lax_milgram_cea_galerkin_audit(
        cls,
        K: Sequence[Sequence[int | Fraction]],
        f: Sequence[int | Fraction],
        basis_cols: Sequence[Sequence[int | Fraction]],
        test_w: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """Exact Q Lax-Milgram SPD check, Galerkin projection P^T K P c = P^T f & Cea energy optimality."""
        Kq = [[_Q(v) for v in row] for row in K]
        n = len(Kq)
        fq = [_Q(v) for v in f]
        if any(len(row) != n for row in Kq) or len(fq) != n:
            raise ValueError("K must be n x n and len(f) == n")
        sym_ok = all(Kq[i][j] == Kq[j][i] for i in range(n) for j in range(n))
        spd_ok = sym_ok and all(det_Q([row[:k] for row in Kq[:k]]) > 0 for k in range(1, n + 1))
        if not spd_ok:
            return {"symmetric": sym_ok, "strictly_positive_definite": False, "cea_holds": False}

        # basis_cols is list of subspace basis vectors (each length n) -> matrix P (n x r)
        cols = [[_Q(v) for v in col] for col in basis_cols]
        r_dim = len(cols)
        P_mat = [[cols[j][i] for j in range(r_dim)] for i in range(n)]
        PT = [[P_mat[j][i] for j in range(n)] for i in range(r_dim)]
        Kinv = inv_Q(Kq)
        u_exact = [cls._dot(Kinv[i], fq) for i in range(n)]

        K_h = matmul_Q(PT, matmul_Q(Kq, P_mat))
        f_h = [cls._dot(PT[i], fq) for i in range(r_dim)]
        K_h_inv = inv_Q(K_h)
        c_h = [cls._dot(K_h_inv[i], f_h) for i in range(r_dim)]
        u_h = [sum((P_mat[i][j] * c_h[j] for j in range(r_dim)), Fraction(0)) for i in range(n)]

        w_coords = [_Q(v) for v in test_w]
        if len(w_coords) != r_dim:
            raise ValueError("test_w length must equal basis dimension")
        w_h = [sum((P_mat[i][j] * w_coords[j] for j in range(r_dim)), Fraction(0)) for i in range(n)]

        def _energy_sq(vec: list[Fraction]) -> Fraction:
            kv = [cls._dot(Kq[i], vec) for i in range(n)]
            return cls._dot(vec, kv)

        diff_h = [u_exact[i] - u_h[i] for i in range(n)]
        diff_w = [u_exact[i] - w_h[i] for i in range(n)]
        gal_orth = [cls._dot(PT[j], [cls._dot(Kq[i], diff_h) for i in range(n)]) for j in range(r_dim)]
        e_h = _energy_sq(diff_h)
        e_w = _energy_sq(diff_w)
        return {
            "strictly_positive_definite": True,
            "u_exact": u_exact,
            "u_galerkin": u_h,
            "galerkin_orthogonality_zero": all(v == 0 for v in gal_orth),
            "energy_err_galerkin_sq": e_h,
            "energy_err_test_sq": e_w,
            "cea_holds": e_h <= e_w,
        }

    @staticmethod
    def discrete_gronwall_and_cfl_upwind(
        u0: Sequence[int | Fraction],
        courant_num: int | Fraction,
        steps: int,
        a_coeff: int | Fraction = Fraction(1, 2),
        b_coeff: int | Fraction = Fraction(1, 8),
        dt: int | Fraction = Fraction(1, 4),
    ) -> dict[str, Any]:
        """Exact discrete Gronwall bound plus periodic 1D upwind transport CFL <= 1 stability vs nu > 1 blowup."""
        nu = _Q(courant_num)
        n_steps = _exact_int(steps)
        if n_steps < 1:
            raise ValueError("steps must be >= 1")
        a_q, b_q, dt_q = _Q(a_coeff), _Q(b_coeff), _Q(dt)
        y = Fraction(1)
        g_factor = Fraction(1) + a_q * dt_q
        gronwall_ok = True
        for k in range(1, n_steps + 1):
            y = g_factor * y + b_q * dt_q
            rhs = (g_factor ** k) * Fraction(1) + b_q * dt_q * sum(
                (g_factor ** j for j in range(k)), Fraction(0)
            )
            if y > rhs:
                gronwall_ok = False

        u = [_Q(v) for v in u0]
        if not u:
            raise ValueError("u0 must be nonempty")
        m = len(u)
        init_l1 = sum((abs(v) for v in u), Fraction(0))
        init_linf = max(abs(v) for v in u)
        for _ in range(n_steps):
            u = [(Fraction(1) - nu) * u[j] + nu * u[(j - 1) % m] for j in range(m)]
        final_l1 = sum((abs(v) for v in u), Fraction(0))
        final_linf = max(abs(v) for v in u)
        cfl_satisfied = Fraction(0) <= nu <= Fraction(1)
        return {
            "gronwall_exact": gronwall_ok,
            "courant_num": nu,
            "cfl_satisfied": cfl_satisfied,
            "initial_linf": init_linf,
            "final_linf": final_linf,
            "initial_l1": init_l1,
            "final_l1": final_l1,
            "tv_nonincreasing": final_linf <= init_linf and final_l1 <= init_l1,
            "cfl_blowup_witness": (not cfl_satisfied) and final_linf > init_linf,
                    }

