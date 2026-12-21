"""Finite algebras, formal ODE/geometry, rational jets, elliptic curves, Hodge/Grobner/LLL engines, discovery, topology, and Galois/Lie rings."""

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


class AlgebraicStructures:
    """
    Exact zero-float algebraic, combinatorial, game-theoretic, automaton, and linear-control engines:
      - Circulant-plus-row-sum exact inversion det(T)==2*det(C) & base-b orbit reading
      - Graded Q-algebra maximal-ideal socle intersection vs Hilbert-series blindness
      - Free-bracket / necklace dimensions & exact cyclotomic product identity
      - Universal group completion K_0(M) & absorbing-monoid collapse audit
      - Minimal quotient automaton right-congruence minimization & prefix-separation test
      - Multi-heap impartial game recursive mex == XOR & zero-float golden complementary partition
      - Exact rational linear reachability rank, uncontrollable left-mode & observability duality
    """

    @staticmethod
    def circulant_row_sum_invert(
        g_seq: Sequence[int | Fraction],
        observations_Y: Sequence[int | Fraction] | None = None,
        known_mass: int | Fraction | None = None,
        base_b: int | None = None,
    ) -> dict[str, Any]:
        """
        For sequence g of length p, construct circulant-plus-row-sum T[x][d] = g[x] + g[(x+d)%p],
        pure circulant C[x][d] = g[(x+d)%p], and unshifted sum twin A[x][y] = g[x] + g[y].
        Verifies det(T) == 2*det(C) and rank(A) <= 2, recovers signed rational weights from Y
        with unknown mass AND with deleted diagonal Y[0] (when known_mass given & p >= 3),
        and optionally verifies exact base-b integer orbit reading (K + (K+1)%p) * (b^(p-1)-1)//p.
        """
        g = [_Q(v) for v in g_seq]
        p = len(g)
        if p < 2:
            raise ValueError("Sequence g_seq must have length p >= 2")
        T = [[g[x] + g[(x + d) % p] for d in range(p)] for x in range(p)]
        C = [[g[(x + d) % p] for d in range(p)] for x in range(p)]
        A = [[g[x] + g[y] for y in range(p)] for x in range(p)]
        det_T = det_Q(T)
        det_C = det_Q(C)
        rank_A = len(rref_Q(A)[1])
        G_sum = sum(g, Fraction(0))

        rec_mass: Fraction | None = None
        rec_weights: tuple[Fraction, ...] | None = None
        rec_weights_offdiag: tuple[Fraction, ...] | None = None
        if observations_Y is not None:
            Y = [_Q(v) for v in observations_Y]
            if len(Y) != p:
                raise ValueError("observations_Y length must equal len(g_seq)")
            CT = [[C[x][d] for x in range(p)] for d in range(p)]
            z = Y[0] / 2
            if G_sum != 0:
                rec_mass = (sum(Y, Fraction(0)) - p * z) / G_sum
            if det_C != 0:
                rec_weights = _solve_Q_linear(CT, [y - z for y in Y])
                if known_mass is not None and p >= 3:
                    km = _Q(known_mass)
                    z0 = (sum(Y[1:], Fraction(0)) - G_sum * km) / (p - 2)
                    rec_weights_offdiag = _solve_Q_linear(CT, [z0] + [y - z0 for y in Y[1:]])

        orbit_ok: bool | None = None
        if base_b is not None:
            b = _exact_int(base_b)
            is_prime_p = p >= 2 and all(p % d != 0 for d in range(2, math.isqrt(p) + 1))
            if b < 2 or not is_prime_p or math.gcd(b, p) != 1:
                raise ValueError("base_b must be >= 2 and coprime to prime p")
            g_int = [(b * x) // p for x in range(p)]
            if [Fraction(v) for v in g_int] == g:
                W = (b ** (p - 1) - 1) // p
                powers = [pow(b, j, p) for j in range(p - 1)]
                orbit_ok = all(
                    sum((g_int[(K * t) % p] + g_int[((K + 1) * t) % p]) * (b ** (p - 2 - j)) for j, t in enumerate(powers))
                    == (K + (K + 1) % p) * W
                    for K in range(p)
                )
            else:
                orbit_ok = False

        return {
            "p": p,
            "det_T": det_T,
            "det_C": det_C,
            "det_T_equals_2_det_C": det_T == 2 * det_C,
            "rank_unshifted_A": rank_A,
            "recovered_mass": rec_mass,
            "recovered_weights": rec_weights,
            "recovered_weights_deleted_diag": rec_weights_offdiag,
            "orbit_reading_exact": orbit_ok,
        }

    @staticmethod
    def graded_algebra_socle_dim(
        mult_matrices: Sequence[Sequence[Sequence[int | Fraction]]],
    ) -> dict[str, Any]:
        """
        Compute exact socle intersection cap_i ker(M_{x_i}) over Q for maximal-ideal generator
        multiplication matrices acting on a finite-dimensional maximal ideal (separating algebras
        that share identical graded Hilbert series).
        """
        if not mult_matrices:
            raise ValueError("At least one multiplication matrix is required")
        n = len(mult_matrices[0])
        if n == 0:
            raise ValueError("Multiplication matrices must be non-empty")
        stacked: list[list[Fraction]] = []
        for mat in mult_matrices:
            if len(mat) != n or any(len(row) != n for row in mat):
                raise ValueError("All multiplication matrices must be square with equal dimension")
            for row in mat:
                stacked.append([_Q(v) for v in row])
        ns = nullspace_Q(stacked)
        return {
            "ambient_dim": n,
            "socle_dim": len(ns),
            "socle_basis": tuple(tuple(v) for v in ns),
        }

    @staticmethod
    def free_bracket_necklace_dimensions(
        alphabet_k: int,
        max_degree: int,
        perturbed_dims: Sequence[int] | None = None,
    ) -> dict[str, Any]:
        """
        Compute exact necklace / free-bracket dimensions W_n(k) = (1/n) sum_{d|n} mu(n/d) k^d
        and verify the cyclotomic product identity prod_{n=1}^D (1 - t^n)^(-W_n(k)) == 1/(1 - k*t) mod t^(D+1).
        Optional `perturbed_dims` (length max_degree) tests a failing twin against the identity.
        """
        k = _exact_int(alphabet_k)
        deg = _exact_int(max_degree)
        if k < 1 or deg < 1:
            raise ValueError("alphabet_k >= 1 and max_degree >= 1 required")

        def mobius(n: int) -> int:
            rem, p, cnt = n, 2, 0
            while p * p <= rem:
                if rem % p == 0:
                    rem //= p
                    cnt += 1
                    if rem % p == 0:
                        return 0
                p += 1
            if rem > 1:
                cnt += 1
            return -1 if cnt % 2 else 1

        W = [
            sum(mobius(n // d) * (k ** d) for d in range(1, n + 1) if n % d == 0) // n
            for n in range(1, deg + 1)
        ]
        used_W = W if perturbed_dims is None else [_exact_int(v) for v in perturbed_dims]
        if len(used_W) != deg:
            raise ValueError("perturbed_dims length must equal max_degree")
        if any(v < 0 for v in used_W):
            raise ValueError("Dimensions must be non-negative")
        poly = [Fraction(1)] + [Fraction(0)] * deg
        for n in range(1, deg + 1):
            for _ in range(used_W[n - 1]):
                for j in range(n, deg + 1):
                    poly[j] += poly[j - n]
        expected = [Fraction(k ** j) for j in range(deg + 1)]
        return {
            "alphabet_k": k,
            "max_degree": deg,
            "dimensions": tuple(used_W),
            "product_series": tuple(poly),
            "expected_series": tuple(expected),
            "cyclotomic_identity_exact": poly == expected,
        }

    @staticmethod
    def grothendieck_k0_audit(monoid_table: Sequence[Sequence[int]]) -> dict[str, Any]:
        """
        Compute the universal group completion K_0(M) of a finite commutative monoid M:
          (a, b) ~ (a', b')  iff  exists c in M: a + b' + c == a' + b + c.
        Certifies cancellativity, injectivity of M -> K_0(M), absorbing elements, and quotient collapse.
        """
        n = len(monoid_table)
        if n == 0:
            raise ValueError("Monoid table must be non-empty")
        op = [[_exact_int(v) for v in row] for row in monoid_table]
        if any(len(row) != n for row in op):
            raise ValueError("Monoid table must be square")
        if any(v < 0 or v >= n for row in op for v in row):
            raise ValueError("Monoid entries must lie in 0 .. n-1")
        for a in range(n):
            for b in range(n):
                if op[a][b] != op[b][a]:
                    raise ValueError("Monoid must be commutative")
        for a in range(n):
            for b in range(n):
                for c in range(n):
                    if op[op[a][b]][c] != op[a][op[b][c]]:
                        raise ValueError("Monoid must be associative")
        ids = [e for e in range(n) if all(op[e][x] == x for x in range(n))]
        if len(ids) != 1:
            raise ValueError("Monoid must have a unique identity element")
        e_id = ids[0]

        is_cancellative = all(
            (op[a][c] != op[b][c]) or (a == b)
            for a in range(n) for b in range(n) for c in range(n)
        )
        absorbing_elements = tuple(z for z in range(n) if all(op[z][x] == z for x in range(n)))

        pairs = [(a, b) for a in range(n) for b in range(n)]
        rep_of: dict[tuple[int, int], int] = {}
        class_reps: list[tuple[int, int]] = []
        for p1 in pairs:
            placed = False
            for cid, p2 in enumerate(class_reps):
                lhs_base = op[p1[0]][p2[1]]
                rhs_base = op[p2[0]][p1[1]]
                if any(op[lhs_base][c] == op[rhs_base][c] for c in range(n)):
                    rep_of[p1] = cid
                    placed = True
                    break
            if not placed:
                rep_of[p1] = len(class_reps)
                class_reps.append(p1)

        iota_images = tuple(rep_of[(a, e_id)] for a in range(n))
        return {
            "monoid_order": n,
            "identity": e_id,
            "is_cancellative": is_cancellative,
            "absorbing_elements": absorbing_elements,
            "k0_order": len(class_reps),
            "iota_images": iota_images,
            "canonical_map_injective": len(set(iota_images)) == n,
            "collapses_to_trivial_group": len(class_reps) == 1,
        }

    @staticmethod
    def minimize_dfa_congruence(
        states: Sequence[int],
        alphabet: Sequence[Any],
        transitions: Mapping[tuple[int, Any], int],
        accepting: Iterable[int],
        start_state: int | None = None,
    ) -> dict[str, Any]:
        """
        Compute the minimal quotient deterministic automaton via iterative right-congruence
        partition refinement, collapsing equivalent states while preserving language acceptance.
        When optional `start_state` is provided, unreachable states are pruned first via BFS.
        """
        st_list = [_exact_int(s) for s in states]
        st_set = set(st_list)
        if not st_list or len(st_set) != len(st_list):
            raise ValueError("Non-empty unique state list required")
        alpha = tuple(alphabet)
        if not alpha:
            raise ValueError("Alphabet must be non-empty")
        acc_set = {_exact_int(s) for s in accepting}
        if not acc_set.issubset(st_set):
            raise ValueError("Accepting states must be a subset of states")
        trans: dict[tuple[int, Any], int] = {}
        for s in st_list:
            for a in alpha:
                if (s, a) not in transitions:
                    raise ValueError(f"Missing transition for ({s}, {a})")
                nxt = _exact_int(transitions[(s, a)])
                if nxt not in st_set:
                    raise ValueError(f"Transition target {nxt} not in states")
                trans[(s, a)] = nxt

        unreachable: tuple[int, ...] = ()
        if start_state is not None:
            s0 = _exact_int(start_state)
            if s0 not in st_set:
                raise ValueError(f"start_state {s0} not in states")
            seen = {s0}
            queue = [s0]
            while queue:
                cur = queue.pop(0)
                for a in alpha:
                    nxt = trans[(cur, a)]
                    if nxt not in seen:
                        seen.add(nxt)
                        queue.append(nxt)
            unreachable = tuple(s for s in st_list if s not in seen)
            st_list = [s for s in st_list if s in seen]
            acc_set = acc_set & seen

        part = {s: (1 if s in acc_set else 0) for s in st_list}
        while True:
            sig = {s: (part[s],) + tuple(part[trans[(s, a)]] for a in alpha) for s in st_list}
            uniq = {v: idx for idx, v in enumerate(sorted(set(sig.values())))}
            new_part = {s: uniq[sig[s]] for s in st_list}
            if new_part == part:
                break
            part = new_part

        q_states = tuple(sorted(set(part.values())))
        q_acc = tuple(sorted({part[s] for s in acc_set}))
        q_trans: dict[tuple[int, Any], int] = {}
        for s in st_list:
            cs = part[s]
            for a in alpha:
                q_trans[(cs, a)] = part[trans[(s, a)]]
        congruence_exact = all(
            q_trans[(part[s], a)] == part[trans[(s, a)]]
            for s in st_list for a in alpha
        )
        return {
            "original_state_count": len(st_set),
            "reachable_state_count": len(st_list),
            "unreachable_states": unreachable,
            "minimal_state_count": len(q_states),
            "state_to_class": dict(part),
            "quotient_accepting": q_acc,
            "quotient_transitions": q_trans,
            "congruence_exact": congruence_exact,
        }

    @staticmethod
    def verify_prefix_separation(
        prefixes: Sequence[str],
        membership_fn: Callable[[str], bool],
        distinguishing_suffix_fn: Callable[[str, str], str],
    ) -> dict[str, Any]:
        """
        Verify exact right-congruence prefix separation for a language predicate `membership_fn`:
        for every distinct pair (u, v) in `prefixes`, evaluates z = distinguishing_suffix_fn(u, v)
        and checks that membership_fn(u + z) != membership_fn(v + z), certifying a lower bound
        of len(prefixes) distinct congruence classes.
        """
        prefs = tuple(prefixes)
        if len(prefs) < 2 or len(set(prefs)) != len(prefs):
            raise ValueError("At least two unique prefixes required")
        witnesses: dict[tuple[str, str], str] = {}
        failed_pair: tuple[str, str] | None = None
        for i in range(len(prefs)):
            for j in range(i + 1, len(prefs)):
                u, v = prefs[i], prefs[j]
                z = distinguishing_suffix_fn(u, v)
                if bool(membership_fn(u + z)) == bool(membership_fn(v + z)):
                    failed_pair = (u, v)
                    break
                witnesses[(u, v)] = z
            if failed_pair is not None:
                break
        return {
            "prefix_count": len(prefs),
            "all_pairs_separated": failed_pair is None,
            "class_count_lower_bound": AtLeast(len(prefs)) if failed_pair is None else None,
            "failing_pair": failed_pair,
            "witness_count": len(witnesses),
        }

    @staticmethod
    def impartial_game_nim_and_beatty(
        heap_bounds: Sequence[int] = (4, 4, 4),
        beatty_limit: int = 50,
    ) -> dict[str, Any]:
        """
        Compute exact recursive minimum-excluded-value (mex) values on multi-heap impartial games
        and verify mex(h) == xor(h) across the full bounded grid (plus restricted-move failing twin),
        AND verify the exact zero-float golden complementary partition floor(n*phi) = (n + isqrt(5*n^2)) // 2.
        """
        bounds = tuple(_exact_int(b) for b in heap_bounds)
        if not bounds or any(b < 0 for b in bounds):
            raise ValueError("heap_bounds must be non-empty non-negative integers")
        lim = _exact_int(beatty_limit)
        if lim < 2:
            raise ValueError("beatty_limit must be >= 2")

        g: dict[tuple[int, ...], int] = {}
        for pos in itertools.product(*(range(b + 1) for b in bounds)):
            moves: set[int] = set()
            for dim_i, val in enumerate(pos):
                for nxt_v in range(val):
                    moves.add(g[pos[:dim_i] + (nxt_v,) + pos[dim_i + 1:]])
            m = 0
            while m in moves:
                m += 1
            g[pos] = m

        xor_exact = all(
            val == reduce(lambda x, y: x ^ y, pos, 0)
            for pos, val in g.items()
        )
        # Failing twin: single-heap subtraction game allowing only removals of 1 or 2 breaks mex(3) == 3
        g_sub = [0]
        for h in range(1, max(4, bounds[0] + 1)):
            mv = {g_sub[h - step] for step in (1, 2) if h >= step}
            m = 0
            while m in mv:
                m += 1
            g_sub.append(m)
        restricted_breaks_xor = g_sub[3] != 3

        # Exact zero-float golden complementary partition: a_n = (n + isqrt(5*n^2)) // 2, b_n = a_n + n
        a_set: set[int] = set()
        b_set: set[int] = set()
        for n in range(1, lim + 2):
            an = (n + math.isqrt(5 * n * n)) // 2
            bn = an + n
            if an <= lim:
                a_set.add(an)
            if bn <= lim:
                b_set.add(bn)
        beatty_disjoint = (a_set & b_set) == set()
        beatty_covers = (a_set | b_set) == set(range(1, lim + 1))
        return {
            "heap_bounds": bounds,
            "states_evaluated": len(g),
            "xor_equilibrium_exact": xor_exact,
            "restricted_subtraction_breaks_xor": restricted_breaks_xor,
            "beatty_limit": lim,
            "beatty_A_count": len(a_set),
            "beatty_B_count": len(b_set),
            "beatty_partition_exact": beatty_disjoint and beatty_covers,
        }

    @staticmethod
    def linear_system_reachability_duality(
        A: Sequence[Sequence[int | Fraction]],
        B: Sequence[Sequence[int | Fraction]],
        C: Sequence[Sequence[int | Fraction]] | None = None,
    ) -> dict[str, Any]:
        """
        Compute exact rational reachability matrix [B, AB, ..., A^(n-1)B], its rank, left-nullspace
        uncontrollable obstruction vectors (w^T [B, AB, ...] == 0), and optional observability duality
        rank(O(A, C)) == rank(C(A^T, C^T)).
        """
        n = len(A)
        if n == 0 or any(len(row) != n for row in A):
            raise ValueError("State matrix A must be non-empty square")
        A_q = [[_Q(v) for v in row] for row in A]
        B_q = [[_Q(v) for v in row] for row in B]
        if len(B_q) != n or not B_q[0] or any(len(row) != len(B_q[0]) for row in B_q):
            raise ValueError("Input matrix B must have n rows and >= 1 column")

        def build_reach(mat_a: list[list[Fraction]], mat_b: list[list[Fraction]]) -> list[list[Fraction]]:
            dim = len(mat_a)
            cols_acc: list[list[Fraction]] = [[] for _ in range(dim)]
            cur = mat_b
            for step in range(dim):
                for r in range(dim):
                    cols_acc[r].extend(cur[r])
                if step + 1 < dim:
                    cur = matmul_Q(mat_a, cur)
            return cols_acc

        R_mat = build_reach(A_q, B_q)
        rank_R = len(rref_Q(R_mat)[1])
        # Left nullspace of R_mat = nullspace(R_mat^T)
        RT = [[R_mat[r][c] for r in range(n)] for c in range(len(R_mat[0]))]
        left_null = nullspace_Q(RT)
        obs_rank: int | None = None
        dual_reach_rank: int | None = None
        duality_exact: bool | None = None
        if C is not None:
            C_q = [[_Q(v) for v in row] for row in C]
            if not C_q or any(len(row) != n for row in C_q):
                raise ValueError("Output matrix C must have n columns")
            # Observability matrix O = [C; CA; ...; CA^(n-1)]
            O_rows: list[list[Fraction]] = []
            cur_c = C_q
            for step in range(n):
                O_rows.extend(cur_c)
                if step + 1 < n:
                    cur_c = matmul_Q(cur_c, A_q)
            obs_rank = len(rref_Q(O_rows)[1])
            AT = [[A_q[c][r] for c in range(n)] for r in range(n)]
            CT = [[C_q[c][r] for c in range(len(C_q))] for r in range(n)]
            dual_reach_rank = len(rref_Q(build_reach(AT, CT))[1])
            duality_exact = obs_rank == dual_reach_rank

        return {
            "state_dim": n,
            "reachability_rank": rank_R,
            "is_controllable": rank_R == n,
            "uncontrollable_left_modes": tuple(tuple(v) for v in left_null),
            "observability_rank": obs_rank,
            "dual_reachability_rank": dual_reach_rank,
            "observability_duality_exact": duality_exact,
        }


class FormalAnalysisAndGeometry:
    """
    Exact zero-float formal ODE/PDE recurrences, pullback degree-escape, polyhedral reciprocity,
    chiral connected-sum invariants, subdivision-invariant loop holonomy, formal Laurent residues,
    discrete harmonic Green kernels, nilpotent integral resolvents, discrete variational conservation,
    and cellular critical-point inequalities.
    """

    @staticmethod
    def formal_ode_and_inverse_pde(
        ode_terms: int = 6,
        pde_degree: int = 6,
        power_r: int = 2,
    ) -> dict[str, Any]:
        """
        1. Exact formal nonlinear third-order ODE F''' = F * F'' recurrence:
               a_k = sum_{j=0}^{k-1} C(3k - 1, 3j + 2) * a_j * a_{k-1-j}.
        2. Exact formal inverse-series conservation PDE for F(t, x) = x - t * x^r (r >= 2):
           G(t, y) satisfies partial_t G == G^r * partial_y G identically, paired with failing
           exponent twin partial_t G != G^(r-1) * partial_y G.
        """
        nt = _exact_int(ode_terms)
        deg = _exact_int(pde_degree)
        r = _exact_int(power_r)
        if nt < 1 or deg < 2 or r < 2:
            raise ValueError("ode_terms >= 1, pde_degree >= 2, and power_r >= 2 required")
        a = [1]
        for k in range(1, nt):
            a.append(sum(math.comb(3 * k - 1, 3 * j + 2) * a[j] * a[k - 1 - j] for j in range(k)))

        # Formal inverse G(t, y) = sum_{n>=0} C(r*n, n)/((r-1)*n + 1) * t^n * y^((r-1)*n + 1)
        max_y = (r - 1) * deg + 1
        g_c = [Fraction(0)] * (max_y + 1)
        gt_c = [Fraction(0)] * (max_y + 1)
        gy_c = [Fraction(0)] * (max_y + 1)
        for n in range(deg + 1):
            y_pow = (r - 1) * n + 1
            coeff = Fraction(math.comb(r * n, n), y_pow)
            g_c[y_pow] = coeff
            gt_c[y_pow] = n * coeff
            gy_c[y_pow - 1] = y_pow * coeff

        def trunc_mul(u: Sequence[Fraction], v: Sequence[Fraction], lim: int) -> list[Fraction]:
            out = [Fraction(0)] * (lim + 1)
            for i in range(lim + 1):
                if u[i] == 0:
                    continue
                for j in range(lim + 1 - i):
                    if v[j] != 0:
                        out[i + j] += u[i] * v[j]
            return out

        g_pow_rm1 = [Fraction(1)] + [Fraction(0)] * max_y
        for _ in range(r - 1):
            g_pow_rm1 = trunc_mul(g_pow_rm1, g_c, max_y)
        g_pow_r = trunc_mul(g_pow_rm1, g_c, max_y)
        rhs_exact = trunc_mul(g_pow_r, gy_c, max_y)
        rhs_wrong_exp = trunc_mul(g_pow_rm1, gy_c, max_y)
        return {
            "ode_coefficients": tuple(a),
            "power_r": r,
            "pde_exact": gt_c[: max_y + 1] == rhs_exact[: max_y + 1],
            "wrong_exponent_twin_fails": gt_c[: max_y + 1] != rhs_wrong_exp[: max_y + 1],
        }

    @staticmethod
    def polynomial_pullback_degree_escape(
        map_coeffs: Sequence[int | Fraction],
        max_degree: int = 8,
    ) -> dict[str, Any]:
        """
        Audit exact polynomial pullback operator (U f)(x) = f(T(x)) over Q:
        verifies exact algebraic linearity and multiplicativity on polynomial rings, and tests
        whether deg(T) >= 2 forces unbounded degree escape deg(U(x^d)) = d * deg(T) > d.
        """
        T = _poly_trim_Q(map_coeffs)
        deg_T = len(T) - 1
        md = _exact_int(max_degree)
        if md < 1:
            raise ValueError("max_degree must be >= 1")
        f1 = [Fraction(3), Fraction(2)]              # 3 + 2x
        f2 = [Fraction(-1), Fraction(0), Fraction(1)]  # -1 + x^2
        alpha, beta = Fraction(3), Fraction(-5)
        u_f1 = _poly_compose_Q(f1, T)
        u_f2 = _poly_compose_Q(f2, T)
        comb_in = _poly_add_Q([alpha * c for c in f1], [beta * c for c in f2])
        lin_exact = _poly_compose_Q(comb_in, T) == _poly_add_Q([alpha * c for c in u_f1], [beta * c for c in u_f2])
        mul_exact = _poly_compose_Q(_poly_mul_Q(f1, f2), T) == _poly_mul_Q(u_f1, u_f2)

        monomial_out_degs: list[int] = []
        for d in range(1, md + 1):
            mono = [Fraction(0)] * d + [Fraction(1)]
            out_p = _poly_compose_Q(mono, T)
            monomial_out_degs.append(len(out_p) - 1)
        escapes = all(monomial_out_degs[d - 1] > d for d in range(1, md + 1))
        return {
            "map_degree": deg_T,
            "linear_exact": lin_exact,
            "multiplicative_exact": mul_exact,
            "monomial_output_degrees": tuple(monomial_out_degs),
            "escapes_every_finite_degree": escapes,
        }

    @staticmethod
    def polyhedral_lattice_reciprocity(
        dim: int,
        max_dilation: int = 8,
        polytope: str = "simplex",
    ) -> dict[str, Any]:
        """
        Verify exact polyhedral lattice-point polynomial reciprocity:
            (-1)^d * L_P(-t) == L_{int(P)}(t)
        for standard d-simplex and unit d-cube across dilations t = 1..max_dilation over Q.
        """
        d = _exact_int(dim)
        mt = _exact_int(max_dilation)
        if d < 1 or mt < 1:
            raise ValueError("dim >= 1 and max_dilation >= 1 required")
        if polytope not in ("simplex", "cube"):
            raise ValueError("polytope must be 'simplex' or 'cube'")

        def binom_Q(num: int, k: int) -> Fraction:
            res = Fraction(1)
            for j in range(k):
                res *= Fraction(num - j, j + 1)
            return res

        def L_poly(t: int) -> Fraction:
            return binom_Q(t + d, d) if polytope == "simplex" else Fraction((t + 1) ** d)

        def L_int(t: int) -> Fraction:
            return binom_Q(t - 1, d) if polytope == "simplex" else Fraction((t - 1) ** d)

        sign = -1 if (d % 2 == 1) else 1
        reciprocity_ok = all(sign * L_poly(-t) == L_int(t) for t in range(1, mt + 1))
        dropped_sign_fails = (d % 2 == 1) and any(L_poly(-t) != L_int(t) for t in range(1, mt + 1))
        return {
            "dim": d,
            "polytope": polytope,
            "closed_counts": tuple(L_poly(t) for t in range(1, mt + 1)),
            "interior_counts": tuple(L_int(t) for t in range(1, mt + 1)),
            "reciprocity_exact": reciprocity_ok,
            "dropped_sign_fails_on_odd_dim": dropped_sign_fails,
        }

    @staticmethod
    def connected_sum_chiral_separation(
        poly_a: Sequence[int],
        poly_b: Sequence[int],
        sig_a: int,
        sig_b: int,
    ) -> dict[str, Any]:
        """
        Compare connected sum A # B against chiral mirror sum A # mirror(B):
        mirror reverses polynomial coefficients (identical whenever palindromic), whereas additive
        signed chirality sigma(A # B) = sig_a + sig_b vs sigma(A # mirror(B)) = sig_a - sig_b separates them.
        """
        pa = _poly_trim_Q([_exact_int(v) for v in poly_a])
        pb = _poly_trim_Q([_exact_int(v) for v in poly_b])
        if not poly_a or not poly_b:
            raise ValueError("Polynomials must be non-empty")
        pb_mirror = _poly_trim_Q(list(reversed(pb)))
        prod_same = tuple(int(v) for v in _poly_mul_Q(pa, pb))
        prod_mirror = tuple(int(v) for v in _poly_mul_Q(pa, pb_mirror))
        sa, sb = _exact_int(sig_a), _exact_int(sig_b)
        sig_same = sa + sb
        sig_mirror = sa - sb
        return {
            "sum_poly_same": prod_same,
            "sum_poly_mirror": prod_mirror,
            "polynomial_blind_to_chirality": prod_same == prod_mirror,
            "signature_same": sig_same,
            "signature_mirror": sig_mirror,
            "signature_separates": sig_same != sig_mirror,
        }

    @staticmethod
    def subdivision_loop_holonomy(
        subdivisions: Sequence[int] = (1, 2, 4, 8, 16),
        mode: str = "rotational",
    ) -> dict[str, Any]:
        """
        Evaluate exact rational boundary circulation around [0, 1]^2 across dyadic subdivisions:
          - 'rotational': omega = -y dx + x dy (d omega = 2 dx^dy), circulation == 2 invariant across all s.
          - 'exact_potential': omega = d(x^2 + y^2), circulation == 0 invariant across all s.
          - 'unscaled_drift': failing non-conservative twin dropping edge step scaling, drifting with s.
        """
        subs = tuple(_exact_int(s) for s in subdivisions)
        if not subs or any(s < 1 for s in subs):
            raise ValueError("All subdivision counts must be positive integers")
        if mode not in ("rotational", "exact_potential", "unscaled_drift"):
            raise ValueError("mode must be 'rotational', 'exact_potential', or 'unscaled_drift'")

        values: list[Fraction] = []
        for s in subs:
            h = Fraction(1, s)
            pts: list[tuple[Fraction, Fraction]] = (
                [(i * h, Fraction(0)) for i in range(s)]
                + [(Fraction(1), i * h) for i in range(s)]
                + [(Fraction(1) - i * h, Fraction(1)) for i in range(s)]
                + [(Fraction(0), Fraction(1) - i * h) for i in range(s)]
            )
            n = len(pts)
            if mode == "rotational":
                val = sum(
                    (pts[k][0] * pts[(k + 1) % n][1] - pts[k][1] * pts[(k + 1) % n][0] for k in range(n)),
                    Fraction(0),
                )
            elif mode == "exact_potential":
                val = sum(
                    (
                        (pts[(k + 1) % n][0] ** 2 + pts[(k + 1) % n][1] ** 2)
                        - (pts[k][0] ** 2 + pts[k][1] ** 2)
                        for k in range(n)
                    ),
                    Fraction(0),
                )
            else:
                # Non-conservative unscaled vertex sum (drops edge metric h) -> grows linearly with s
                val = sum((pts[k][0] + pts[k][1] for k in range(n)), Fraction(0))
            values.append(val)

        return {
            "mode": mode,
            "subdivisions": subs,
            "circulations": tuple(values),
            "subdivision_invariant": len(set(values)) == 1,
            "invariant_value": values[0] if len(set(values)) == 1 else None,
        }

    @staticmethod
    def formal_laurent_residue_and_discrete_cr(
        series_coeffs: Sequence[int | Fraction],
        u_fn: Callable[[int, int], int | Fraction],
        v_fn: Callable[[int, int], int | Fraction],
        grid_radius: int = 2,
        min_power: int = 0,
    ) -> dict[str, Any]:
        """
        1. Compute the exact formal Laurent series quotient q(z) = f'(z)/f(z) for
           f(z) = sum_{k>=0} c_k z^(min_power + k) (supporting zeros with valuation > 0 and poles
           with valuation < 0) and extract Res_{z=0}(f'/f) = [z^(-1)] q(z) directly over Q.
        2. Test centered Cauchy-Riemann and unit-step harmonicity on [-R,R]^2.
           Test their stride-two consequence on the inner square, where all
           four neighboring equations were sampled. Laplacians are unscaled.
        """
        coeffs = [_Q(c) for c in series_coeffs]
        mp = _exact_int(min_power)
        first_nz = next((idx for idx, c in enumerate(coeffs) if c != 0), None)
        if first_nz is None:
            raise ValueError("Formal series must be non-zero to compute logarithmic-derivative residue")
        # Write f(z) = z^m * h(z) with m = mp + first_nz and h_0 != 0; f'(z) = z^(m-1) * g(z)
        m_val = mp + first_nz
        h = coeffs[first_nz:]
        g = [Fraction(m_val + j) * h[j] for j in range(len(h))]
        # Exact formal power-series division q(z) = g(z) / h(z), where f'/f = z^(-1) * q(z)
        q_series: list[Fraction] = []
        for k in range(len(h)):
            rem = g[k] - sum((q_series[j] * h[k - j] for j in range(k)), Fraction(0))
            q_series.append(rem / h[0])
        res_val = q_series[0]  # exact coefficient of z^(-1) in z^(-1) * q(z) = f'(z) / f(z)
        rad = _exact_int(grid_radius)
        if rad < 1:
            raise ValueError("grid_radius must be >= 1")
        cr_ok = True
        lap_u_zero = True
        lap_v_zero = True
        max_abs_lap_u = Fraction(0)
        max_abs_stride_two = [Fraction(0), Fraction(0)]
        for x in range(-rad, rad + 1):
            for y in range(-rad, rad + 1):
                ux_p, ux_m = _Q(u_fn(x + 1, y)), _Q(u_fn(x - 1, y))
                uy_p, uy_m = _Q(u_fn(x, y + 1)), _Q(u_fn(x, y - 1))
                u0 = _Q(u_fn(x, y))
                vx_p, vx_m = _Q(v_fn(x + 1, y)), _Q(v_fn(x - 1, y))
                vy_p, vy_m = _Q(v_fn(x, y + 1)), _Q(v_fn(x, y - 1))
                v0 = _Q(v_fn(x, y))
                if (ux_p - ux_m) != (vy_p - vy_m) or (uy_p - uy_m) != -(vx_p - vx_m):
                    cr_ok = False
                lu = ux_p + ux_m + uy_p + uy_m - 4 * u0
                lv = vx_p + vx_m + vy_p + vy_m - 4 * v0
                if lu != 0:
                    lap_u_zero = False
                    if abs(lu) > max_abs_lap_u:
                        max_abs_lap_u = abs(lu)
                if lv != 0:
                    lap_v_zero = False
                if abs(x) < rad and abs(y) < rad:
                    for i, (field, center) in enumerate(((u_fn, u0), (v_fn, v0))):
                        lap = (_Q(field(x + 2, y)) + _Q(field(x - 2, y))
                               + _Q(field(x, y + 2)) + _Q(field(x, y - 2)) - 4 * center)
                        max_abs_stride_two[i] = max(max_abs_stride_two[i], abs(lap))
        return {
            "zero_order": m_val,
            "valuation": m_val,
            "logarithmic_residue": res_val,
            "log_deriv_series_from_zm1": tuple(q_series),
            "discrete_cr_exact": cr_ok,
            "discrete_harmonic_u": lap_u_zero,
            "discrete_harmonic_v": lap_v_zero,
            "max_abs_laplacian_u": max_abs_lap_u,
            "max_abs_stride_two_laplacian_u": max_abs_stride_two[0],
            "max_abs_stride_two_laplacian_v": max_abs_stride_two[1],
        }

    @staticmethod
    def discrete_harmonic_greens_kernel(
        n_segments: int,
        left_val: int | Fraction = 2,
        right_val: int | Fraction = 14,
        interior_source: Sequence[int | Fraction] | None = None,
    ) -> dict[str, Any]:
        """
        Invert the interior path Laplacian L_int exactly over Q to certify G_ij == min(i,j)*(N-max(i,j))/N > 0,
        solve the exact Dirichlet boundary problem, and audit the discrete maximum principle
        (violated when a positive interior source pushes interior values above boundary extrema).
        """
        N = _exact_int(n_segments)
        if N < 2:
            raise ValueError("n_segments must be >= 2")
        n = N - 1
        L_int = [[Fraction(2 if i == j else (-1 if abs(i - j) == 1 else 0)) for j in range(n)] for i in range(n)]
        G = inv_Q(L_int)
        formula_exact = all(
            G[i][j] == Fraction(min(i + 1, j + 1) * (N - max(i + 1, j + 1)), N) and G[i][j] > 0
            for i in range(n) for j in range(n)
        )
        u0, uN = _Q(left_val), _Q(right_val)
        src = [Fraction(0)] * n if interior_source is None else [_Q(v) for v in interior_source]
        if len(src) != n:
            raise ValueError("interior_source length must equal n_segments - 1")
        rhs = [src[i] + (u0 if i == 0 else Fraction(0)) + (uN if i == n - 1 else Fraction(0)) for i in range(n)]
        u_int = [sum((G[i][j] * rhs[j] for j in range(n)), Fraction(0)) for i in range(n)]
        u_full = (u0,) + tuple(u_int) + (uN,)
        avg_exact = all(2 * u_full[k] == u_full[k - 1] + u_full[k + 1] for k in range(1, N))
        lo_b, hi_b = min(u0, uN), max(u0, uN)
        max_princ_holds = all(lo_b <= u_full[k] <= hi_b for k in range(1, N))
        return {
            "n_segments": N,
            "greens_matrix": tuple(tuple(row) for row in G),
            "greens_formula_and_positivity_exact": formula_exact,
            "solution": u_full,
            "interior_averaging_exact": avg_exact,
            "maximum_principle_holds": max_princ_holds,
        }

    @staticmethod
    def volterra_neumann_vs_fredholm(n: int, lam: int | Fraction = 3) -> dict[str, Any]:
        """
        Compare nilpotent strictly lower-triangular discrete Volterra operator K (K^n == 0),
        whose exact terminating Neumann series sum_{k=0}^{n-1} lam^k K^k inverts (I - lam*K) for every lam in Q,
        against the non-nilpotent rank-1 Fredholm twin F = (1/n) J whose (I - F) is strictly singular.
        """
        dim = _exact_int(n)
        if dim < 2:
            raise ValueError("Dimension n >= 2 required")
        lam_q = _Q(lam)
        I_n = [[Fraction(1 if i == j else 0) for j in range(dim)] for i in range(dim)]
        K = [[Fraction(1 if i > j else 0) for j in range(dim)] for i in range(dim)]
        ImLK = [[I_n[i][j] - lam_q * K[i][j] for j in range(dim)] for i in range(dim)]
        series_inv = [[Fraction(0)] * dim for _ in range(dim)]
        cur_pow = [row[:] for row in I_n]
        lam_pow = Fraction(1)
        for _ in range(dim):
            for i in range(dim):
                for j in range(dim):
                    series_inv[i][j] += lam_pow * cur_pow[i][j]
            cur_pow = matmul_Q(cur_pow, K)
            lam_pow *= lam_q
        nilpotent_exact = all(cur_pow[i][j] == 0 for i in range(dim) for j in range(dim))
        resolvent_exact = matmul_Q(ImLK, series_inv) == I_n

        # Singular Fredholm rank-1 twin: (I - (1/n) J) * (1, ..., 1)^T == 0
        F_sing = [[Fraction(1 if i == j else 0) - Fraction(1, dim) for j in range(dim)] for i in range(dim)]
        fredholm_null = nullspace_Q(F_sing)
        return {
            "dim": dim,
            "lam": lam_q,
            "volterra_nilpotent_exact": nilpotent_exact,
            "neumann_resolvent_exact": resolvent_exact,
            "fredholm_singular_det_zero": det_Q(F_sing) == 0,
            "fredholm_null_dim": len(fredholm_null),
        }

    @staticmethod
    def discrete_variational_noether(
        n_steps: int,
        q_start: int | Fraction,
        q_end: int | Fraction,
        perturbation: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """
        Solve exact discrete stationarity q_{k+1} - 2 q_k + q_{k-1} == 0 for fixed-endpoint quadratic
        action S(q) = (1/2) sum (q_{k+1} - q_k)^2, verify translation-symmetry momentum conservation
        p_k = q_{k+1} - q_k == const, and certify strict action increase S(q* + eta) - S(q*) == S(eta) > 0.
        """
        N = _exact_int(n_steps)
        if N < 2:
            raise ValueError("n_steps must be >= 2")
        qs, qe = _Q(q_start), _Q(q_end)
        eta = [_Q(v) for v in perturbation]
        if len(eta) != N + 1:
            raise ValueError("perturbation length must equal n_steps + 1")
        if eta[0] != 0 or eta[-1] != 0:
            raise ValueError("Fixed-endpoint perturbation must vanish at both endpoints")
        step_p = (qe - qs) / N
        q_opt = tuple(qs + step_p * k for k in range(N + 1))

        def action(path: Sequence[Fraction]) -> Fraction:
            return sum(((path[k + 1] - path[k]) ** 2 for k in range(N)), Fraction(0)) / 2

        stationarity_ok = all(q_opt[k + 1] - 2 * q_opt[k] + q_opt[k - 1] == 0 for k in range(1, N))
        momenta = tuple(q_opt[k + 1] - q_opt[k] for k in range(N))
        momentum_conserved = len(set(momenta)) == 1
        q_pert = tuple(q_opt[k] + eta[k] for k in range(N + 1))
        s_opt = action(q_opt)
        s_pert = action(q_pert)
        s_eta = action(eta)
        return {
            "q_opt": q_opt,
            "conserved_momentum": step_p,
            "stationarity_exact": stationarity_ok,
            "momentum_conserved_exact": momentum_conserved,
            "action_opt": s_opt,
            "action_perturbed": s_pert,
            "action_excess": s_pert - s_opt,
            "excess_equals_perturbation_action": (s_pert - s_opt) == s_eta,
            "strict_minimizer_on_nonzero_eta": (any(v != 0 for v in eta) and (s_pert - s_opt) > 0),
        }

    @staticmethod
    def cellular_morse_inequalities(
        critical_counts: Sequence[int],
        betti_numbers: Sequence[int],
    ) -> dict[str, Any]:
        """
        Verify exact discrete weak & strong cellular critical-point inequalities:
          - Weak:   c_k >= beta_k for every k = 0..d
          - Strong: sum_{j=0}^k (-1)^(k-j) c_j >= sum_{j=0}^k (-1)^(k-j) beta_j for every k = 0..d
          - Euler:  sum_{j=0}^d (-1)^j c_j == sum_{j=0}^d (-1)^j beta_j.
        """
        cs = tuple(_exact_int(v) for v in critical_counts)
        bs = tuple(_exact_int(v) for v in betti_numbers)
        if not cs or len(cs) != len(bs):
            raise ValueError("critical_counts and betti_numbers must be non-empty of equal length")
        if any(v < 0 for v in cs) or any(v < 0 for v in bs):
            raise ValueError("Counts and Betti numbers must be non-negative")
        d = len(cs)
        weak_ok = all(cs[k] >= bs[k] for k in range(d))
        strong_slacks = tuple(
            sum(((-1) ** (k - j)) * (cs[j] - bs[j]) for j in range(k + 1))
            for k in range(d)
        )
        strong_ok = all(s >= 0 for s in strong_slacks)
        chi_c = sum(((-1) ** j) * cs[j] for j in range(d))
        chi_b = sum(((-1) ** j) * bs[j] for j in range(d))
        euler_ok = chi_c == chi_b
        return {
            "weak_holds": weak_ok,
            "strong_slacks": strong_slacks,
            "strong_holds": strong_ok and euler_ok,
            "euler_characteristic_critical": chi_c,
            "euler_characteristic_betti": chi_b,
            "euler_exact": euler_ok,
            "all_morse_satisfied": weak_ok and strong_ok and euler_ok,
        }


class RationalJet:
    """Exact truncated power series in Q[eps]/(eps^order) with multiplicative & compositional inversion."""

    def __init__(self, coeffs: Sequence[int | Fraction], order: int | None = None) -> None:
        c = [_Q(v) for v in coeffs]
        if order is None:
            order = len(c)
        order = _exact_int(order)
        if order < 1:
            raise ValueError("Jet order must be >= 1")
        self.order = order
        self.c = (c + [Fraction(0)] * order)[:order]

    def __add__(self, other: RationalJet) -> RationalJet:
        if self.order != other.order:
            raise ValueError("Jet orders must match")
        return RationalJet([a + b for a, b in zip(self.c, other.c)], self.order)

    def __sub__(self, other: RationalJet) -> RationalJet:
        if self.order != other.order:
            raise ValueError("Jet orders must match")
        return RationalJet([a - b for a, b in zip(self.c, other.c)], self.order)

    def __mul__(self, other: RationalJet) -> RationalJet:
        if self.order != other.order:
            raise ValueError("Jet orders must match")
        n = self.order
        out = [Fraction(0)] * n
        for i in range(n):
            if self.c[i] == 0:
                continue
            for j in range(n - i):
                out[i + j] += self.c[i] * other.c[j]
        return RationalJet(out, n)

    def inv(self) -> RationalJet:
        if self.c[0] == 0:
            raise ZeroDivisionError("Non-unit jet: constant term is 0")
        n = self.order
        out = [Fraction(0)] * n
        inv0 = Fraction(1) / self.c[0]
        out[0] = inv0
        for k in range(1, n):
            s = sum(self.c[j] * out[k - j] for j in range(1, k + 1))
            out[k] = -s * inv0
        return RationalJet(out, n)

    def compose(self, inner: RationalJet) -> RationalJet:
        if self.order != inner.order:
            raise ValueError("Jet orders must match")
        if inner.c[0] != 0:
            raise ValueError("Formal composition requires zero constant term in inner jet")
        n = self.order
        acc = RationalJet([Fraction(0)] * n, n)
        power = RationalJet([Fraction(1)] + [Fraction(0)] * (n - 1), n)
        for k in range(n):
            if self.c[k] != 0:
                acc = acc + RationalJet([self.c[k] * v for v in power.c], n)
            power = power * inner
        return acc

    def formal_inverse(self) -> RationalJet:
        if self.order < 2 or self.c[0] != 0 or self.c[1] == 0:
            raise ValueError("Compositional inverse exists iff order >= 2, f(0) == 0, and f'(0) != 0")
        n = self.order
        g = [Fraction(0)] * n
        g[1] = Fraction(1) / self.c[1]
        for k in range(2, n):
            comp = self.compose(RationalJet(g, n))
            g[k] = -comp.c[k] / self.c[1]
        return RationalJet(g, n)


class EllipticCurveFp:
    """Exact short cubic curve y^2 = x^3 + a*x + b over prime field F_p (p > 3)."""

    def __init__(self, a: int, b: int, p: int) -> None:
        a, b, p = _exact_int(a), _exact_int(b), _exact_int(p)
        if p <= 3 or any(p % d == 0 for d in range(2, math.isqrt(p) + 1)):
            raise ValueError("p must be a prime > 3")
        self.a = a % p
        self.b = b % p
        self.p = p
        self.discriminant = (-16 * (4 * (self.a ** 3) + 27 * (self.b ** 2))) % p

    def is_nonsingular(self) -> bool:
        return self.discriminant != 0

    def on_curve(self, P: tuple[int, int] | None) -> bool:
        if P is None:
            return True
        x, y = _exact_int(P[0]), _exact_int(P[1])
        return (y * y - (x * x * x + self.a * x + self.b)) % self.p == 0

    def add(self, P: tuple[int, int] | None, Q: tuple[int, int] | None) -> tuple[int, int] | None:
        if not self.is_nonsingular():
            raise ValueError("Group law requires a nonsingular cubic curve (discriminant != 0)")
        if P is None:
            return Q
        if Q is None:
            return P
        x1, y1 = _exact_int(P[0]) % self.p, _exact_int(P[1]) % self.p
        x2, y2 = _exact_int(Q[0]) % self.p, _exact_int(Q[1]) % self.p
        p = self.p
        if x1 == x2 and (y1 + y2) % p == 0:
            return None
        if (x1, y1) == (x2, y2):
            if (2 * y1) % p == 0:
                return None
            lam = ((3 * x1 * x1 + self.a) * pow(2 * y1, -1, p)) % p
        else:
            lam = ((y2 - y1) * pow((x2 - x1) % p, -1, p)) % p
        x3 = (lam * lam - x1 - x2) % p
        y3 = (lam * (x1 - x3) - y1) % p
        return (x3, y3)

    def mul(self, k: int, P: tuple[int, int] | None) -> tuple[int, int] | None:
        k = _exact_int(k)
        if k < 0:
            P = None if P is None else (P[0], (-P[1]) % self.p)
            k = -k
        res: tuple[int, int] | None = None
        addend = P
        while k > 0:
            if k & 1:
                res = self.add(res, addend)
            addend = self.add(addend, addend)
            k >>= 1
        return res

    def all_points(self) -> list[tuple[int, int] | None]:
        pts: list[tuple[int, int] | None] = [None]
        p = self.p
        for x in range(p):
            rhs = (x * x * x + self.a * x + self.b) % p
            for y in range(p):
                if (y * y) % p == rhs:
                    pts.append((x, y))
        return pts


class HomologyStabilizerAndIdealEngine:
    """Exact zero-float frontier engines (Hodge/torsion, persistent homology, quantum stabilizers,
    Tutte polynomial, tropical max-plus, reduced Grobner basis, Q-LLL, Hensel lifting,
    max-flow/min-cut, character orthogonality, and confluent term rewriting)."""

    @staticmethod
    def simplicial_hodge_and_torsion(
        vertices: Sequence[int],
        triangles: Sequence[Sequence[int]],
        cochain: Sequence[int | Fraction] | None = None,
    ) -> dict[str, Any]:
        verts = sorted({_exact_int(v) for v in vertices})
        if not verts:
            raise ValueError("Simplicial complex must have at least one vertex")
        v_idx = {v: i for i, v in enumerate(verts)}
        edge_set: set[tuple[int, int]] = set()
        tris: list[tuple[int, int, int]] = []
        for tri in triangles:
            if len(tri) != 3:
                raise ValueError("Each triangle must have exactly 3 vertices")
            a, b, c = sorted(_exact_int(x) for x in tri)
            if a == b or b == c or a not in v_idx or b not in v_idx or c not in v_idx:
                raise ValueError(f"Invalid triangle {tri!r}")
            tris.append((a, b, c))
            edge_set.add((a, b))
            edge_set.add((a, c))
            edge_set.add((b, c))
        edges = sorted(edge_set)
        e_idx = {e: i for i, e in enumerate(edges)}

        d0 = [[0] * len(verts) for _ in range(len(edges))]
        for ei, (u, v) in enumerate(edges):
            d0[ei][v_idx[u]] = -1
            d0[ei][v_idx[v]] = 1
        d1 = [[0] * len(edges) for _ in range(len(tris))]
        for fi, (a, b, c) in enumerate(tris):
            d1[fi][e_idx[(b, c)]] = 1
            d1[fi][e_idx[(a, c)]] = -1
            d1[fi][e_idx[(a, b)]] = 1

        chain_exact = (not d1) or all(val == 0 for row in matmul_Q(d1, d0) for val in row)
        r0 = len(rref_Q(d0)[1]) if d0 else 0
        r1 = len(rref_Q(d1)[1]) if d1 else 0
        betti_Q = (len(verts) - r0, (len(edges) - r1) - r0, len(tris) - r1)
        snf_del2 = smith_normal_form_Z(_mat_T_exact(d1))["invariant_factors"] if d1 else ()
        h1_torsion_Z = tuple(d for d in snf_del2 if d > 1)

        out: dict[str, Any] = {
            "vertex_count": len(verts),
            "edge_count": len(edges),
            "triangle_count": len(tris),
            "euler_characteristic": len(verts) - len(edges) + len(tris),
            "d1_d0_zero": chain_exact,
            "betti_Q": betti_Q,
            "h1_torsion_Z": h1_torsion_Z,
            "d0": d0,
            "d1": d1,
        }
        if cochain is not None:
            if len(cochain) != len(edges):
                raise ValueError(f"Cochain length {len(cochain)} must equal edge count {len(edges)}")
            w = [_Q(v) for v in cochain]
            exact_p = _project_colspace_Q(d0, w)
            coexact_p = _project_colspace_Q(_mat_T_exact(d1), w) if d1 else [Fraction(0)] * len(edges)
            harm_p = [w[i] - exact_p[i] - coexact_p[i] for i in range(len(edges))]
            out.update({
                "exact": exact_p,
                "coexact": coexact_p,
                "harmonic": harm_p,
                "reconstructs_exact": [exact_p[i] + coexact_p[i] + harm_p[i] for i in range(len(edges))] == w,
                "pairwise_orthogonal": (
                    _dot_Q_exact(exact_p, coexact_p) == 0
                    and _dot_Q_exact(exact_p, harm_p) == 0
                    and _dot_Q_exact(coexact_p, harm_p) == 0
                ),
                "harmonic_in_ker": (
                    (not d1 or all(v == 0 for v in _mat_vec_Q_exact(d1, harm_p)))
                    and all(v == 0 for v in _mat_vec_Q_exact(_mat_T_exact(d0), harm_p))
                ),
            })
        return out

    @staticmethod
    def persistent_homology_Q(filtration: Sequence[tuple[int | Fraction, Sequence[int]]]) -> dict[str, Any]:
        """Exact rational persistent homology via sparse boundary-matrix column reduction."""
        idx_of: dict[tuple[int, ...], int] = {}
        norm_filt: list[tuple[Fraction, tuple[int, ...]]] = []
        for i, (scale, simp) in enumerate(filtration):
            sc = _Q(scale)
            s = tuple(sorted(_exact_int(v) for v in simp))
            if not s or len(set(s)) != len(s):
                raise ValueError(f"Invalid simplex {simp!r}")
            if s in idx_of:
                raise ValueError(f"Duplicate simplex {s!r} in filtration")
            if len(s) > 1:
                for k in range(len(s)):
                    face = s[:k] + s[k + 1:]
                    if face not in idx_of:
                        raise ValueError(f"Filtration violation: face {face} missing before {s}")
                    if norm_filt[idx_of[face]][0] > sc:
                        raise ValueError(f"Scale violation: face {face} enters after {s}")
            idx_of[s] = i
            norm_filt.append((sc, s))

        cols: list[dict[int, Fraction]] = []
        for _, s in norm_filt:
            if len(s) <= 1:
                cols.append({})
            else:
                col: dict[int, Fraction] = {}
                for k in range(len(s)):
                    face = s[:k] + s[k + 1:]
                    col[idx_of[face]] = Fraction(-1 if k % 2 == 1 else 1)
                cols.append(col)

        low_to_col: dict[int, int] = {}
        paired_birth: set[int] = set()
        paired_death: set[int] = set()
        pairs: list[tuple[int, Fraction, Fraction]] = []
        for j in range(len(cols)):
            col = cols[j]
            while col:
                low = max(col.keys())
                if low in low_to_col:
                    prev_col = cols[low_to_col[low]]
                    factor = col[low] / prev_col[low]
                    for r, val in prev_col.items():
                        nv = col.get(r, Fraction(0)) - factor * val
                        if nv == 0:
                            col.pop(r, None)
                        else:
                            col[r] = nv
                else:
                    low_to_col[low] = j
                    paired_birth.add(low)
                    paired_death.add(j)
                    b_scale, b_simp = norm_filt[low]
                    d_scale, _ = norm_filt[j]
                    if d_scale > b_scale:
                        pairs.append((len(b_simp) - 1, b_scale, d_scale))
                    break

        essential = [
            (len(s) - 1, sc)
            for i, (sc, s) in enumerate(norm_filt)
            if i not in paired_birth and i not in paired_death
        ]
        return {
            "pairs": tuple(pairs),
            "essential": tuple(essential),
            "paired_count": len(paired_birth),
            "total_simplices": len(norm_filt),
            "conservation_exact": len(essential) + 2 * len(paired_birth) == len(norm_filt),
        }

    @staticmethod
    def _pauli_to_symp(s: str) -> list[int]:
        if not isinstance(s, str) or not s:
            raise ValueError("Pauli generator must be a non-empty string over {I, X, Y, Z}")
        n = len(s)
        xs = [0] * n
        zs = [0] * n
        for i, ch in enumerate(s):
            if ch == "X":
                xs[i] = 1
            elif ch == "Z":
                zs[i] = 1
            elif ch == "Y":
                xs[i] = 1
                zs[i] = 1
            elif ch != "I":
                raise ValueError(f"Unknown Pauli symbol {ch!r}")
        return xs + zs

    @staticmethod
    def _symp_inner_F2(u: Sequence[int], v: Sequence[int]) -> int:
        n = len(u) // 2
        s = 0
        for i in range(n):
            s ^= (u[i] & v[n + i]) ^ (u[n + i] & v[i])
        return s

    @staticmethod
    def _rref_F2(rows: Sequence[Sequence[int]]) -> tuple[list[list[int]], list[int]]:
        M = [list(r) for r in rows]
        if not M:
            return [], []
        m, n = len(M), len(M[0])
        pivs: list[int] = []
        r = 0
        for c in range(n):
            if r >= m:
                break
            piv = next((i for i in range(r, m) if M[i][c]), None)
            if piv is None:
                continue
            M[r], M[piv] = M[piv], M[r]
            for i in range(m):
                if i != r and M[i][c]:
                    M[i] = [M[i][j] ^ M[r][j] for j in range(n)]
            pivs.append(c)
            r += 1
        return M, pivs

    @staticmethod
    def audit_quantum_stabilizer(pauli_generators: Sequence[str]) -> dict[str, Any]:
        """Exact F_2 symplectic stabilizer audit: isotropy, k = n - r, weight-1 syndromes, S^perp/S."""
        if not pauli_generators:
            raise ValueError("At least one Pauli generator string is required")
        n = len(pauli_generators[0])
        if any(not isinstance(g, str) or len(g) != n for g in pauli_generators):
            raise ValueError("All Pauli generators must be strings of equal length")
        vecs = [HomologyStabilizerAndIdealEngine._pauli_to_symp(g) for g in pauli_generators]
        isotropic = all(
            HomologyStabilizerAndIdealEngine._symp_inner_F2(vecs[i], vecs[j]) == 0
            for i in range(len(vecs))
            for j in range(i + 1, len(vecs))
        )
        _, pivs = HomologyStabilizerAndIdealEngine._rref_F2(vecs)
        rank_S = len(pivs)
        k = n - rank_S

        syndromes: dict[str, tuple[int, ...]] = {}
        for q in range(n):
            for p_sym in ("X", "Y", "Z"):
                err = ["I"] * n
                err[q] = p_sym
                ev = HomologyStabilizerAndIdealEngine._pauli_to_symp("".join(err))
                syndromes[f"{p_sym}{q}"] = tuple(HomologyStabilizerAndIdealEngine._symp_inner_F2(g, ev) for g in vecs)

        H_omega = [v[n:] + v[:n] for v in vecs]
        rref_hw, piv_hw = HomologyStabilizerAndIdealEngine._rref_F2(H_omega)
        piv_set = set(piv_hw)
        centralizer_basis: list[list[int]] = []
        for fc in range(2 * n):
            if fc in piv_set:
                continue
            vec = [0] * (2 * n)
            vec[fc] = 1
            for ri, pc in enumerate(piv_hw):
                vec[pc] = rref_hw[ri][fc]
            centralizer_basis.append(vec)

        span = [v[:] for v in vecs]
        _, cur_pivs = HomologyStabilizerAndIdealEngine._rref_F2(span)
        logical_basis: list[list[int]] = []
        for v in centralizer_basis:
            trial = span + [v]
            _, new_pivs = HomologyStabilizerAndIdealEngine._rref_F2(trial)
            if len(new_pivs) > len(cur_pivs):
                logical_basis.append(v)
                span = trial
                cur_pivs = new_pivs

        logical_anticommute = (
            len(logical_basis) >= 2
            and HomologyStabilizerAndIdealEngine._symp_inner_F2(logical_basis[0], logical_basis[1]) == 1
        )
        return {
            "n": n,
            "rank_S": rank_S,
            "k": k,
            "isotropic": isotropic,
            "distinct_weight1_syndromes": len(set(syndromes.values())),
            "all_weight1_nonzero": all(any(b != 0 for b in syn) for syn in syndromes.values()),
            "logical_dim": len(logical_basis),
            "logical_basis": logical_basis,
            "logical_pair_anticommutes": logical_anticommute,
        }

    @staticmethod
    def graph_tutte_polynomial(num_vertices: int, edges: Sequence[tuple[int, int]]) -> dict[tuple[int, int], int]:
        """Exact bivariate Tutte polynomial T_G(x, y) in Z[x, y] via deletion-contraction."""
        _exact_int(num_vertices)
        norm_edges = tuple(sorted((min(_exact_int(u), _exact_int(v)), max(_exact_int(u), _exact_int(v))) for u, v in edges))
        memo: dict[tuple[tuple[int, int], ...], dict[tuple[int, int], int]] = {}

        def _padd(p: dict[tuple[int, int], int], q: dict[tuple[int, int], int]) -> dict[tuple[int, int], int]:
            out = dict(p)
            for key, val in q.items():
                nv = out.get(key, 0) + val
                if nv == 0:
                    out.pop(key, None)
                else:
                    out[key] = nv
            return out

        def _pmul(p: dict[tuple[int, int], int], dx: int, dy: int) -> dict[tuple[int, int], int]:
            return {(i + dx, j + dy): v for (i, j), v in p.items()}

        def _comps(elist: Sequence[tuple[int, int]], verts: set[int]) -> int:
            parent = {v: v for v in verts}
            def _find(a: int) -> int:
                while parent[a] != a:
                    parent[a] = parent[parent[a]]
                    a = parent[a]
                return a
            for u, v in elist:
                ru, rv = _find(u), _find(v)
                if ru != rv:
                    parent[ru] = rv
            return len({_find(v) for v in verts})

        def _solve(elist: tuple[tuple[int, int], ...]) -> dict[tuple[int, int], int]:
            if not elist:
                return {(0, 0): 1}
            if elist in memo:
                return memo[elist]
            loops = 0
            non_loops: list[tuple[int, int]] = []
            for u, v in elist:
                if u == v:
                    loops += 1
                else:
                    non_loops.append((u, v))
            if loops > 0:
                res = _pmul(_solve(tuple(non_loops)), 0, loops)
                memo[elist] = res
                return res
            e0 = non_loops[0]
            rest = tuple(non_loops[1:])
            verts: set[int] = set()
            for u, v in non_loops:
                verts.add(u)
                verts.add(v)
            if _comps(rest, verts) > _comps(non_loops, verts):
                res = _pmul(_solve(rest), 1, 0)
            else:
                u0, v0 = e0
                contracted = sorted(
                    (min(u0 if u == v0 else u, u0 if v == v0 else v),
                     max(u0 if u == v0 else u, u0 if v == v0 else v))
                    for u, v in rest
                )
                res = _padd(_solve(rest), _solve(tuple(contracted)))
            memo[elist] = res
            return res

        return _solve(norm_edges)

    @staticmethod
    def tropical_max_cycle_mean(
        adj_matrix: Sequence[Sequence[int | Fraction | None]],
    ) -> dict[str, Any]:
        """Exact Karp rational maximum cycle mean + potential slack certificate over Q."""
        n = len(adj_matrix)
        if n == 0 or any(len(row) != n for row in adj_matrix):
            raise ValueError("Adjacency matrix must be non-empty square")
        F: list[list[Fraction | None]] = [[None] * n for _ in range(n + 1)]
        for v in range(n):
            F[0][v] = Fraction(0)
        for k in range(1, n + 1):
            for v in range(n):
                best: Fraction | None = None
                for u in range(n):
                    w = adj_matrix[u][v]
                    if w is not None and F[k - 1][u] is not None:
                        cand = F[k - 1][u] + _Q(w)
                        if best is None or cand > best:
                            best = cand
                F[k][v] = best
        lam: Fraction | None = None
        for v in range(n):
            if F[n][v] is None:
                continue
            inner_min: Fraction | None = None
            for k in range(n):
                if F[k][v] is not None:
                    val = (F[n][v] - F[k][v]) / Fraction(n - k)
                    if inner_min is None or val < inner_min:
                        inner_min = val
            if inner_min is not None and (lam is None or inner_min > lam):
                lam = inner_min
        if lam is None:
            raise ValueError("Graph must contain at least one directed cycle")
        pot = [Fraction(0)] * n
        for _ in range(n):
            for u in range(n):
                for j in range(n):
                    w = adj_matrix[u][j]
                    if w is not None:
                        cand = pot[u] + (_Q(w) - lam)
                        if cand > pot[j]:
                            pot[j] = cand
        critical: list[tuple[int, int]] = []
        all_nonpos = True
        for u in range(n):
            for j in range(n):
                w = adj_matrix[u][j]
                if w is not None:
                    sl = (_Q(w) - lam) + pot[u] - pot[j]
                    if sl > 0:
                        all_nonpos = False
                    elif sl == 0:
                        critical.append((u, j))
        return {
            "lambda_max": lam,
            "potential": tuple(pot),
            "critical_edges": tuple(critical),
            "all_slacks_nonpositive": all_nonpos,
        }

    @staticmethod
    def _grevlex_key(exp: tuple[int, ...]) -> tuple[int, tuple[int, ...]]:
        return (sum(exp), tuple(-e for e in reversed(exp)))

    @staticmethod
    def mp_reduce_Q(
        f: Mapping[tuple[int, ...], int | Fraction],
        divisors: Sequence[Mapping[tuple[int, ...], int | Fraction]],
        key_fn: Callable[[tuple[int, ...]], Any] | None = None,
    ) -> dict[tuple[int, ...], Fraction]:
        """Exact multivariate polynomial division remainder modulo ordered divisors over Q."""
        if key_fn is None:
            key_fn = HomologyStabilizerAndIdealEngine._grevlex_key
        p = {tuple(_exact_int(x) for x in e): _Q(c) for e, c in f.items() if _Q(c) != 0}
        divs = [
            {tuple(_exact_int(x) for x in e): _Q(c) for e, c in g.items() if _Q(c) != 0}
            for g in divisors
        ]
        rem: dict[tuple[int, ...], Fraction] = {}
        while p:
            le = max(p.keys(), key=key_fn)
            lc = p[le]
            reduced = False
            for g in divs:
                if not g:
                    continue
                gle = max(g.keys(), key=key_fn)
                glc = g[gle]
                if all(a <= b for a, b in zip(gle, le)):
                    diff_e = tuple(b - a for a, b in zip(gle, le))
                    scale = lc / glc
                    for ge, gc in g.items():
                        te = tuple(a + b for a, b in zip(ge, diff_e))
                        nv = p.get(te, Fraction(0)) - gc * scale
                        if nv == 0:
                            p.pop(te, None)
                        else:
                            p[te] = nv
                    reduced = True
                    break
            if not reduced:
                nv = rem.get(le, Fraction(0)) + lc
                if nv == 0:
                    rem.pop(le, None)
                else:
                    rem[le] = nv
                p.pop(le)
        return rem

    @staticmethod
    def grobner_basis_Q(
        generators: Sequence[Mapping[tuple[int, ...], int | Fraction]],
        key_fn: Callable[[tuple[int, ...]], Any] | None = None,
    ) -> list[dict[tuple[int, ...], Fraction]]:
        """Exact Buchberger algorithm returning the unique reduced Grobner basis over Q."""
        if key_fn is None:
            key_fn = HomologyStabilizerAndIdealEngine._grevlex_key

        def _monic(poly: dict[tuple[int, ...], Fraction]) -> dict[tuple[int, ...], Fraction]:
            if not poly:
                return {}
            le = max(poly.keys(), key=key_fn)
            lc = poly[le]
            return {e: c / lc for e, c in poly.items()}

        def _s_poly(f: dict[tuple[int, ...], Fraction], g: dict[tuple[int, ...], Fraction]) -> dict[tuple[int, ...], Fraction]:
            fle = max(f.keys(), key=key_fn)
            gle = max(g.keys(), key=key_fn)
            flc, glc = f[fle], g[gle]
            L = tuple(max(a, b) for a, b in zip(fle, gle))
            d1 = tuple(L[k] - fle[k] for k in range(len(L)))
            d2 = tuple(L[k] - gle[k] for k in range(len(L)))
            out: dict[tuple[int, ...], Fraction] = {}
            for e, c in f.items():
                te = tuple(e[k] + d1[k] for k in range(len(L)))
                out[te] = out.get(te, Fraction(0)) + c / flc
            for e, c in g.items():
                te = tuple(e[k] + d2[k] for k in range(len(L)))
                nv = out.get(te, Fraction(0)) - c / glc
                if nv == 0:
                    out.pop(te, None)
                else:
                    out[te] = nv
            return {e: c for e, c in out.items() if c != 0}

        G: list[dict[tuple[int, ...], Fraction]] = []
        for g in generators:
            cl = {tuple(_exact_int(x) for x in e): _Q(c) for e, c in g.items() if _Q(c) != 0}
            if cl:
                G.append(_monic(cl))
        pairs = [(i, j) for i in range(len(G)) for j in range(i + 1, len(G))]
        while pairs:
            i, j = pairs.pop(0)
            s = _s_poly(G[i], G[j])
            r = HomologyStabilizerAndIdealEngine.mp_reduce_Q(s, G, key_fn)
            if r:
                idx = len(G)
                G.append(_monic(r))
                for k in range(idx):
                    pairs.append((k, idx))

        minimal: list[dict[tuple[int, ...], Fraction]] = []
        for i, g in enumerate(G):
            gle = max(g.keys(), key=key_fn)
            redundant = False
            for j, h in enumerate(G):
                if i == j:
                    continue
                hle = max(h.keys(), key=key_fn)
                if all(a <= b for a, b in zip(hle, gle)) and (hle != gle or j < i):
                    redundant = True
                    break
            if not redundant:
                minimal.append(g)

        reduced: list[dict[tuple[int, ...], Fraction]] = []
        for i, g in enumerate(minimal):
            others = [minimal[j] for j in range(len(minimal)) if j != i]
            reduced.append(_monic(HomologyStabilizerAndIdealEngine.mp_reduce_Q(g, others, key_fn)))
        reduced.sort(key=lambda p: key_fn(max(p.keys(), key=key_fn)))
        return reduced

    @staticmethod
    def _gram_schmidt_Q(basis: Sequence[Sequence[int | Fraction]]) -> tuple[list[list[Fraction]], list[list[Fraction]], list[Fraction]]:
        m, n = len(basis), len(basis[0])
        ortho: list[list[Fraction]] = []
        mu = [[Fraction(0)] * m for _ in range(m)]
        norm_sq: list[Fraction] = []
        for i in range(m):
            v = [_Q(x) for x in basis[i]]
            for j in range(i):
                if norm_sq[j] == 0:
                    raise ValueError("Lattice basis rows must be linearly independent")
                mu[i][j] = _dot_Q_exact(basis[i], ortho[j]) / norm_sq[j]
                v = [v[t] - mu[i][j] * ortho[j][t] for t in range(n)]
            ns = _dot_Q_exact(v, v)
            if ns == 0:
                raise ValueError("Lattice basis rows must be linearly independent")
            ortho.append(v)
            norm_sq.append(ns)
        return ortho, mu, norm_sq

    @staticmethod
    def lll_reduce_Z(
        basis: Sequence[Sequence[int]],
        delta: Fraction = Fraction(3, 4),
    ) -> dict[str, Any]:
        """Exact zero-float Q-LLL integer lattice reduction returning reduced basis and unimodular U."""
        if not basis or not basis[0]:
            raise ValueError("Lattice basis must be non-empty")
        m, n = len(basis), len(basis[0])
        if any(len(row) != n for row in basis):
            raise ValueError("Lattice basis must be rectangular")
        delta = _Q(delta)
        if not (Fraction(1, 4) < delta < Fraction(1)):
            raise ValueError("LLL delta must satisfy 1/4 < delta < 1")
        B_orig = [[_exact_int(x) for x in row] for row in basis]
        B = [row[:] for row in B_orig]
        U = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
        _, mu, norm_sq = HomologyStabilizerAndIdealEngine._gram_schmidt_Q(B)
        k = 1
        while k < m:
            for j in range(k - 1, -1, -1):
                if abs(mu[k][j]) > Fraction(1, 2):
                    q = _nearest_int_Q(mu[k][j])
                    if q != 0:
                        B[k] = [B[k][t] - q * B[j][t] for t in range(n)]
                        U[k] = [U[k][t] - q * U[j][t] for t in range(m)]
                        _, mu, norm_sq = HomologyStabilizerAndIdealEngine._gram_schmidt_Q(B)
            if norm_sq[k] >= (delta - mu[k][k - 1] * mu[k][k - 1]) * norm_sq[k - 1]:
                k += 1
            else:
                B[k], B[k - 1] = B[k - 1], B[k]
                U[k], U[k - 1] = U[k - 1], U[k]
                _, mu, norm_sq = HomologyStabilizerAndIdealEngine._gram_schmidt_Q(B)
                k = max(k - 1, 1)
        det_u = det_Q(U)
        size_ok = all(abs(mu[i][j]) <= Fraction(1, 2) for i in range(m) for j in range(i))
        lovasz_ok = all(
            norm_sq[idx] >= (delta - mu[idx][idx - 1] ** 2) * norm_sq[idx - 1]
            for idx in range(1, m)
        )
        reconstruct_ok = matmul_Q(U, B_orig) == [[Fraction(v) for v in row] for row in B]
        return {
            "reduced_basis": B,
            "U": U,
            "det_U": det_u,
            "unimodular": abs(det_u) == 1,
            "size_reduced": size_ok,
            "lovasz_satisfied": lovasz_ok,
            "reconstructs_exact": reconstruct_ok,
        }

    @staticmethod
    def hensel_lift_root(coeffs: Sequence[int], p: int, root_mod_p: int, target_power: int) -> int:
        """Exact p-adic quadratic Hensel lift of a simple root from Z/pZ to Z/p^target_power Z."""
        c = [_exact_int(x) for x in coeffs]
        p, root_mod_p, target_power = _exact_int(p), _exact_int(root_mod_p), _exact_int(target_power)
        if p < 2 or target_power < 1:
            raise ValueError("Require prime p >= 2 and target_power >= 1")
        dcoeffs = [k * c[k] for k in range(1, len(c))]

        def _eval_mod(poly: Sequence[int], x: int, mod: int) -> int:
            acc, pw = 0, 1
            for coef in poly:
                acc = (acc + coef * pw) % mod
                pw = (pw * x) % mod
            return acc

        if _eval_mod(c, root_mod_p, p) != 0:
            raise ValueError("Base value is not a root modulo p")
        if _eval_mod(dcoeffs, root_mod_p, p) % p == 0:
            raise ValueError("Singular Jacobian f'(r) == 0 (mod p): unique Hensel lift obstructed")
        r = root_mod_p % p
        k = 1
        while k < target_power:
            next_k = min(2 * k, target_power)
            mod = p ** next_k
            f_val = _eval_mod(c, r, mod)
            df_val = _eval_mod(dcoeffs, r, mod)
            r = (r - f_val * pow(df_val, -1, mod)) % mod
            k = next_k
        return r

    @staticmethod
    def max_flow_min_cut_Q(
        num_nodes: int,
        edges: Sequence[tuple[int, int, int | Fraction]],
        source: int,
        sink: int,
    ) -> dict[str, Any]:
        """Exact Edmonds-Karp max-flow & min-cut duality over Q."""
        num_nodes, source, sink = _exact_int(num_nodes), _exact_int(source), _exact_int(sink)
        if num_nodes < 2 or source == sink or not (0 <= source < num_nodes and 0 <= sink < num_nodes):
            raise ValueError("Invalid source/sink/num_nodes")
        cap: dict[tuple[int, int], Fraction] = {}
        adj: list[set[int]] = [set() for _ in range(num_nodes)]
        norm_edges: list[tuple[int, int, Fraction]] = []
        for u_r, v_r, c_r in edges:
            u, v, qc = _exact_int(u_r), _exact_int(v_r), _Q(c_r)
            if qc < 0:
                raise ValueError("Edge capacities must be non-negative")
            norm_edges.append((u, v, qc))
            cap[(u, v)] = cap.get((u, v), Fraction(0)) + qc
            cap.setdefault((v, u), Fraction(0))
            adj[u].add(v)
            adj[v].add(u)
        flow = {e: Fraction(0) for e in cap}
        total = Fraction(0)
        while True:
            parent: dict[int, int | None] = {source: None}
            q = deque([source])
            while q and sink not in parent:
                u = q.popleft()
                for v in sorted(adj[u]):
                    if v not in parent and cap[(u, v)] - flow[(u, v)] > 0:
                        parent[v] = u
                        q.append(v)
            if sink not in parent:
                break
            bottleneck: Fraction | None = None
            cur = sink
            while cur != source:
                p_node = parent[cur]
                assert p_node is not None
                rem = cap[(p_node, cur)] - flow[(p_node, cur)]
                if bottleneck is None or rem < bottleneck:
                    bottleneck = rem
                cur = p_node
            assert bottleneck is not None
            cur = sink
            while cur != source:
                p_node = parent[cur]
                assert p_node is not None
                flow[(p_node, cur)] += bottleneck
                flow[(cur, p_node)] -= bottleneck
                cur = p_node
            total += bottleneck

        cut_S = {source}
        q = deque([source])
        while q:
            u = q.popleft()
            for v in sorted(adj[u]):
                if v not in cut_S and cap[(u, v)] - flow[(u, v)] > 0:
                    cut_S.add(v)
                    q.append(v)
        cut_cap = sum((c for (u, v, c) in norm_edges if u in cut_S and v not in cut_S), Fraction(0))
        conserved = all(
            sum((flow.get((u, v), Fraction(0)) for u in range(num_nodes)), Fraction(0)) == 0
            for v in range(num_nodes) if v not in (source, sink)
        )
        saturated = all(
            flow[(u, v)] == c for (u, v, c) in norm_edges if u in cut_S and v not in cut_S
        )
        return {
            "max_flow": total,
            "min_cut_capacity": cut_cap,
            "min_cut_S": tuple(sorted(cut_S)),
            "strong_duality_exact": total == cut_cap,
            "interior_conservation_exact": conserved,
            "cut_saturated_exact": saturated,
        }

    @staticmethod
    def audit_character_table(
        class_sizes: Sequence[int],
        table: Sequence[Sequence[int | Fraction]],
    ) -> dict[str, Any]:
        """Exact rational row/column orthogonality & abelianization commutator deficit audit."""
        cs = [_exact_int(x) for x in class_sizes]
        k = len(cs)
        if k == 0 or len(table) != k or any(len(r) != k for r in table):
            raise ValueError("Character table must be square matching class_sizes")
        G_order = sum(cs)
        T = [[_Q(v) for v in row] for row in table]
        row_ok = all(
            sum(cs[c] * T[i][c] * T[j][c] for c in range(k)) / Fraction(G_order) == (1 if i == j else 0)
            for i in range(k) for j in range(k)
        )
        col_ok = all(
            sum(T[i][a] * T[i][b] for i in range(k)) == (Fraction(G_order, cs[a]) if a == b else Fraction(0))
            for a in range(k) for b in range(k)
        )
        dims = [row[0] for row in T]
        ab_order = sum((d * d for d in dims if d == 1), Fraction(0))
        comm_def = sum((d * d for d in dims if d > 1), Fraction(0))
        return {
            "order": G_order,
            "row_orthogonal": row_ok,
            "col_orthogonal": col_ok,
            "degree_sum_equals_order": (ab_order + comm_def) == G_order,
            "abelian_quotient_order": ab_order,
            "commutator_deficit": comm_def,
        }

    @staticmethod
    def rewrite_to_normal_form(word: str, rules: Sequence[tuple[str, str]], max_steps: int = 200) -> str:
        cur = str(word)
        for _ in range(max_steps):
            changed = False
            for lhs, rhs in rules:
                idx = cur.find(lhs)
                if idx != -1:
                    cur = cur[:idx] + rhs + cur[idx + len(lhs):]
                    changed = True
                    break
            if not changed:
                return cur
        raise RuntimeError("Rewriting did not terminate within max_steps")

    @staticmethod
    def audit_rewrite_confluence(rules: Sequence[tuple[str, str]]) -> dict[str, Any]:
        """Exact critical-pair overlap/inclusion enumeration & confluence audit."""
        pairs: list[tuple[str, str, str]] = []
        for i, (l1, r1) in enumerate(rules):
            for j, (l2, r2) in enumerate(rules):
                max_ov = min(len(l1), len(l2))
                for k in range(1, max_ov):
                    if l1[-k:] == l2[:k]:
                        pairs.append((l1 + l2[k:], r1 + l2[k:], l1[:-k] + r2))
                if i != j:
                    start = 0
                    while True:
                        pos = l1.find(l2, start)
                        if pos == -1:
                            break
                        pairs.append((l1, r1, l1[:pos] + r2 + l1[pos + len(l2):]))
                        start = pos + 1
        divergent: list[tuple[str, str, str]] = []
        for src, w1, w2 in pairs:
            nf1 = HomologyStabilizerAndIdealEngine.rewrite_to_normal_form(w1, rules)
            nf2 = HomologyStabilizerAndIdealEngine.rewrite_to_normal_form(w2, rules)
            if nf1 != nf2:
                divergent.append((src, nf1, nf2))
        return {
            "critical_pair_count": len(pairs),
            "confluent": len(divergent) == 0,
            "divergent_pairs": tuple(divergent),
        }


class SymbolicDiscoveryEngine:
    """Exact zero-float automated symbolic recurrence, algebraic relation & blind-fiber discovery."""

    @staticmethod
    def discover_minimal_recurrence_Q(
        seq: Sequence[int | Fraction],
        min_overdetermination: int = 1,
    ) -> dict[str, Any] | None:
        """Discover minimal exact rational linear recurrence with strict overdetermination & Hankel certificate."""
        s = [_Q(v) for v in seq]
        min_over = _exact_int(min_overdetermination)
        if min_over < 1:
            raise ValueError("min_overdetermination must be >= 1 to reject vacuous 2d-term interpolation")
        N = len(s)
        max_d = (N - min_over) // 2
        for d in range(1, max_d + 1):
            rows = [[s[i + d - j] for j in range(1, d + 1)] for i in range(N - d)]
            rhs = [s[i + d] for i in range(N - d)]
            sol = _solve_Q_opt(rows, rhs)
            if sol is not None and all(sum(sol[j] * s[n - 1 - j] for j in range(d)) == s[n] for n in range(d, N)):
                hankel_d = [[s[i + j] for j in range(d)] for i in range(d)]
                hankel_d1 = [[s[i + j] for j in range(d + 1)] for i in range(d + 1)]
                return {
                    "order": d,
                    "coeffs": tuple(sol),
                    "hankel_det": det_Q(hankel_d),
                    "next_hankel_det": det_Q(hankel_d1),
                    "overdetermined_eqs": N - 2 * d,
                }
        return None

    @staticmethod
    def discover_polynomial_relation_Q(
        points: Sequence[tuple[int | Fraction, int | Fraction]],
        max_total_degree: int = 3,
    ) -> dict[str, Any] | None:
        """Discover minimal-degree exact primitive bivariate polynomial P(x, y) = 0 over Q."""
        pts = [(_Q(x), _Q(y)) for x, y in points]
        max_deg = _exact_int(max_total_degree)
        if not pts or max_deg < 1:
            raise ValueError("Require non-empty points and max_total_degree >= 1")
        for deg in range(1, max_deg + 1):
            monomials = [(i, d - i) for d in range(deg + 1) for i in range(d + 1)]
            M = [[(x ** i) * (y ** j) for (i, j) in monomials] for (x, y) in pts]
            ns = nullspace_Q(M)
            if ns:
                vec = ns[0]
                lcm_den = 1
                for v in vec:
                    lcm_den = lcm_den * v.denominator // math.gcd(lcm_den, v.denominator)
                ints = [int(v * lcm_den) for v in vec]
                g = 0
                for val in ints:
                    g = math.gcd(g, abs(val))
                ints = [val // g for val in ints]
                poly = {monomials[k]: ints[k] for k in range(len(monomials)) if ints[k] != 0}
                return {"degree": deg, "poly": poly}
        return None

    @staticmethod
    def synthesize_blind_fiber_separator(
        rows: Sequence[Mapping[str, Any]],
        feature_cols: Sequence[str],
        target_col: str,
    ) -> dict[str, Any]:
        """Synthesize minimal exact derived coordinate collapsing ambiguous feature_cols -> target_col fibers."""
        if not rows:
            raise ValueError("Rows must be non-empty")

        def _blind_count(key_fn: Callable[[Mapping[str, Any]], Any]) -> int:
            fibers: dict[Any, set[Any]] = {}
            for row in rows:
                fibers.setdefault(key_fn(row), set()).add(_typed_key(row[target_col]))
            return sum(1 for vals in fibers.values() if len(vals) > 1)

        base_key = lambda r: tuple(_typed_key(r[c]) for c in feature_cols)
        initial_blind = _blind_count(base_key)
        if initial_blind == 0:
            return {"initial_blind": 0, "separator": None, "final_blind": 0}

        all_cols = [c for c in rows[0].keys() if c != target_col]
        candidates: list[tuple[str, Callable[[Mapping[str, Any]], Any]]] = []
        for c in all_cols:
            if c not in feature_cols:
                candidates.append((f"col({c})", lambda r, col=c: _typed_key(r[col])))
        for i in range(len(feature_cols)):
            for j in range(i + 1, len(feature_cols)):
                c1, c2 = feature_cols[i], feature_cols[j]
                if all(isinstance(r[c1], (int, Fraction)) and not isinstance(r[c1], bool) and isinstance(r[c2], (int, Fraction)) and not isinstance(r[c2], bool) for r in rows):
                    candidates.append((f"{c1}-{c2}", lambda r, a=c1, b=c2: _typed_key(r[a] - r[b])))
                    candidates.append((f"{c1}*{c2}", lambda r, a=c1, b=c2: _typed_key(r[a] * r[b])))
        for c in all_cols:
            if c not in feature_cols and all(isinstance(r[c], int) and not isinstance(r[c], bool) for r in rows):
                candidates.append((f"{c}%2", lambda r, col=c: r[col] % 2))
                candidates.append((f"{c}%3", lambda r, col=c: r[col] % 3))

        for name, fn in candidates:
            if _blind_count(lambda r, f=fn: base_key(r) + (f(r),)) == 0:
                return {"initial_blind": initial_blind, "separator": name, "final_blind": 0}
        return {"initial_blind": initial_blind, "separator": None, "final_blind": initial_blind}


class TopologyAndDifferentialGeometryEngine:
    """Exact Alexandroff finite topologies, simplicial cup product pairings & Gauss-Bonnet defects (MSC 53, 54, 55, 57)."""

    @staticmethod
    def alexandroff_finite_topology(
        elements: Sequence[Any],
        leq_pairs: Sequence[tuple[Any, Any]],
    ) -> dict[str, Any]:
        """Exact preorder topology check separating T0 posets from collapsed non-T0 preorders."""
        elems = list(elements)
        rel = set(leq_pairs)
        reflexive = all((x, x) in rel for x in elems)
        transitive = all(
            ((x, z) in rel)
            for x in elems
            for y in elems
            if (x, y) in rel
            for z in elems
            if (y, z) in rel
        )
        t0_antisymmetric = all(
            (x == y) for x, y in rel if (y, x) in rel
        )
        minimal_opens = {x: frozenset(y for y in elems if (x, y) in rel) for x in elems}
        distinct_open_count = len(set(minimal_opens.values()))
        return {
            "is_preorder": reflexive and transitive,
            "reflexive": reflexive,
            "transitive": transitive,
            "t0_separated": reflexive and transitive and t0_antisymmetric,
            "distinct_minimal_opens": distinct_open_count,
        }

    @staticmethod
    def simplicial_cup_product_pairing(
        vertices: Sequence[int],
        oriented_triangles: Sequence[tuple[int, int, int]],
        extra_edges: Sequence[tuple[int, int]] = (),
    ) -> dict[str, Any]:
        """Evaluate cup cochains on a signed sum of triangles. A cycle gives a pairing on H^1."""
        verts = sorted({_exact_int(v) for v in vertices})
        v_idx = {v: i for i, v in enumerate(verts)}
        edge_set: set[tuple[int, int]] = set()
        coefficients: Counter = Counter()
        for tri in oriented_triangles:
            if len(tri) != 3:
                raise ValueError("Each triangle needs 3 vertices")
            a, b, c = (_exact_int(x) for x in tri)
            if len({a, b, c}) != 3:
                raise ValueError(f"Degenerate triangle {tri!r}")
            inversions = (a > b) + (a > c) + (b > c)
            coefficients[tuple(sorted((a, b, c)))] += (-1) ** inversions
            for u, v in ((a, b), (a, c), (b, c)):
                edge_set.add((u, v) if u < v else (v, u))
        for u, v in extra_edges:
            eu, ev = _exact_int(u), _exact_int(v)
            if eu == ev:
                raise ValueError("Self-loop edge disallowed")
            edge_set.add((eu, ev) if eu < ev else (ev, eu))

        edges = sorted(edge_set)
        e_idx = {e: i for i, e in enumerate(edges)}
        d0 = [[0] * len(verts) for _ in range(len(edges))]
        for ei, (u, v) in enumerate(edges):
            d0[ei][v_idx[u]] = -1
            d0[ei][v_idx[v]] = 1

        # The complex includes each simplex once, whatever its chain coefficient.
        tris_sorted = list(coefficients)
        d1 = [[0] * len(edges) for _ in range(len(tris_sorted))]
        for fi, (a, b, c) in enumerate(tris_sorted):
            d1[fi][e_idx[(b, c)]] = 1
            d1[fi][e_idx[(a, c)]] = -1
            d1[fi][e_idx[(a, b)]] = 1

        r0 = len(rref_Q(d0)[1]) if d0 else 0
        r1 = len(rref_Q(d1)[1]) if d1 else 0
        betti_Q = (len(verts) - r0, (len(edges) - r1) - r0, len(tris_sorted) - r1)
        snf_del2 = smith_normal_form_Z([[d1[r][c] for r in range(len(tris_sorted))] for c in range(len(edges))])["invariant_factors"] if d1 else ()
        h1_torsion_Z = tuple(d for d in snf_del2 if d > 1)

        mat_h = [[Fraction(v) for v in row] for row in d1] + [
            [Fraction(d0[r][c]) for r in range(len(edges))] for c in range(len(verts))
        ]
        harm_basis = nullspace_Q(mat_h)

        def _eval_1c(c: Sequence[Fraction], u: int, v: int) -> Fraction:
            return c[e_idx[(u, v)]] if u < v else -c[e_idx[(v, u)]]

        def _cup(c1: Sequence[Fraction], c2: Sequence[Fraction]) -> Fraction:
            tot = Fraction(0)
            for (a, b, c), weight in coefficients.items():
                tot += weight * _eval_1c(c1, a, b) * _eval_1c(c2, b, c)
            return tot

        b1 = len(harm_basis)
        cup_matrix = [[_cup(harm_basis[i], harm_basis[j]) for j in range(b1)] for i in range(b1)]
        boundary = Counter()
        for (a, b, c), weight in coefficients.items():
            boundary[a, b] += weight
            boundary[b, c] += weight
            boundary[a, c] -= weight
        boundary_terms = [(a, b, weight) for (a, b), weight in sorted(boundary.items()) if weight]
        return {
            "betti_Q": betti_Q,
            "euler_characteristic": len(verts) - len(edges) + len(tris_sorted),
            "h1_torsion_Z": h1_torsion_Z,
            "chain_boundary": boundary_terms,
            "chain_evaluation": cup_matrix,
            "cup_matrix": None if boundary_terms else cup_matrix,
            "cup_det": None if boundary_terms else det_Q(cup_matrix),
        }

    @staticmethod
    def polar_christoffel_and_descartes_gauss_bonnet(
        r_val: int | Fraction,
        polyhedra: Sequence[dict[str, Any]],
    ) -> dict[str, Any]:
        """Exact Q polar Levi-Civita symbols & normalized Descartes total angular defect sum(kappa)/(2pi) == chi."""
        r = _Q(r_val)
        if r == 0:
            raise ValueError("Polar radius r must be nonzero")
        # In this chart the sole nonzero metric derivative is d_r g_{theta,theta}.
        derivative = {(0, 1, 1): 2 * r}
        inverse_diagonal = (Fraction(1), 1 / r**2)

        def symbols(second_sign, last_sign):
            return [[[inverse_diagonal[k] / 2 * (
                derivative.get((i, j, k), 0)
                + second_sign * derivative.get((j, i, k), 0)
                + last_sign * derivative.get((k, i, j), 0)
            ) for j in range(2)] for i in range(2)] for k in range(2)]

        def torsion_free(symbol):
            return all(matrix[0][1] == matrix[1][0] for matrix in symbol)

        def metric_component(symbol):
            # (nabla_theta g)_{r,theta} for g = diag(1, r^2).
            return -r**2 * symbol[1][1][0] - symbol[0][1][1]

        polar = symbols(1, -1)
        second_reversed = symbols(-1, -1)
        last_reversed = symbols(1, 1)

        poly_reports: list[dict[str, Any]] = []
        all_gb_exact = True
        for spec in polyhedra:
            V = _exact_int(spec["V"])
            E = _exact_int(spec["E"])
            F = _exact_int(spec["F"])
            # Each vertex entry is the sum of interior face angles around that vertex measured in turns (multiples of 2*pi)
            turns = [_Q(t) for t in spec["vertex_turns"]]
            if len(turns) != V:
                raise ValueError("len(vertex_turns) must equal V")
            total_defect = sum((Fraction(1) - t for t in turns), Fraction(0))
            chi = V - E + F
            if total_defect != chi:
                all_gb_exact = False
            poly_reports.append({
                "name": str(spec["name"]),
                "euler_chi": chi,
                "total_defect_in_2pi": total_defect,
                "gauss_bonnet_exact": total_defect == chi,
            })

        return {
            "gamma_r": polar[0],
            "gamma_theta": polar[1],
            "levi_civita_torsion_free": torsion_free(polar),
            "broken_sign_twin_breaks_symmetry": not torsion_free(second_reversed),
            "last_sign_torsion_free": torsion_free(last_reversed),
            "nabla_theta_g_r_theta": metric_component(polar),
            "last_sign_nabla_theta_g_r_theta": metric_component(last_reversed),
            "polyhedra": poly_reports,
            "all_descartes_gauss_bonnet_exact": all_gb_exact,
        }


class GaloisSheafLieAndNumberTheoryEngine:
    """Exact GF(8) Galois correspondence, Cech H^1, Lie Killing forms & Cartan/SL2(Z)/Z[sqrt(-5)]/Pell (MSC 11, 12, 14, 17, 22)."""

    @staticmethod
    def _gf8_mul(a: int, b: int) -> int:
        res = 0
        x, y = a, b
        for _ in range(3):
            if y & 1:
                res ^= x
            hi = x & 4
            x = (x << 1) & 7
            if hi:
                x ^= 3  # x^3 + x + 1 -> x + 1 == 0b011
            y >>= 1
        return res

    @classmethod
    def _gf8_pow(cls, a: int, e: int) -> int:
        out = 1
        base = a
        k = e
        while k > 0:
            if k & 1:
                out = cls._gf8_mul(out, base)
            base = cls._gf8_mul(base, base)
            k >>= 1
        return out

    @classmethod
    def f8_galois_frobenius_correspondence(cls) -> dict[str, Any]:
        """Verify Gal(F_8/F_2) = <Phi> of order 3, fixed prime field F_2 & exact Norm/Trace values."""
        frob = [cls._gf8_mul(a, a) for a in range(8)]
        fixed = tuple(a for a in range(8) if frob[a] == a)
        order3 = all(frob[frob[frob[a]]] == a for a in range(8))
        norms_nz = all(cls._gf8_pow(a, 7) == 1 for a in range(1, 8))
        traces_in_f2 = all((a ^ frob[a] ^ frob[frob[a]]) in (0, 1) for a in range(8))
        # Irreducible cubic roots in F_8: root a=2 (poly t) satisfies t^3 + t + 1 == 0
        root_orbit = (2, frob[2], frob[frob[2]])
        roots_vanish = all((cls._gf8_pow(r, 3) ^ r ^ 1) == 0 for r in root_orbit)
        return {
            "fixed_subfield": fixed,
            "frobenius_order_3": order3 and frob[2] != 2,
            "norms_nonzero_eq_1": norms_nz,
            "traces_in_f2": traces_in_f2,
            "cubic_splits_over_f8": len(set(root_orbit)) == 3 and roots_vanish,
        }

    @staticmethod
    def cech_h1_finite_cover(
        num_opens: int,
        modulus: int,
        cocycle_edges: Mapping[tuple[int, int], int],
        triple_overlaps: Sequence[tuple[int, int, int]] = (),
    ) -> dict[str, Any]:
        """Test Cech 1-cocycle Z^1 vs coboundary B^1 splitting over Z/mZ on a finite open cover."""
        n = _exact_int(num_opens)
        m = _exact_int(modulus)
        if n < 2 or m < 2:
            raise ValueError("num_opens and modulus must be >= 2")
        g: dict[tuple[int, int], int] = {}
        for (i, j), val in cocycle_edges.items():
            vi = _exact_int(val) % m
            g[(i, j)] = vi
            if (j, i) not in g:
                g[(j, i)] = (-vi) % m
        skew_ok = all((g[(i, j)] + g[(j, i)]) % m == 0 for (i, j) in g)
        # Triple overlap closure only on non-empty triple intersections U_i intersect U_j intersect U_k
        triple_ok = True
        for i, j, k in triple_overlaps:
            if (i, j) in g and (j, k) in g and (i, k) in g:
                if (g[(j, k)] - g[(i, k)] + g[(i, j)]) % m != 0:
                    triple_ok = False
        in_Z1 = skew_ok and triple_ok

        # Check existence of 0-cochain f with f[j] - f[i] == g[(i, j)] mod m
        is_B1 = True
        f_vals: dict[int, int] = {}
        for start in range(n):
            if start in f_vals:
                continue
            f_vals[start] = 0
            stack = [start]
            while stack:
                u = stack.pop()
                for (a, b), gab in g.items():
                    if a == u:
                        req = (f_vals[u] + gab) % m
                        if b not in f_vals:
                            f_vals[b] = req
                            stack.append(b)
                        elif f_vals[b] != req:
                            is_B1 = False
        return {
            "in_Z1": in_Z1,
            "is_coboundary_B1": in_Z1 and is_B1,
            "nontrivial_H1_class": in_Z1 and (not is_B1),
        }

    @staticmethod
    def lie_killing_cartan_and_sl2z() -> dict[str, Any]:
        """Exact Killing determinants for sl_2, so_3, heis_3, Jacobi test, Cartan determinants & SL_2(Z) identities."""
        def _killing(n: int, brackets: dict[tuple[int, int], dict[int, int]]) -> dict[str, Any]:
            ad = [[[Fraction(0)] * n for _ in range(n)] for _ in range(n)]
            for (i, j), terms in brackets.items():
                for k, c in terms.items():
                    ad[i][k][j] += Fraction(c)
                    ad[j][k][i] -= Fraction(c)

            def _br(x: list[Fraction], y: list[Fraction]) -> list[Fraction]:
                out = [Fraction(0)] * n
                for i in range(n):
                    if x[i] == 0:
                        continue
                    for j in range(n):
                        if y[j] == 0:
                            continue
                        for k in range(n):
                            out[k] += x[i] * y[j] * ad[i][k][j]
                return out

            jacobi = True
            basis = [[Fraction(1) if r == c else Fraction(0) for c in range(n)] for r in range(n)]
            for i in range(n):
                for j in range(n):
                    for k in range(n):
                        t1 = _br(basis[i], _br(basis[j], basis[k]))
                        t2 = _br(basis[j], _br(basis[k], basis[i]))
                        t3 = _br(basis[k], _br(basis[i], basis[j]))
                        if any(t1[r] + t2[r] + t3[r] != 0 for r in range(n)):
                            jacobi = False
            K = [
                [sum((ad[i][r][s] * ad[j][s][r] for r in range(n) for s in range(n)), Fraction(0)) for j in range(n)]
                for i in range(n)
            ]
            return {"jacobi": jacobi, "K": K, "det_K": det_Q(K)}

        sl2 = _killing(3, {(0, 1): {1: 2}, (0, 2): {2: -2}, (1, 2): {0: 1}})
        so3 = _killing(3, {(0, 1): {2: 1}, (1, 2): {0: 1}, (2, 0): {1: 1}})
        heis3 = _killing(3, {(0, 1): {2: 1}})
        bad_jac = _killing(3, {(0, 1): {1: 1}, (0, 2): {2: 2}, (1, 2): {0: 1}})  # -3 e0 != 0 fails Jacobi

        cartan_dets = {
            "A2": det_Q([[2, -1], [-1, 2]]),
            "B2": det_Q([[2, -2], [-1, 2]]),
            "G2": det_Q([[2, -3], [-1, 2]]),
        }
        S = [[Fraction(0), Fraction(-1)], [Fraction(1), Fraction(0)]]
        T = [[Fraction(1), Fraction(1)], [Fraction(0), Fraction(1)]]
        negI = [[Fraction(-1), Fraction(0)], [Fraction(0), Fraction(-1)]]
        ST = matmul_Q(S, T)
        S2 = matmul_Q(S, S)
        ST3 = matmul_Q(ST, matmul_Q(ST, ST))
        return {
            "sl2_jacobi": sl2["jacobi"],
            "sl2_det_K": sl2["det_K"],
            "so3_det_K": so3["det_K"],
            "heis3_det_K": heis3["det_K"],
            "broken_jacobi_detected": not bad_jac["jacobi"],
            "cartan_dets": cartan_dets,
            "sl2z_S2_eq_negI": S2 == negI and det_Q(S) == 1,
            "sl2z_ST3_eq_negI": ST3 == negI and det_Q(T) == 1,
        }

    @staticmethod
    def quadratic_non_ufd_and_pell(D: int = 7) -> dict[str, Any]:
        """Verify Z[sqrt(-5)] non-UFD obstruction vs prime-ideal norms & exact continued-fraction Pell solver."""
        d_pos = _exact_int(D)
        if d_pos < 2:
            raise ValueError("D must be >= 2")
        has_norm_2_or_3 = any(
            (a * a + 5 * b * b) in (2, 3) for a in range(-4, 5) for b in range(-2, 3)
        )
        # Check integral root test via integer sqrt
        a0 = math.isqrt(d_pos)
        if a0 * a0 == d_pos:
            raise ValueError("D must be nonsquare for Pell's equation")
        m, dd, a = 0, 1, a0
        p_prev, p_cur = 1, a0
        q_prev, q_cur = 0, 1
        while p_cur * p_cur - d_pos * q_cur * q_cur != 1:
            m = dd * a - m
            dd = (d_pos - m * m) // dd
            a = (a0 + m) // dd
            p_prev, p_cur = p_cur, a * p_cur + p_prev
            q_prev, q_cur = q_cur, a * q_cur + q_prev
        return {
            "z_sqrt_minus5_no_norm2_or_3": not has_norm_2_or_3,
            "factorization_6": 2 * 3 == (1 * 1 + 5 * 1 * 1) and (2 * 2) * (3 * 3) == (1 + 5) ** 2,
            "D": d_pos,
            "pell_fundamental": (p_cur, q_cur),
            "pell_exact": p_cur * p_cur - d_pos * q_cur * q_cur == 1,
        }

