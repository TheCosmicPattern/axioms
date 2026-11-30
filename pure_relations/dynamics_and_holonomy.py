"""Exact Markov analyzer, rational symplectic stepper, scale-transported holonomy, and stochastic metric systems."""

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


class ExactMarkovAnalyzer:
    """
    Exact rational transition-chain analyzer over Q (zero floats, zero sampling):
      - validates exact row-stochasticity (P_ij >= 0, sum_j P_ij == 1),
      - classifies transient vs closed recurrent classes via strictly iterative Tarjan SCC condensation,
      - computes exact absorbing hitting times, absorption probabilities & fundamental matrix N = (I - Q_tr)^(-1),
      - computes exact stationary distributions pi*P == pi & divergence-free cyclic currents J_ij = pi_i P_ij - pi_j P_ji.
    """

    def __init__(
        self,
        P: Sequence[Sequence[int | Fraction]] | None = None,
        *,
        _n: int | None = None,
        _out_edges: list[tuple[tuple[int, Fraction], ...]] | None = None,
    ) -> None:
        if _out_edges is not None:
            assert _n is not None and _n > 0
            self.n = _n
            self._out_edges = _out_edges
            self._P_dense: list[list[Fraction]] | None = None
            return
        if P is None:
            raise ValueError("Transition matrix P must be provided")
        n = len(P)
        if n == 0:
            raise ValueError("Transition matrix must be non-empty")
        zero = Fraction(0)
        mat: list[list[Fraction]] = []
        out_edges: list[tuple[tuple[int, Fraction], ...]] = []
        for i, raw_row in enumerate(P):
            if len(raw_row) != n:
                raise ValueError("Transition matrix must be square")
            row_q: list[Fraction] = []
            edges_i: list[tuple[int, Fraction]] = []
            row_sum = zero
            for j, v in enumerate(raw_row):
                q = zero if (type(v) is int and v == 0) else _Q(v)
                if q < 0:
                    raise ValueError(f"Negative transition probability in row {i}")
                row_q.append(q)
                if q > 0:
                    edges_i.append((j, q))
                    row_sum += q
            if row_sum != 1:
                raise ValueError(f"Row {i} does not sum to 1 (got {row_sum})")
            mat.append(row_q)
            out_edges.append(tuple(edges_i))
        self.n = n
        self._out_edges = out_edges
        self._P_dense = mat

    @property
    def P(self) -> list[list[Fraction]]:
        if self._P_dense is None:
            zero = Fraction(0)
            mat = [[zero] * self.n for _ in range(self.n)]
            for i, edges in enumerate(self._out_edges):
                for j, p in edges:
                    mat[i][j] = p
            self._P_dense = mat
        return self._P_dense

    @classmethod
    def from_sparse(
        cls,
        n: int,
        transitions: Mapping[int, Mapping[int, int | Fraction]] | Sequence[tuple[int, int, int | Fraction]],
    ) -> ExactMarkovAnalyzer:
        """Construct an ExactMarkovAnalyzer directly from sparse rational transitions in O(V + E)."""
        n_i = _exact_int(n)
        if n_i <= 0:
            raise ValueError("State count n must be positive")
        adj_map: list[dict[int, Fraction]] = [{} for _ in range(n_i)]
        if isinstance(transitions, Mapping):
            for u_raw, targets in transitions.items():
                u = _exact_int(u_raw)
                if u < 0 or u >= n_i:
                    raise ValueError(f"State index {u} out of range 0..{n_i - 1}")
                for v_raw, prob_raw in targets.items():
                    v = _exact_int(v_raw)
                    if v < 0 or v >= n_i:
                        raise ValueError(f"Target state {v} out of range 0..{n_i - 1}")
                    p = _Q(prob_raw)
                    if p < 0:
                        raise ValueError(f"Negative transition probability in row {u}")
                    if p > 0:
                        adj_map[u][v] = adj_map[u].get(v, Fraction(0)) + p
        else:
            for u_raw, v_raw, prob_raw in transitions:
                u, v = _exact_int(u_raw), _exact_int(v_raw)
                if u < 0 or u >= n_i or v < 0 or v >= n_i:
                    raise ValueError(f"Transition ({u}, {v}) out of range 0..{n_i - 1}")
                p = _Q(prob_raw)
                if p < 0:
                    raise ValueError(f"Negative transition probability in row {u}")
                if p > 0:
                    adj_map[u][v] = adj_map[u].get(v, Fraction(0)) + p
        out_edges: list[tuple[tuple[int, Fraction], ...]] = []
        for i in range(n_i):
            row_sum = sum(adj_map[i].values(), Fraction(0))
            if row_sum != 1:
                raise ValueError(f"Row {i} does not sum to 1 (got {row_sum})")
            out_edges.append(tuple(sorted(adj_map[i].items())))
        return cls(_n=n_i, _out_edges=out_edges)

    def _sccs(self) -> tuple[list[tuple[int, ...]], list[bool]]:
        """Strictly iterative Tarjan's strongly connected components (zero recursion; reverse topological order)."""
        n = self.n
        adj = [[j for j, _ in self._out_edges[i]] for i in range(n)]
        index = 0
        indices = [-1] * n
        lowlink = [0] * n
        on_stack = [False] * n
        tarjan_stack: list[int] = []
        sccs: list[tuple[int, ...]] = []

        for start in range(n):
            if indices[start] != -1:
                continue
            indices[start] = lowlink[start] = index
            index += 1
            tarjan_stack.append(start)
            on_stack[start] = True
            call_stack: list[tuple[int, int]] = [(start, 0)]
            while call_stack:
                v, ni = call_stack[-1]
                neighbors = adj[v]
                if ni < len(neighbors):
                    call_stack[-1] = (v, ni + 1)
                    w = neighbors[ni]
                    if indices[w] == -1:
                        indices[w] = lowlink[w] = index
                        index += 1
                        tarjan_stack.append(w)
                        on_stack[w] = True
                        call_stack.append((w, 0))
                    elif on_stack[w]:
                        if indices[w] < lowlink[v]:
                            lowlink[v] = indices[w]
                else:
                    call_stack.pop()
                    if call_stack:
                        parent = call_stack[-1][0]
                        if lowlink[v] < lowlink[parent]:
                            lowlink[parent] = lowlink[v]
                    if lowlink[v] == indices[v]:
                        comp: list[int] = []
                        while True:
                            w = tarjan_stack.pop()
                            on_stack[w] = False
                            comp.append(w)
                            if w == v:
                                break
                        sccs.append(tuple(sorted(comp)))

        closed_flags: list[bool] = []
        for comp in sccs:
            cset = set(comp)
            is_closed = all(j in cset for u in comp for j in adj[u])
            closed_flags.append(is_closed)
        return sccs, closed_flags

    def analyze(self, include_dense_matrices: bool | None = None) -> dict[str, Any]:
        dense = (self.n <= 128) if include_dense_matrices is None else bool(include_dense_matrices)
        sccs, closed_flags = self._sccs()
        closed_classes = tuple(c for c, fl in zip(sccs, closed_flags) if fl)
        transient_sccs = [c for c, fl in zip(sccs, closed_flags) if not fl]
        transient_states = tuple(sorted(u for c in transient_sccs for u in c))
        absorbing_states = tuple(c[0] for c in closed_classes if len(c) == 1)

        state_to_class: dict[int, int] = {}
        for c_idx, cls_states in enumerate(closed_classes):
            for st in cls_states:
                state_to_class[st] = c_idx
        rec_states = tuple(sorted(state_to_class.keys()))
        num_closed = len(closed_classes)

        # Exact absorbing hitting times & absorption probabilities via reverse-topological SCC back-substitution
        fund_data: dict[str, Any] | None = None
        if transient_states:
            zero = Fraction(0)
            one = Fraction(1)
            t_hit_map: dict[int, Fraction] = {}
            b_class_map: dict[int, tuple[Fraction, ...]] = {}
            b_rec_sparse: dict[int, dict[int, Fraction]] = {}
            for comp in transient_sccs:
                k_t = len(comp)
                if k_t == 1:
                    u = comp[0]
                    p_self = zero
                    rhs_t = one
                    rhs_cls = [zero] * num_closed
                    rhs_rec: dict[int, Fraction] = {}
                    for v, p in self._out_edges[u]:
                        if v == u:
                            p_self += p
                        elif v in t_hit_map:
                            rhs_t += p * t_hit_map[v]
                            vc = b_class_map[v]
                            for c_idx in range(num_closed):
                                if vc[c_idx] != 0:
                                    rhs_cls[c_idx] += p * vc[c_idx]
                            for r_st, r_p in b_rec_sparse[v].items():
                                rhs_rec[r_st] = rhs_rec.get(r_st, zero) + p * r_p
                        else:
                            c_idx = state_to_class[v]
                            rhs_cls[c_idx] += p
                            rhs_rec[v] = rhs_rec.get(v, zero) + p
                    denom = one - p_self
                    t_hit_map[u] = rhs_t / denom
                    b_class_map[u] = tuple(val / denom for val in rhs_cls)
                    b_rec_sparse[u] = {r_st: val / denom for r_st, val in rhs_rec.items() if val != 0}
                else:
                    pos = {u: idx for idx, u in enumerate(comp)}
                    if k_t > 16:
                        sp_rows: list[dict[int, Fraction]] = [{a: one} for a in range(k_t)]
                        sp_rhs: list[dict[Any, Fraction]] = [{("hit", 0): one} for _ in range(k_t)]
                        for a, u in enumerate(comp):
                            row_a = sp_rows[a]
                            rhs_a = sp_rhs[a]
                            for v, p in self._out_edges[u]:
                                if v in pos:
                                    b_i = pos[v]
                                    nv = row_a.get(b_i, zero) - p
                                    if nv == 0:
                                        row_a.pop(b_i, None)
                                    else:
                                        row_a[b_i] = nv
                                elif v in t_hit_map:
                                    rhs_a[("hit", 0)] = rhs_a.get(("hit", 0), zero) + p * t_hit_map[v]
                                    vc = b_class_map[v]
                                    for c_idx in range(num_closed):
                                        if vc[c_idx] != 0:
                                            ck = ("cls", c_idx)
                                            rhs_a[ck] = rhs_a.get(ck, zero) + p * vc[c_idx]
                                    for r_st, r_p in b_rec_sparse[v].items():
                                        rk = ("rec", r_st)
                                        rhs_a[rk] = rhs_a.get(rk, zero) + p * r_p
                                else:
                                    c_idx = state_to_class[v]
                                    ck = ("cls", c_idx)
                                    rk = ("rec", v)
                                    rhs_a[ck] = rhs_a.get(ck, zero) + p
                                    rhs_a[rk] = rhs_a.get(rk, zero) + p
                        sp_sol = _sparse_solve_multi_Q(k_t, sp_rows, sp_rhs)
                        for a, u in enumerate(comp):
                            sa = sp_sol[a]
                            t_hit_map[u] = sa.get(("hit", 0), zero)
                            b_class_map[u] = tuple(sa.get(("cls", c_idx), zero) for c_idx in range(num_closed))
                            b_rec_sparse[u] = {
                                k_tag[1]: val for k_tag, val in sa.items() if k_tag[0] == "rec" and val != 0
                            }
                    else:
                        ImQ_c = [[one if a == b else zero for b in range(k_t)] for a in range(k_t)]
                        rhs_t_vec = [one] * k_t
                        rhs_cls_mat = [[zero] * num_closed for _ in range(k_t)]
                        rhs_rec_maps: list[dict[int, Fraction]] = [{} for _ in range(k_t)]
                        for a, u in enumerate(comp):
                            for v, p in self._out_edges[u]:
                                if v in pos:
                                    ImQ_c[a][pos[v]] -= p
                                elif v in t_hit_map:
                                    rhs_t_vec[a] += p * t_hit_map[v]
                                    vc = b_class_map[v]
                                    for c_idx in range(num_closed):
                                        if vc[c_idx] != 0:
                                            rhs_cls_mat[a][c_idx] += p * vc[c_idx]
                                    for r_st, r_p in b_rec_sparse[v].items():
                                        rhs_rec_maps[a][r_st] = rhs_rec_maps[a].get(r_st, zero) + p * r_p
                                else:
                                    c_idx = state_to_class[v]
                                    rhs_cls_mat[a][c_idx] += p
                                    rhs_rec_maps[a][v] = rhs_rec_maps[a].get(v, zero) + p
                        N_c = inv_Q(ImQ_c)
                        active_recs = sorted({r_st for mp in rhs_rec_maps for r_st in mp})
                        for a, u in enumerate(comp):
                            t_hit_map[u] = sum((N_c[a][b] * rhs_t_vec[b] for b in range(k_t)), zero)
                            b_class_map[u] = tuple(
                                sum((N_c[a][b] * rhs_cls_mat[b][c_idx] for b in range(k_t)), zero)
                                for c_idx in range(num_closed)
                            )
                            rmap_u: dict[int, Fraction] = {}
                            for r_st in active_recs:
                                val = sum((N_c[a][b] * rhs_rec_maps[b].get(r_st, zero) for b in range(k_t)), zero)
                                if val != 0:
                                    rmap_u[r_st] = val
                            b_rec_sparse[u] = rmap_u

            t_hit = tuple(t_hit_map[u] for u in transient_states)
            class_abs_probs = tuple(b_class_map[u] for u in transient_states)
            n_fund_dense: tuple[tuple[Fraction, ...], ...] | None = None
            b_abs_dense: tuple[tuple[Fraction, ...], ...] | None = None
            if dense:
                t_len = len(transient_states)
                t_pos = {u: idx for idx, u in enumerate(transient_states)}
                ImQ = [[one if a == b else zero for b in range(t_len)] for a in range(t_len)]
                for a, u in enumerate(transient_states):
                    for v, p in self._out_edges[u]:
                        if v in t_pos:
                            ImQ[a][t_pos[v]] -= p
                N_fund = inv_Q(ImQ)
                n_fund_dense = tuple(tuple(row) for row in N_fund)
                b_abs_dense = tuple(
                    tuple(b_rec_sparse[u].get(r, zero) for r in rec_states)
                    for u in transient_states
                )
            fund_data = {
                "transient_states": transient_states,
                "recurrent_states": rec_states,
                "fundamental_N": n_fund_dense,
                "hitting_times": t_hit,
                "absorption_probabilities": b_abs_dense,
                "class_absorption_probabilities": class_abs_probs,
                "absorption_probabilities_sparse": {u: dict(b_rec_sparse[u]) for u in transient_states},
            }

        # Stationary distribution & exact cyclic current for EVERY closed recurrent class
        class_analyses: list[dict[str, Any]] = []
        for cls_states in closed_classes:
            k_c = len(cls_states)
            c_pos = {st: idx for idx, st in enumerate(cls_states)}
            if all(len(self._out_edges[st]) == 1 for st in cls_states):
                # Pure directed cycle of length k_c: unique exact uniform stationary distribution
                pi_c = tuple(Fraction(1, k_c) for _ in range(k_c))
                in_deg = [0] * k_c
                for st in cls_states:
                    nxt, prob = self._out_edges[st][0]
                    assert prob == 1 and nxt in c_pos
                    in_deg[c_pos[nxt]] += 1
                assert all(d == 1 for d in in_deg)
            elif k_c > 16:
                # Exact sparse-pivot stationary solve on irreducible closed class: fix pi_{k_c-1} = 1, solve (k_c-1)x(k_c-1)
                zero = Fraction(0)
                m_c = k_c - 1
                sp_rows_c: list[dict[int, Fraction]] = [{a: Fraction(-1)} for a in range(m_c)]
                sp_rhs_c: list[dict[int, Fraction]] = [{} for _ in range(m_c)]
                for b, st in enumerate(cls_states):
                    for nxt, prob in self._out_edges[st]:
                        a = c_pos[nxt]
                        if a == m_c:
                            continue
                        if b == m_c:
                            sp_rhs_c[a][0] = sp_rhs_c[a].get(0, zero) - prob
                        else:
                            nv = sp_rows_c[a].get(b, zero) + prob
                            if nv == 0:
                                sp_rows_c[a].pop(b, None)
                            else:
                                sp_rows_c[a][b] = nv
                sp_sol_c = _sparse_solve_multi_Q(m_c, sp_rows_c, sp_rhs_c)
                vec_c = [sp_sol_c[a].get(0, zero) for a in range(m_c)] + [Fraction(1)]
                tot_c = sum(vec_c, zero)
                pi_c = tuple(v / tot_c for v in vec_c)
            else:
                zero = Fraction(0)
                PTc_minus_I = [[zero] * k_c for _ in range(k_c)]
                for a in range(k_c):
                    PTc_minus_I[a][a] = Fraction(-1)
                for b, st in enumerate(cls_states):
                    for nxt, prob in self._out_edges[st]:
                        PTc_minus_I[c_pos[nxt]][b] += prob
                ns_c = nullspace_Q(PTc_minus_I)
                vec_c = ns_c[0]
                tot_c = sum(vec_c)
                pi_c = tuple(v / tot_c for v in vec_c)

            pi_full = [Fraction(0)] * self.n
            for idx_c, st in enumerate(cls_states):
                pi_full[st] = pi_c[idx_c]

            # Exact sparse current J_uv = pi_u * P_uv - pi_v * P_vu over class edges
            edge_map_c: dict[tuple[int, int], Fraction] = {}
            pair_set: set[tuple[int, int]] = set()
            for a, u in enumerate(cls_states):
                for v, prob in self._out_edges[u]:
                    b = c_pos[v]
                    edge_map_c[(a, b)] = prob
                    pair_set.add((a, b))
                    pair_set.add((b, a))
            J_c_sparse: dict[tuple[int, int], Fraction] = {}
            div_acc = [Fraction(0)] * k_c
            zero = Fraction(0)
            for a, b in pair_set:
                val = pi_c[a] * edge_map_c.get((a, b), zero) - pi_c[b] * edge_map_c.get((b, a), zero)
                if val != 0:
                    J_c_sparse[(cls_states[a], cls_states[b])] = val
                    div_acc[a] += val
            rev_c = len(J_c_sparse) == 0
            div_c = all(v == 0 for v in div_acc) and all(
                J_c_sparse.get((v, u), zero) == -val for (u, v), val in J_c_sparse.items()
            )
            J_c_dense: tuple[tuple[Fraction, ...], ...] | None = None
            if dense:
                J_mat = [[zero] * k_c for _ in range(k_c)]
                for (u, v), val in J_c_sparse.items():
                    J_mat[c_pos[u]][c_pos[v]] = val
                J_c_dense = tuple(tuple(row) for row in J_mat)
            class_analyses.append({
                "states": cls_states,
                "stationary": pi_c,
                "stationary_full": tuple(pi_full),
                "current_J": J_c_dense,
                "current_J_sparse": J_c_sparse,
                "detailed_balance_reversible": rev_c,
                "current_divergence_free_and_skew": div_c,
            })

        # Full-space stationary distribution & current directly from closed recurrent classes (no O(n^3) dense solve!)
        stationary_dim = len(closed_classes)
        stationary: tuple[Fraction, ...] | None = None
        current_J: tuple[tuple[Fraction, ...], ...] | None = None
        current_J_sparse: dict[tuple[int, int], Fraction] | None = None
        reversible: bool | None = None
        div_free_ok: bool | None = None
        if stationary_dim == 1:
            ca0 = class_analyses[0]
            stationary = ca0["stationary_full"]
            current_J_sparse = dict(ca0["current_J_sparse"])
            reversible = ca0["detailed_balance_reversible"]
            div_free_ok = ca0["current_divergence_free_and_skew"]
            if dense:
                zero = Fraction(0)
                J_full = [[zero] * self.n for _ in range(self.n)]
                for (u, v), val in current_J_sparse.items():
                    J_full[u][v] = val
                current_J = tuple(tuple(row) for row in J_full)
        return {
            "closed_classes": closed_classes,
            "closed_class_analyses": tuple(class_analyses),
            "all_closed_classes_reversible": all(c["detailed_balance_reversible"] for c in class_analyses),
            "absorbing_states": absorbing_states,
            "transient_states": transient_states,
            "absorbing_analysis": fund_data,
            "stationary_dim": stationary_dim,
            "stationary": stationary,
            "current_J": current_J,
            "current_J_sparse": current_J_sparse,
            "detailed_balance_reversible": reversible,
            "current_divergence_free_and_skew": div_free_ok,
        }


class RationalSymplecticStepper:
    """
    Exact 2d x 2d rational symplectic transport verifier and invariant-form discoverer:
      - verifies M^T * Omega * M == Omega and det(M) == 1 over Q,
      - steps phase states (q, p) with zero secular floating-point drift,
      - automatically discovers all conserved quadratic forms Q = Q^T solving M^T * Q * M == Q via nullspace_Q.
    """

    def __init__(self, M: Sequence[Sequence[int | Fraction]]) -> None:
        m = len(M)
        if m == 0 or m % 2 != 0:
            raise ValueError("Phase-space step matrix must have even positive dimension 2d")
        mat = [[_Q(v) for v in row] for row in M]
        if any(len(row) != m for row in mat):
            raise ValueError("Step matrix must be square")
        self.dim = m
        self.d = m // 2
        self.M = mat
        self.Omega = [
            [
                Fraction(1) if (i < self.d and j == i + self.d)
                else (Fraction(-1) if (i >= self.d and j == i - self.d) else Fraction(0))
                for j in range(m)
            ]
            for i in range(m)
        ]
        MT = [[mat[j][i] for j in range(m)] for i in range(m)]
        pullback = matmul_Q(matmul_Q(MT, self.Omega), mat)
        self.symplectic_defect = tuple(
            tuple(pullback[i][j] - self.Omega[i][j] for j in range(m)) for i in range(m)
        )
        self.is_symplectic = all(v == 0 for row in self.symplectic_defect for v in row)
        self.determinant = det_Q(mat)

    def step(self, state: Sequence[int | Fraction], n_steps: int = 1) -> tuple[Fraction, ...]:
        v = [_Q(x) for x in state]
        if len(v) != self.dim:
            raise ValueError("State dimension mismatch")
        steps = _exact_int(n_steps)
        if steps == 0:
            return tuple(v)
        if steps > 0:
            op = self.M
            cnt = steps
        else:
            if self.determinant == 0:
                raise ValueError("Cannot step backward with singular matrix (det == 0)")
            op = inv_Q(self.M)
            cnt = -steps
        for _ in range(cnt):
            v = [sum(op[i][j] * v[j] for j in range(self.dim)) for i in range(self.dim)]
        return tuple(v)

    def conserved_quadratic_forms(self) -> tuple[tuple[tuple[Fraction, ...], ...], ...]:
        """Solve M^T * Q * M - Q == 0 for all symmetric matrices Q = Q^T over Q."""
        m = self.dim
        pairs = [(i, j) for i in range(m) for j in range(i, m)]
        num_vars = len(pairs)
        rows: list[list[Fraction]] = []
        for a in range(m):
            for b in range(a, m):
                eq = [Fraction(0)] * num_vars
                for idx, (i, j) in enumerate(pairs):
                    # Coefficient of Q_{ij} in (M^T Q M)_{ab} - Q_{ab}
                    if i == j:
                        coeff = self.M[i][a] * self.M[i][b] - (Fraction(1) if (a == i and b == i) else Fraction(0))
                    else:
                        coeff = (
                            self.M[i][a] * self.M[j][b] + self.M[j][a] * self.M[i][b]
                            - (Fraction(1) if (a == i and b == j) else Fraction(0))
                        )
                    eq[idx] = coeff
                rows.append(eq)
        ns = nullspace_Q(rows)
        forms: list[tuple[tuple[Fraction, ...], ...]] = []
        for vec in ns:
            Q_mat = [[Fraction(0)] * m for _ in range(m)]
            for idx, (i, j) in enumerate(pairs):
                Q_mat[i][j] = vec[idx]
                Q_mat[j][i] = vec[idx]
            forms.append(tuple(tuple(r) for r in Q_mat))
        return tuple(forms)

    @staticmethod
    def eval_quadratic(Q_mat: Sequence[Sequence[int | Fraction]], state: Sequence[int | Fraction]) -> Fraction:
        v = [_Q(x) for x in state]
        m = len(v)
        Qm = [[_Q(val) for val in row] for row in Q_mat]
        if len(Qm) != m or any(len(row) != m for row in Qm):
            raise ValueError("Quadratic form matrix Q_mat must be m x m matching state dimension")
        return sum((v[i] * Qm[i][j] * v[j] for i in range(m) for j in range(m)), Fraction(0))


class RefinementHolonomy:
    """
    Face XI & XII (`10+`) Global Closure, Refinement-Compatible Holonomy, Coercivity,
    Extension Cohomology & Exact Algebraic Separation Engine (strictly exact Z/Q, zero floats).
    """

    @staticmethod
    def renormalized_limit_cocycle(
        N_seq: Sequence[int | Fraction],
        J_seq: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """
        Denominator-free scale-transported balance cocycle for finite-scale pairs (N_m, J_m):
          rho_m = J_{m+1} / J_m,  delta_m = N_{m+1} - rho_m * N_m,  Lambda_m = J_0 / J_m.
        Verifies exact telescoping without dividing by J_M -> 0 and separates scale escape
        from monotone coercive persistence (prod rho_k >= 1 - sum(1 - rho_k) > 0).
        """
        Ns = [_Q(x) for x in N_seq]
        Js = [_Q(x) for x in J_seq]
        if len(Ns) != len(Js) or len(Ns) < 2:
            raise ValueError("N_seq and J_seq must have equal length >= 2")
        if any(j == 0 for j in Js):
            raise ValueError("Boundary currents J_m must be nonzero at every finite stage")
        M = len(Ns) - 1
        ratios_T = tuple(Ns[m] / Js[m] for m in range(M + 1))
        rhos = tuple(Js[m + 1] / Js[m] for m in range(M))
        deltas = tuple(Ns[m + 1] - rhos[m] * Ns[m] for m in range(M))
        lambdas = tuple(Js[0] / Js[m] for m in range(M + 1))
        # Exact denominator-free reconstruction of N_M
        prod_all = reduce(lambda a, b: a * b, rhos, Fraction(1))
        drift_acc = Fraction(0)
        for m in range(M):
            tail_prod = reduce(lambda a, b: a * b, rhos[m + 1 :], Fraction(1))
            drift_acc += tail_prod * deltas[m]
        N_M_recon = prod_all * Ns[0] + drift_acc
        # Compensated gauge reconstruction Lambda_M * N_M == N_0 + sum Lambda_{m+1} * delta_m
        comp_lhs = lambdas[M] * Ns[M]
        comp_rhs = Ns[0] + sum(lambdas[m + 1] * deltas[m] for m in range(M))
        # Bound-free coercive lower wall when all rho_k in (0, 1]
        alphas = [max(Fraction(0), Fraction(1) - r) for r in rhos]
        sum_alpha = sum(alphas)
        coercive_floor = Fraction(1) - sum_alpha
        all_pos_rho = all(r > 0 for r in rhos)
        coercive_cert = all_pos_rho and (coercive_floor > 0) and (prod_all >= coercive_floor)
        scale_escape_flag = all(0 < r < 1 for r in rhos) and (sum_alpha >= 1)
        regime = (
            "COERCIVE_PERSISTENCE" if coercive_cert
            else ("VANISHING_SCALE_ESCAPE" if scale_escape_flag else "MIXED_OR_UNDETERMINED_SCALE")
        )
        return {
            "ratios_T": ratios_T,
            "scale_ratios_rho": rhos,
            "cocycle_defects_delta": deltas,
            "compensated_gauge_Lambda": lambdas,
            "total_scale_product": prod_all,
            "denominator_free_telescope_exact": N_M_recon == Ns[M],
            "compensated_gauge_telescope_exact": comp_lhs == comp_rhs,
            "coercive_floor": coercive_floor,
            "coercive_persistence_certified": coercive_cert,
            "regime": regime,
        }

    @staticmethod
    def circuit_cone_coercivity(
        scores: Sequence[int | Fraction],
        c_vec: Sequence[int | Fraction],
        f_vals: Sequence[int | Fraction] | None = None,
        refine_score: int | Fraction | None = None,
    ) -> dict[str, Any]:
        """
        Solves the overlapping 3-term circuit sign-mixing barrier via exact biorthogonal
        cumulative-moment ramp duality:
            lambda_{k-1} = sum_{i=0}^{k-1} (s_k - s_i) c_i / ((s_k - s_{k-1})(s_{k+1} - s_k)).
        Verifies exact divided-difference pairing <f, c> == sum lambda_j Delta_j f[s_j,s_{j+1},s_{j+2}],
        classifies PURE_CONE_COERCIVE vs MIXED_SIGN_OVERLAP, tests convex refinement stability if
        `refine_score` is given, and finds a separating higher-degree monomial s^d (d <= r + 2)
        whenever lambda mixes signs.
        """
        s = [_Q(v) for v in scores]
        c = [_Q(v) for v in c_vec]
        n = len(s)
        if n < 3 or len(c) != n:
            raise ValueError("scores and c_vec must have equal length >= 3")
        if any(s[i + 1] <= s[i] for i in range(n - 1)):
            raise ValueError("scores must be strictly increasing")
        m0 = sum(c)
        m1 = sum(s[i] * c[i] for i in range(n))
        two_moment_zero = (m0 == 0) and (m1 == 0)
        if not two_moment_zero:
            return {"two_moment_zero": False, "mass": m0, "first_moment": m1}
        m = n - 1
        # Exact closed-form cumulative-moment ramp weights
        cum_moments: list[Fraction] = []
        lambdas: list[Fraction] = []
        for k in range(1, m):
            mk = sum((s[k] - s[i]) * c[i] for i in range(k))
            cum_moments.append(mk)
            lambdas.append(mk / ((s[k] - s[k - 1]) * (s[k + 1] - s[k])))
        # Primitive 3-term circuits w^(j)
        def prim_w(j: int) -> list[Fraction]:
            w = [Fraction(0)] * n
            w[j] = s[j + 2] - s[j + 1]
            w[j + 1] = -(s[j + 2] - s[j])
            w[j + 2] = s[j + 1] - s[j]
            return w
        recon = [Fraction(0)] * n
        c_pos = [Fraction(0)] * n
        c_neg = [Fraction(0)] * n
        for j in range(m - 1):
            wj = prim_w(j)
            lj = lambdas[j]
            for i in range(n):
                recon[i] += lj * wj[i]
                if lj > 0:
                    c_pos[i] += lj * wj[i]
                elif lj < 0:
                    c_neg[i] += (-lj) * wj[i]
        recon_ok = recon == c
        nz_signs = [1 if lj > 0 else -1 for lj in lambdas if lj != 0]
        sign_changes = sum(1 for i in range(len(nz_signs) - 1) if nz_signs[i] != nz_signs[i + 1])
        pure_cone = (len(nz_signs) > 0) and (sign_changes == 0)
        # Divided-difference pairing on f_vals (default f(s) = s^2)
        fv = [_Q(x) for x in f_vals] if f_vals is not None else [x * x for x in s]
        if len(fv) != n:
            raise ValueError("f_vals length must match scores")
        dd_sum = Fraction(0)
        for j in range(m - 1):
            d1_a = (fv[j + 1] - fv[j]) / (s[j + 1] - s[j])
            d1_b = (fv[j + 2] - fv[j + 1]) / (s[j + 2] - s[j + 1])
            dd2 = (d1_b - d1_a) / (s[j + 2] - s[j])
            delta_j = (s[j + 2] - s[j + 1]) * (s[j + 2] - s[j]) * (s[j + 1] - s[j])
            dd_sum += lambdas[j] * delta_j * dd2
        fc = sum(fv[i] * c[i] for i in range(n))
        fc_pos = sum(fv[i] * c_pos[i] for i in range(n))
        fc_neg = sum(fv[i] * c_neg[i] for i in range(n))
        denom_mix = abs(fc_pos) + abs(fc_neg)
        eta_mix = (abs(fc) / denom_mix) if denom_mix != 0 else Fraction(0)
        # Higher-moment monomial separation (guaranteed within degree <= sign_changes + 2 for nonzero c)
        sep_deg: int | None = None
        sep_val: Fraction | None = None
        if any(x != 0 for x in c):
            for deg in range(2, sign_changes + 3):
                val = sum((s[i] ** deg) * c[i] for i in range(n))
                if val != 0:
                    sep_deg = deg
                    sep_val = val
                    break
        # Optional convex refinement stability check (inserting refine_score with 0 cell weight)
        refinement_preserves_cone: bool | None = None
        if refine_score is not None:
            rs = _Q(refine_score)
            if rs in s or rs <= s[0] or rs >= s[-1]:
                raise ValueError("refine_score must lie strictly inside (s_0, s_m) and not equal an existing score")
            ins = 0
            while ins < n and s[ins] < rs:
                ins += 1
            s_ref = s[:ins] + [rs] + s[ins:]
            c_ref = c[:ins] + [Fraction(0)] + c[ins:]
            sub = RefinementHolonomy.circuit_cone_coercivity(s_ref, c_ref)
            refinement_preserves_cone = (sub["regime"] == "PURE_CONE_COERCIVE") if pure_cone else None
        return {
            "two_moment_zero": True,
            "cumulative_moments": tuple(cum_moments),
            "circuit_weights_lambda": tuple(lambdas),
            "reconstruction_exact": recon_ok,
            "sign_changes": sign_changes,
            "regime": "ZERO_VECTOR" if not nz_signs else ("PURE_CONE_COERCIVE" if pure_cone else "MIXED_SIGN_OVERLAP"),
            "pairing_value": fc,
            "divided_difference_identity_exact": dd_sum == fc,
            "mixing_cancellation_ratio": eta_mix,
            "separating_monomial_degree": sep_deg,
            "separating_monomial_value": sep_val,
            "refinement_preserves_cone": refinement_preserves_cone,
        }

    @staticmethod
    def inverse_limit_ml_audit(bonding_matrices: Sequence[Sequence[Sequence[int]]]) -> dict[str, Any]:
        """
        Multi-stage kernel-image stabilization audit (Mittag-Leffler criterion) for a tower
        of integer linear bonding maps pi_n : K_{n+1} -> K_n (square d x d integer matrices):
        tracks the nested subgroup indices det_sat(pi_n * ... * pi_{m-1}) and ranks at EVERY
        stage n = 0 .. L - 2 (not only stage 0, catching hidden higher-stage lim^1 obstructions).
        Stabilizing images across all audited stages certifies ML_STABILIZED_LIM1_ZERO, while
        any stage with strictly growing lattice index detects NON_STABILIZING_LIM1_OBSTRUCTION.
        """
        if not bonding_matrices:
            raise ValueError("bonding_matrices must be non-empty")
        mats = [[[_exact_int(v) for v in row] for row in M] for M in bonding_matrices]
        d = len(mats[0])
        if d == 0 or any(len(M) != d or any(len(r) != d for r in M) for M in mats):
            raise ValueError("All bonding matrices must be square of equal positive dimension")
        L = len(mats)

        def audit_stage(start: int) -> dict[str, Any]:
            comp = [[1 if i == j else 0 for j in range(d)] for i in range(d)]
            ranks_s: list[int] = []
            indices_s: list[int] = []
            for M in mats[start:]:
                comp = _matmul_Z(comp, M)
                snf = smith_normal_form_Z(comp)
                ranks_s.append(snf["rank"])
                prod_d = reduce(lambda a, b: a * b, snf["invariant_factors"], 1)
                indices_s.append(prod_d)
            has_steps = len(indices_s) >= 2
            shrinking = has_steps and all(
                indices_s[i + 1] > indices_s[i] for i in range(len(indices_s) - 1)
            )
            stab = has_steps and ranks_s[-1] == ranks_s[-2] and indices_s[-1] == indices_s[-2]
            return {
                "stage": start,
                "ranks": tuple(ranks_s),
                "lattice_indices": tuple(indices_s),
                "stabilized": stab,
                "strictly_shrinking": shrinking,
            }

        # Always audit stage 0; when L >= 2 audit every stage 0..L-2 with >= 2 nested maps
        stage_audits = tuple(audit_stage(st) for st in range(max(1, L - 1)))
        s0 = stage_audits[0]
        failing_stages = tuple(sa["stage"] for sa in stage_audits if sa["strictly_shrinking"])
        strictly_shrinking_any = bool(failing_stages)
        stabilized_all = (L >= 2) and all(sa["stabilized"] for sa in stage_audits) and (not strictly_shrinking_any)
        status = (
            "ML_STABILIZED_LIM1_ZERO" if stabilized_all
            else ("NON_STABILIZING_LIM1_OBSTRUCTION" if strictly_shrinking_any else "TRANSITIONAL")
        )
        return {
            "stage0_image_ranks": s0["ranks"],
            "stage0_lattice_indices": s0["lattice_indices"],
            "stage_audits": stage_audits,
            "failing_stages": failing_stages,
            "stabilized": stabilized_all,
            "strictly_shrinking_non_ml": strictly_shrinking_any,
            "status": status,
        }

    @staticmethod
    def hensel_padic_lift(
        poly_coeffs: Sequence[int],
        root_mod_p: int,
        p: int,
        steps: int = 2,
    ) -> dict[str, Any]:
        """
        Exact quadratic prime-power root lifting for integer polynomial P(x) = sum c_k x^k:
        requires P(x_0) == 0 (mod p) and gcd(P'(x_0), p) == 1. Rejects singular roots
        explicitly and retains exact carry quotients q_k = P(x_k) // p^(2^k).
        """
        cs = [_exact_int(c) for c in poly_coeffs]
        if not cs:
            raise ValueError("poly_coeffs must be non-empty")
        p_int = _exact_int(p)
        if p_int < 2:
            raise ValueError("Modulus p must be >= 2")
        n_steps = _exact_int(steps)
        if n_steps < 0:
            raise ValueError("steps must be >= 0")
        x = _exact_int(root_mod_p) % p_int
        def eval_p(xv: int) -> int:
            acc = 0
            for c in reversed(cs):
                acc = acc * xv + c
            return acc
        def eval_dp(xv: int) -> int:
            acc = 0
            for k in range(len(cs) - 1, 0, -1):
                acc = acc * xv + k * cs[k]
            return acc
        if eval_p(x) % p_int != 0:
            raise ValueError("Initial value is not a root modulo p")
        dp0 = eval_dp(x) % p_int
        if math.gcd(dp0, p_int) != 1:
            return {
                "lifted": False,
                "status": "SINGULAR_ROOT_DERIVATIVE_VANISHES_MOD_P",
                "derivative_mod_p": dp0,
                "lift_chain": (),
            }
        mod = p_int
        chain: list[dict[str, int]] = [{"modulus": mod, "root": x, "carry_quotient": eval_p(x) // mod}]
        for _ in range(n_steps):
            fx = eval_p(x)
            dfx = eval_dp(x)
            q_carry = fx // mod
            inv_df = pow(dfx % mod, -1, mod)
            t = (-q_carry * inv_df) % mod
            next_mod = mod * mod
            x = (x + t * mod) % next_mod
            mod = next_mod
            chain.append({"modulus": mod, "root": x, "carry_quotient": eval_p(x) // mod})
        return {
            "lifted": True,
            "status": "QUADRATIC_LIFT_EXACT",
            "final_modulus": mod,
            "final_root": x,
            "final_residual_mod": eval_p(x) % mod,
            "lift_chain": tuple(chain),
        }

    @staticmethod
    def exact_rational_coercivity_ldl(
        A: Sequence[Sequence[int | Fraction]],
        c_bound: int | Fraction = 0,
    ) -> dict[str, Any]:
        """
        Exact rational symmetric pivoted factorization P*(A - c*I)*P^T == L*D*L^T (zero floats):
          - certifies global coercivity x^T A x >= c ||x||^2 for all x in Q^n when D >= 0, or
          - returns an explicit exact rational refutation direction v in Q^n with v^T A v < c ||v||^2.
        """
        n = len(A)
        if n == 0:
            raise ValueError("Matrix A must be non-empty")
        Am = [[_Q(v) for v in row] for row in A]
        if any(len(row) != n for row in Am):
            raise ValueError("Matrix A must be square")
        if any(Am[i][j] != Am[j][i] for i in range(n) for j in range(i + 1, n)):
            raise ValueError("Matrix A must be symmetric")
        c = _Q(c_bound)
        M0 = [[Am[i][j] - (c if i == j else Fraction(0)) for j in range(n)] for i in range(n)]
        S = [row[:] for row in M0]
        perm = list(range(n))
        L = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
        D = [Fraction(0)] * n

        def backsub_refute(w_perm: list[Fraction]) -> tuple[Fraction, ...]:
            # Solve L^T * y = w_perm, then unpermute v[perm[i]] = y[i]
            y = [Fraction(0)] * n
            for i in range(n - 1, -1, -1):
                acc = w_perm[i] - sum(L[j][i] * y[j] for j in range(i + 1, n))
                y[i] = acc
            v = [Fraction(0)] * n
            for i in range(n):
                v[perm[i]] = y[i]
            return tuple(v)

        for k in range(n):
            # Check for any negative diagonal entry -> immediate refutation!
            neg_idx = next((i for i in range(k, n) if S[i][i] < 0), -1)
            if neg_idx != -1:
                w = [Fraction(1 if i == neg_idx else 0) for i in range(n)]
                v_ref = backsub_refute(w)
                vAv = sum(v_ref[i] * Am[i][j] * v_ref[j] for i in range(n) for j in range(n))
                vn2 = sum(x * x for x in v_ref)
                return {
                    "coercive": False,
                    "strictly_coercive": False,
                    "refutation_vector": v_ref,
                    "rayleigh_value": vAv / vn2,
                    "refutation_verified": vAv < c * vn2,
                }
            # Pick largest positive diagonal entry
            pos_idx = -1
            best_val = Fraction(0)
            for i in range(k, n):
                if S[i][i] > best_val:
                    best_val = S[i][i]
                    pos_idx = i
            if pos_idx == -1:
                # All remaining diagonals are 0 -> PSD iff all remaining off-diagonals are 0
                bad_pair: tuple[int, int] | None = None
                for i in range(k, n):
                    for j in range(i + 1, n):
                        if S[i][j] != 0:
                            bad_pair = (i, j)
                            break
                    if bad_pair is not None:
                        break
                if bad_pair is not None:
                    bi, bj = bad_pair
                    w = [Fraction(0)] * n
                    w[bi] = Fraction(1)
                    w[bj] = Fraction(-1) if S[bi][bj] > 0 else Fraction(1)
                    v_ref = backsub_refute(w)
                    vAv = sum(v_ref[i] * Am[i][j] * v_ref[j] for i in range(n) for j in range(n))
                    vn2 = sum(x * x for x in v_ref)
                    return {
                        "coercive": False,
                        "strictly_coercive": False,
                        "refutation_vector": v_ref,
                        "rayleigh_value": vAv / vn2,
                        "refutation_verified": vAv < c * vn2,
                    }
                break
            # Symmetric swap of k and pos_idx
            if pos_idx != k:
                perm[k], perm[pos_idx] = perm[pos_idx], perm[k]
                S[k], S[pos_idx] = S[pos_idx], S[k]
                for i in range(n):
                    S[i][k], S[i][pos_idx] = S[i][pos_idx], S[i][k]
                for j in range(k):
                    L[k][j], L[pos_idx][j] = L[pos_idx][j], L[k][j]
            piv = S[k][k]
            D[k] = piv
            for i in range(k + 1, n):
                L[i][k] = S[i][k] / piv
            for i in range(k + 1, n):
                for j in range(k + 1, n):
                    S[i][j] -= L[i][k] * piv * L[j][k]
            for i in range(k + 1, n):
                S[i][k] = Fraction(0)
                S[k][i] = Fraction(0)

        # Verify P*(A - c*I)*P^T == L*D*L^T identically
        P_M_PT = [[M0[perm[i]][perm[j]] for j in range(n)] for i in range(n)]
        LD = [[L[i][j] * D[j] for j in range(n)] for i in range(n)]
        LT = [[L[j][i] for j in range(n)] for i in range(n)]
        LDLT = matmul_Q(LD, LT)
        return {
            "coercive": True,
            "strictly_coercive": all(d > 0 for d in D),
            "permutation": tuple(perm),
            "diagonal_D": tuple(D),
            "lower_L": tuple(tuple(row) for row in L),
            "factorization_exact": LDLT == P_M_PT,
            "refutation_vector": None,
        }

    @staticmethod
    def discrete_hodge_decomposition(
        d0: Sequence[Sequence[int | Fraction]],
        d1: Sequence[Sequence[int | Fraction]] | None,
        flow: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """
        Exact orthogonal three-way discrete cochain decomposition over Q:
            flow == exact_grad (im d0) + coexact_curl (im d1^T) + harmonic (ker d0^T cap ker d1),
        conserving exact squared norm ||flow||^2 == ||exact||^2 + ||coexact||^2 + ||harmonic||^2.
        """
        E = len(flow)
        if E == 0:
            raise ValueError("Edge flow must be non-empty")
        f = [_Q(v) for v in flow]
        D0 = [[_Q(v) for v in row] for row in d0]
        if len(D0) != E:
            raise ValueError("d0 row count must equal edge flow length")
        v_cnt = len(D0[0])
        if any(len(row) != v_cnt for row in D0):
            raise ValueError("d0 must be rectangular (non-ragged rows)")
        D1 = [[_Q(v) for v in row] for row in d1] if d1 else []
        if D1 and any(len(row) != E for row in D1):
            raise ValueError("d1 column count must equal edge flow length")
        # Verify d1 * d0 == 0
        if D1 and D0 and len(D0[0]) > 0:
            prod = matmul_Q(D1, D0)
            if any(v != 0 for row in prod for v in row):
                raise ValueError("Coboundary condition d1 * d0 == 0 violated")

        def orth_proj_colspace(B: list[list[Fraction]], vec: list[Fraction]) -> list[Fraction]:
            if not B or not B[0]:
                return [Fraction(0)] * len(vec)
            _, pivots = rref_Q(B)
            if not pivots:
                return [Fraction(0)] * len(vec)
            B0 = [[B[i][p] for p in pivots] for i in range(len(B))]
            B0T = [[B0[i][j] for i in range(len(B0))] for j in range(len(pivots))]
            gram = matmul_Q(B0T, B0)
            ginv = inv_Q(gram)
            btf = [[sum(B0T[j][i] * vec[i] for i in range(len(vec)))] for j in range(len(pivots))]
            coeffs = matmul_Q(ginv, btf)
            proj = matmul_Q(B0, coeffs)
            return [proj[i][0] for i in range(len(vec))]

        exact_grad = orth_proj_colspace(D0, f)
        D1T = [[D1[j][i] for j in range(len(D1))] for i in range(E)] if D1 else []
        coexact_curl = orth_proj_colspace(D1T, f)
        harmonic = [f[i] - exact_grad[i] - coexact_curl[i] for i in range(E)]

        dot = lambda a, b: sum(a[i] * b[i] for i in range(E))
        d0T_h = [sum(D0[i][v] * harmonic[i] for i in range(E)) for v in range(len(D0[0]))] if D0[0] else []
        d1_h = [sum(D1[fc][i] * harmonic[i] for i in range(E)) for fc in range(len(D1))] if D1 else []
        orth_ok = (dot(exact_grad, coexact_curl) == 0) and (dot(exact_grad, harmonic) == 0) and (dot(coexact_curl, harmonic) == 0)
        pyth_ok = dot(f, f) == dot(exact_grad, exact_grad) + dot(coexact_curl, coexact_curl) + dot(harmonic, harmonic)
        harm_ok = all(x == 0 for x in d0T_h) and all(x == 0 for x in d1_h)
        return {
            "exact_grad": tuple(exact_grad),
            "coexact_curl": tuple(coexact_curl),
            "harmonic": tuple(harmonic),
            "recomposition_exact": all(exact_grad[i] + coexact_curl[i] + harmonic[i] == f[i] for i in range(E)),
            "pairwise_orthogonal": orth_ok,
            "pythagorean_norm_exact": pyth_ok,
            "harmonic_in_ker_d0T_and_ker_d1": harm_ok,
        }

    @staticmethod
    def finite_group_h2_extension(
        group_mul: Sequence[Sequence[int]],
        modulus_m: int,
        omega: Sequence[Sequence[int]],
        action: Sequence[int] | Mapping[int, int] | None = None,
    ) -> dict[str, Any]:
        """
        Classify central or twisted (non-central) extension 0 -> (Z/mZ)_phi -> E -> Q -> 1
        defined by optional homomorphism action phi: Q -> (Z/mZ)* (default trivial 1) and 2-cochain omega:
          1. Validates Q group axioms and phi: Q -> (Z/mZ)* homomorphism axioms.
          2. Verifies exact twisted 2-cocycle associativity:
                 phi(g)*omega(h,k) - omega(gh,k) + omega(g,hk) - omega(g,h) == 0 (mod m).
          3. Tests twisted coboundary splitting:
                 (d_phi u)(g,h) = phi(g)*u(h) - u(gh) + u(g) == omega(g,h) (mod m)
             exactly via unimodular Smith Normal Form.
          4. Builds twisted extension E with (a, g) * (b, h) = (a + phi(g)*b + omega(g,h) mod m, gh),
             verifies associativity, element orders, abelianity, and antisymmetrized defect.
        """
        q_ord = len(group_mul)
        m = _exact_int(modulus_m)
        if q_ord == 0 or m < 2:
            raise ValueError("Quotient group must be non-empty and modulus m >= 2")
        mul = [[_exact_int(v) for v in row] for row in group_mul]
        if any(len(row) != q_ord for row in mul):
            raise ValueError("group_mul must be square (|Q| x |Q|)")
        if any(v < 0 or v >= q_ord for row in mul for v in row):
            raise ValueError("group_mul entries must lie in 0 .. |Q|-1")
        # Validate group axioms: unique two-sided identity, Latin-square inverses, associativity
        ids = [
            e for e in range(q_ord)
            if all(mul[e][x] == x and mul[x][e] == x for x in range(q_ord))
        ]
        if len(ids) != 1:
            raise ValueError("group_mul does not have a unique two-sided identity element")
        e_id = ids[0]
        for g in range(q_ord):
            if not any(mul[g][h] == e_id and mul[h][g] == e_id for h in range(q_ord)):
                raise ValueError(f"group_mul element {g} has no two-sided inverse")
        for g in range(q_ord):
            for h in range(q_ord):
                for k in range(q_ord):
                    if mul[mul[g][h]][k] != mul[g][mul[h][k]]:
                        raise ValueError("group_mul is not associative")
        if len(omega) != q_ord or any(len(row) != q_ord for row in omega):
            raise ValueError("omega must be square (|Q| x |Q|)")
        om = [[_exact_int(v) % m for v in row] for row in omega]
        # Validate optional left action phi: Q -> Aut(Z/mZ) = (Z/mZ)*
        if action is None:
            phi = [1] * q_ord
        elif isinstance(action, Mapping):
            if set(action.keys()) != set(range(q_ord)):
                raise ValueError("action mapping must cover every element 0 .. |Q|-1")
            phi = [_exact_int(action[g]) % m for g in range(q_ord)]
        else:
            if len(action) != q_ord:
                raise ValueError("action sequence length must equal |Q|")
            phi = [_exact_int(v) % m for v in action]
        for g in range(q_ord):
            if math.gcd(phi[g], m) != 1:
                raise ValueError(f"action[{g}]={phi[g]} is not invertible modulo {m}")
        if phi[e_id] != 1:
            raise ValueError(f"action must map identity {e_id} to 1 mod {m}")
        for g in range(q_ord):
            for h in range(q_ord):
                if (phi[g] * phi[h]) % m != phi[mul[g][h]]:
                    raise ValueError(f"action is not a homomorphism at ({g}, {h})")
        is_central = all(p == 1 for p in phi)

        # 1. Verify twisted 2-cocycle condition: phi(g)*om(h,k) - om(gh,k) + om(g,hk) - om(g,h) == 0 (mod m)
        cocycle_defects: list[tuple[int, int, int]] = []
        for g in range(q_ord):
            for h in range(q_ord):
                for k in range(q_ord):
                    defect = (phi[g] * om[h][k] - om[mul[g][h]][k] + om[g][mul[h][k]] - om[g][h]) % m
                    if defect != 0:
                        cocycle_defects.append((g, h, k))
        if cocycle_defects:
            return {
                "is_valid_2cocycle": False,
                "action": tuple(phi),
                "is_central": is_central,
                "cocycle_defects": tuple(cocycle_defects[:8]),
                "is_split_coboundary": None,
            }
        # 2. Build twisted coboundary matrix D_cob (q^2 x q): (D_cob u)_{g,h} = u(g) + phi(g)*u(h) - u(gh)
        D_cob: list[list[int]] = []
        om_vec: list[int] = []
        for g in range(q_ord):
            for h in range(q_ord):
                row = [0] * q_ord
                row[g] += 1
                row[h] += phi[g]
                row[mul[g][h]] -= 1
                D_cob.append(row)
                om_vec.append(om[g][h])
        snf = smith_normal_form_Z(D_cob)
        U, V, D, k_rk = snf["U"], snf["V"], snf["D"], snf["rank"]
        c_vec = [sum(U[i][j] * om_vec[j] for j in range(len(om_vec))) % m for i in range(len(om_vec))]
        is_split = True
        obst_row: tuple[int, ...] | None = None
        y = [0] * q_ord
        for i in range(k_rk, len(om_vec)):
            if c_vec[i] % m != 0:
                is_split = False
                obst_row = U[i]
                break
        if is_split:
            for i in range(k_rk):
                d_i = D[i][i]
                g_cd = math.gcd(d_i, m)
                if c_vec[i] % g_cd != 0:
                    is_split = False
                    obst_row = U[i]
                    break
                m_red = m // g_cd
                inv_d = pow((d_i // g_cd) % m_red, -1, m_red)
                y[i] = ((c_vec[i] // g_cd) * inv_d) % m_red
        cob_u: tuple[int, ...] | None = None
        if is_split:
            u_sol = tuple(sum(V[j][t] * y[t] for t in range(q_ord)) % m for j in range(q_ord))
            # Independently verify phi(g)*u(h) - u(gh) + u(g) == omega(g,h) mod m
            u_ok = all(
                (phi[g] * u_sol[h] - u_sol[mul[g][h]] + u_sol[g]) % m == om[g][h]
                for g in range(q_ord) for h in range(q_ord)
            )
            if not u_ok:
                is_split = False
            else:
                cob_u = u_sol
        # 3. Build twisted extension group E and check associativity, abelianity & element orders
        def ext_mul(e1: tuple[int, int], e2: tuple[int, int]) -> tuple[int, int]:
            return ((e1[0] + phi[e1[1]] * e2[0] + om[e1[1]][e2[1]]) % m, mul[e1[1]][e2[1]])
        ident = ((-om[e_id][e_id]) % m, e_id)
        ext_elems = [(a, g) for a in range(m) for g in range(q_ord)]
        assoc_ok = True
        if len(ext_elems) <= 24:
            for x_e in ext_elems:
                for y_e in ext_elems:
                    xy_e = ext_mul(x_e, y_e)
                    for z_e in ext_elems:
                        if ext_mul(xy_e, z_e) != ext_mul(x_e, ext_mul(y_e, z_e)):
                            assoc_ok = False
                            break
                    if not assoc_ok:
                        break
                if not assoc_ok:
                    break
        orders: dict[tuple[int, int], int] = {}
        for a, g in ext_elems:
            cur = (a, g)
            ord_e = 1
            while cur != ident and ord_e <= m * q_ord + 1:
                cur = ext_mul(cur, (a, g))
                ord_e += 1
            orders[(a, g)] = ord_e
        antisym = tuple(tuple((om[g][h] - om[h][g]) % m for h in range(q_ord)) for g in range(q_ord))
        q_abelian = all(mul[g][h] == mul[h][g] for g in range(q_ord) for h in range(q_ord))
        is_abelian = q_abelian and is_central and all(antisym[g][h] == 0 for g in range(q_ord) for h in range(q_ord))
        order_spectrum = dict(sorted(Counter(orders.values()).items()))
        return {
            "is_valid_2cocycle": True,
            "action": tuple(phi),
            "is_central": is_central,
            "is_associative_verified": assoc_ok,
            "identity_index": e_id,
            "is_normalized": om[e_id][e_id] == 0,
            "is_split_coboundary": is_split,
            "coboundary_u": cob_u,
            "obstruction_row": obst_row,
            "extension_order": m * q_ord,
            "max_element_order": max(orders.values()),
            "order_spectrum": order_spectrum,
            "is_abelian_extension": is_abelian,
            "commutator_antisym": antisym,
        }

    @staticmethod
    def toric_quadratic_reciprocity(p: int, q: int) -> dict[str, Any]:
        """
        Proves quadratic reciprocity directly from permutation signs on the p x q coprime torus:
          alpha(i,j) = q*i + j (row-major), beta(i,j) = p*j + i (col-major),
          gamma(i,j) = (e_p*i + e_q*j) mod (p*q) (CRT diagonal).
        Verifies sgn(alpha->gamma) * sgn(beta->gamma) == sgn(alpha->beta) == (-1)^(((p-1)/2)*((q-1)/2)).
        """
        p_i, q_i = _exact_int(p), _exact_int(q)
        def is_odd_prime(n: int) -> bool:
            if n < 3 or n % 2 == 0:
                return False
            d = 3
            while d * d <= n:
                if n % d == 0:
                    return False
                d += 2
            return True
        if not (is_odd_prime(p_i) and is_odd_prime(q_i)) or p_i == q_i:
            raise ValueError("p and q must be distinct odd primes")
        N = p_i * q_i
        e_p = q_i * pow(q_i, -1, p_i)
        e_q = p_i * pow(p_i, -1, q_i)

        def perm_sign(perm: Sequence[int]) -> int:
            # O(N) exact cycle-decomposition parity: sign = (-1)^(N - #cycles)
            ln = len(perm)
            seen = [False] * ln
            parity = 0
            for i in range(ln):
                if not seen[i]:
                    cur = i
                    clen = 0
                    while not seen[cur]:
                        seen[cur] = True
                        cur = perm[cur]
                        clen += 1
                    parity ^= (clen - 1) & 1
            return -1 if parity else 1

        # Bijections from row-major index idx = q*i + j
        row_to_col = [p_i * (idx % q_i) + (idx // q_i) for idx in range(N)]
        row_to_crt = [(e_p * (idx // q_i) + e_q * (idx % q_i)) % N for idx in range(N)]
        # col-major index cidx = p*j + i -> (i, j) = (cidx % p, cidx // p)
        col_to_crt = [(e_p * (cidx % p_i) + e_q * (cidx // p_i)) % N for cidx in range(N)]
        sgn_trans = perm_sign(row_to_col)
        sgn_row_crt = perm_sign(row_to_crt)
        sgn_col_crt = perm_sign(col_to_crt)
        # Legendre symbols via Euler criterion
        leg_q_p = 1 if pow(q_i, (p_i - 1) // 2, p_i) == 1 else -1
        leg_p_q = 1 if pow(p_i, (q_i - 1) // 2, q_i) == 1 else -1
        rec_rhs = -1 if (((p_i - 1) // 2) * ((q_i - 1) // 2)) % 2 == 1 else 1
        return {
            "p": p_i,
            "q": q_i,
            "sgn_row_to_crt": sgn_row_crt,
            "sgn_col_to_crt": sgn_col_crt,
            "sgn_transpose": sgn_trans,
            "legendre_q_over_p": leg_q_p,
            "legendre_p_over_q": leg_p_q,
            "reciprocity_rhs": rec_rhs,
            "torus_sign_matches_legendre": (sgn_row_crt == leg_q_p) and (sgn_col_crt == leg_p_q),
            "reciprocity_exact": (sgn_row_crt * sgn_col_crt == sgn_trans == rec_rhs),
        }

    @staticmethod
    def exact_lp_duality_and_farkas(
        c: Sequence[int | Fraction],
        A: Sequence[Sequence[int | Fraction]],
        b: Sequence[int | Fraction],
        max_pivots: int = 500,
    ) -> dict[str, Any]:
        """
        Exact rational two-phase Bland-rule simplex solver for:
            maximize c^T x   subject to A*x <= b, x >= 0.
        Self-certifies one of three exact outcomes over Q:
          - OPTIMAL: verified x*, y* >= 0, A x* <= b, A^T y* >= c, c^T x* == b^T y*, complementary slackness.
          - INFEASIBLE: verified Farkas certificate y >= 0 with y^T A >= 0 and y^T b < 0.
          - UNBOUNDED: verified feasible x0 >= 0 and improving ray d >= 0 with A d <= 0 and c^T d > 0.
        """
        c_vec = [_Q(v) for v in c]
        b_vec = [_Q(v) for v in b]
        A_mat = [[_Q(v) for v in row] for row in A]
        m = len(A_mat)
        n = len(c_vec)
        if len(b_vec) != m or any(len(row) != n for row in A_mat):
            raise ValueError("LP dimensions mismatch")
        mp = _exact_int(max_pivots)
        if mp < 1:
            raise ValueError("max_pivots must be >= 1")

        def pivot(tab: list[list[Fraction]], basis: list[int], pr: int, pc: int) -> None:
            pv = tab[pr][pc]
            cols = len(tab[0])
            for j in range(cols):
                tab[pr][j] /= pv
            for i in range(len(tab)):
                if i == pr:
                    continue
                fac = tab[i][pc]
                if fac != 0:
                    for j in range(cols):
                        tab[i][j] -= fac * tab[pr][j]
            basis[pr] = pc

        def solve_simplex(tab: list[list[Fraction]], basis: list[int], n_vars: int) -> tuple[str, int]:
            # Objective row is tab[-1], minimizing value z = -tab[-1][-1] (reduced costs >= 0 optimal)
            for _ in range(mp):
                # Bland's rule: smallest index j with negative reduced cost tab[-1][j] < 0
                enter = -1
                for j in range(n_vars):
                    if tab[-1][j] < 0:
                        enter = j
                        break
                if enter == -1:
                    return "OPTIMAL", -1
                leave = -1
                best_ratio: Fraction | None = None
                for i in range(m):
                    a_ie = tab[i][enter]
                    if a_ie > 0:
                        rat = tab[i][-1] / a_ie
                        if best_ratio is None or rat < best_ratio or (rat == best_ratio and basis[i] < basis[leave]):
                            best_ratio = rat
                            leave = i
                if leave == -1:
                    return "UNBOUNDED", enter
                pivot(tab, basis, leave, enter)
            raise RuntimeError("Simplex exceeded max_pivots")

        # Build Phase 1 tableau: variables x_0..x_{n-1}, s_0..s_{m-1}, art_0..art_{k-1}
        neg_rows = [i for i in range(m) if b_vec[i] < 0]
        k_art = len(neg_rows)
        n_p1 = n + m + k_art
        tab1 = [[Fraction(0)] * (n_p1 + 1) for _ in range(m + 1)]
        basis: list[int] = []
        art_col_map: dict[int, int] = {}
        a_ptr = 0
        for i in range(m):
            if b_vec[i] >= 0:
                for j in range(n):
                    tab1[i][j] = A_mat[i][j]
                tab1[i][n + i] = Fraction(1)
                tab1[i][-1] = b_vec[i]
                basis.append(n + i)
            else:
                for j in range(n):
                    tab1[i][j] = -A_mat[i][j]
                tab1[i][n + i] = Fraction(-1)
                ac = n + m + a_ptr
                tab1[i][ac] = Fraction(1)
                tab1[i][-1] = -b_vec[i]
                basis.append(ac)
                art_col_map[i] = ac
                a_ptr += 1

        if k_art > 0:
            # Minimize w = sum art_i: start with +1 on art cols, then subtract each art basic row
            for ac in art_col_map.values():
                tab1[-1][ac] = Fraction(1)
            for i in neg_rows:
                for j in range(n_p1 + 1):
                    tab1[-1][j] -= tab1[i][j]
            st1, _ = solve_simplex(tab1, basis, n_p1)
            assert st1 == "OPTIMAL"
            w_star = -tab1[-1][-1]
            if w_star > 0:
                # Exact Farkas certificate y_i = reduced cost of slack s_i
                y_cert = tuple(tab1[-1][n + i] for i in range(m))
                yA = [sum(y_cert[i] * A_mat[i][j] for i in range(m)) for j in range(n)]
                yb = sum(y_cert[i] * b_vec[i] for i in range(m))
                return {
                    "status": "INFEASIBLE",
                    "x_opt": None,
                    "y_dual": None,
                    "farkas_y": y_cert,
                    "farkas_verified": all(v >= 0 for v in y_cert) and all(v >= 0 for v in yA) and (yb < 0),
                }
            # Drive any degenerate artificials out of basis
            for i in range(m):
                if basis[i] >= n + m:
                    piv_c = next((j for j in range(n + m) if tab1[i][j] != 0), -1)
                    if piv_c != -1:
                        pivot(tab1, basis, i, piv_c)

        # Build Phase 2 tableau on variables x_0..x_{n-1}, s_0..s_{m-1}
        n_p2 = n + m
        tab2 = [row[:n_p2] + [row[-1]] for row in tab1[:m]]
        # Objective: minimize -c^T x
        obj2 = [-c_vec[j] for j in range(n)] + [Fraction(0)] * (m + 1)
        tab2.append(obj2)
        for i in range(m):
            bi = basis[i]
            if bi < n_p2 and tab2[-1][bi] != 0:
                fac = tab2[-1][bi]
                for j in range(n_p2 + 1):
                    tab2[-1][j] -= fac * tab2[i][j]
        st2, unb_col = solve_simplex(tab2, basis, n_p2)
        x_sol = [Fraction(0)] * n_p2
        for i in range(m):
            if basis[i] < n_p2:
                x_sol[basis[i]] = tab2[i][-1]
        if st2 == "UNBOUNDED":
            ray = [Fraction(0)] * n_p2
            ray[unb_col] = Fraction(1)
            for i in range(m):
                if basis[i] < n_p2:
                    ray[basis[i]] = -tab2[i][unb_col]
            d_ray = tuple(ray[:n])
            x0 = tuple(x_sol[:n])
            Ax0 = [sum(A_mat[i][j] * x0[j] for j in range(n)) for i in range(m)]
            Ad = [sum(A_mat[i][j] * d_ray[j] for j in range(n)) for i in range(m)]
            cd = sum(c_vec[j] * d_ray[j] for j in range(n))
            x0_ok = all(v >= 0 for v in x0) and all(Ax0[i] <= b_vec[i] for i in range(m))
            return {
                "status": "UNBOUNDED",
                "feasible_x0": x0,
                "improving_ray": d_ray,
                "unbounded_verified": x0_ok and all(v >= 0 for v in d_ray) and all(v <= 0 for v in Ad) and (cd > 0),
            }
        x_opt = tuple(x_sol[:n])
        y_opt = tuple(tab2[-1][n + i] for i in range(m))
        cx = sum(c_vec[j] * x_opt[j] for j in range(n))
        by = sum(b_vec[i] * y_opt[i] for i in range(m))
        Ax = [sum(A_mat[i][j] * x_opt[j] for j in range(n)) for i in range(m)]
        ATy = [sum(A_mat[i][j] * y_opt[i] for i in range(m)) for j in range(n)]
        primal_ok = all(x >= 0 for x in x_opt) and all(Ax[i] <= b_vec[i] for i in range(m))
        dual_ok = all(y >= 0 for y in y_opt) and all(ATy[j] >= c_vec[j] for j in range(n))
        slack_ok = (
            all(y_opt[i] * (b_vec[i] - Ax[i]) == 0 for i in range(m))
            and all(x_opt[j] * (ATy[j] - c_vec[j]) == 0 for j in range(n))
        )
        return {
            "status": "OPTIMAL",
            "x_opt": x_opt,
            "y_dual": y_opt,
            "optimal_value": cx,
            "strong_duality_exact": primal_ok and dual_ok and (cx == by) and slack_ok,
        }

    @staticmethod
    def polynomial_resultant_Q(
        p: Sequence[int | Fraction],
        q: Sequence[int | Fraction],
    ) -> Fraction:
        """Exact Sylvester matrix determinant resultant Res(p, q) over Q (ascending coeffs [c_0..c_d])."""
        def trim(cs: Sequence[int | Fraction]) -> list[Fraction]:
            if not cs:
                raise ValueError("Polynomial coefficients must be non-empty")
            out = [_Q(v) for v in cs]
            while len(out) > 1 and out[-1] == 0:
                out.pop()
            return out
        P, Q = trim(p), trim(q)
        m, n = len(P) - 1, len(Q) - 1
        if m == 0 and n == 0:
            return Fraction(0) if (P[0] == 0 and Q[0] == 0) else Fraction(1)
        if m == 0:
            return P[0] ** n
        if n == 0:
            return Q[0] ** m
        sz = m + n
        S = [[Fraction(0)] * sz for _ in range(sz)]
        P_desc = list(reversed(P))
        Q_desc = list(reversed(Q))
        for i in range(n):
            for j in range(m + 1):
                S[i][i + j] = P_desc[j]
        for i in range(m):
            for j in range(n + 1):
                S[n + i][i + j] = Q_desc[j]
        return det_Q(S)

    @staticmethod
    def sturm_root_count_Q(
        poly: Sequence[int | Fraction],
        a: int | Fraction,
        b: int | Fraction,
    ) -> dict[str, Any]:
        """
        Exact real-root counting in (a, b] and (a, b) via square-free signed polynomial remainder chain
        over Q (zero floats), plus exact elimination resultant Res(P, P') detecting coalesced roots.
        Polynomial coefficients are ascending: poly[k] is coefficient of x^k.
        """
        def trim(cs: list[Fraction]) -> list[Fraction]:
            out = list(cs)
            while len(out) > 1 and out[-1] == 0:
                out.pop()
            return out
        def p_eval(cs: Sequence[Fraction], x: Fraction) -> Fraction:
            acc = Fraction(0)
            for c in reversed(cs):
                acc = acc * x + c
            return acc
        def p_deriv(cs: Sequence[Fraction]) -> list[Fraction]:
            if len(cs) <= 1:
                return [Fraction(0)]
            return trim([Fraction(k) * cs[k] for k in range(1, len(cs))])
        def p_divmod(num: Sequence[Fraction], den: Sequence[Fraction]) -> tuple[list[Fraction], list[Fraction]]:
            r = trim(list(num))
            d = trim(list(den))
            if len(d) == 1 and d[0] == 0:
                raise ZeroDivisionError("Polynomial division by zero")
            deg_d = len(d) - 1
            if len(r) - 1 < deg_d:
                return [Fraction(0)], r
            q = [Fraction(0)] * (len(r) - deg_d)
            lead_d = d[-1]
            while len(r) - 1 >= deg_d and not (len(r) == 1 and r[0] == 0):
                shift = (len(r) - 1) - deg_d
                fac = r[-1] / lead_d
                q[shift] = fac
                for k in range(deg_d + 1):
                    r[shift + k] -= fac * d[k]
                r = trim(r)
            return trim(q), r
        def p_gcd(u: Sequence[Fraction], v: Sequence[Fraction]) -> list[Fraction]:
            a_p, b_p = trim(list(u)), trim(list(v))
            while not (len(b_p) == 1 and b_p[0] == 0):
                _, rem = p_divmod(a_p, b_p)
                a_p, b_p = b_p, rem
            lead = a_p[-1]
            return [c / lead for c in a_p] if lead != 0 else a_p

        P = trim([_Q(v) for v in poly])
        a_q, b_q = _Q(a), _Q(b)
        if len(P) <= 1:
            raise ValueError("Polynomial must have degree >= 1")
        if a_q >= b_q:
            raise ValueError("Interval requires a < b")
        dP = p_deriv(P)
        res_pp = RefinementHolonomy.polynomial_resultant_Q(P, dP)
        g = p_gcd(P, dP)
        has_mult = (len(g) - 1) > 0
        P_sf, _ = p_divmod(P, g)
        # Factor out exact boundary roots at a or b if present so remainder chain runs cleanly
        root_at_a = p_eval(P_sf, a_q) == 0
        root_at_b = p_eval(P_sf, b_q) == 0
        P_int = list(P_sf)
        if root_at_a:
            P_int, _ = p_divmod(P_int, [-a_q, Fraction(1)])
        if root_at_b:
            P_int, _ = p_divmod(P_int, [-b_q, Fraction(1)])
        if len(P_int) <= 1:
            open_cnt = 0
        else:
            chain: list[list[Fraction]] = [P_int, p_deriv(P_int)]
            while len(chain[-1]) > 1:
                _, rem = p_divmod(chain[-2], chain[-1])
                if len(rem) == 1 and rem[0] == 0:
                    break
                chain.append([-c for c in rem])
            def sign_vars(x: Fraction) -> int:
                vals = [p_eval(pl, x) for pl in chain]
                nz = [1 if v > 0 else -1 for v in vals if v != 0]
                return sum(1 for i in range(len(nz) - 1) if nz[i] != nz[i + 1])
            open_cnt = sign_vars(a_q) - sign_vars(b_q)
        return {
            "degree": len(P) - 1,
            "resultant_P_Pprime": res_pp,
            "has_multiple_root": has_mult,
            "resultant_zero_iff_multiple": (res_pp == 0) == has_mult,
            "root_at_a": root_at_a,
            "root_at_b": root_at_b,
            "distinct_roots_open": open_cnt,
            "distinct_roots_half_open": open_cnt + (1 if root_at_b else 0),
        }

    @staticmethod
    def lagrange_2d_lattice_reduce_Z(
        v1: Sequence[int],
        v2: Sequence[int],
    ) -> dict[str, Any]:
        """
        Exact unimodular 2D shortest-lattice-basis reduction over Z (zero floats):
        finds U in GL_2(Z) (|det U| == 1) mapping (v1, v2) to (u1, u2) with
        2*|u1.u2| <= ||u1||^2 <= ||u2||^2.
        """
        if len(v1) != 2 or len(v2) != 2:
            raise ValueError("2D integer vectors required")
        a = [_exact_int(v1[0]), _exact_int(v1[1])]
        b = [_exact_int(v2[0]), _exact_int(v2[1])]
        det0 = a[0] * b[1] - a[1] * b[0]
        if det0 == 0:
            raise ValueError("Input vectors are collinear (det == 0)")
        u1 = [1, 0]
        u2 = [0, 1]
        dot2 = lambda p, q: p[0] * q[0] + p[1] * q[1]
        if dot2(b, b) < dot2(a, a):
            a, b = b, a
            u1, u2 = u2, u1
        steps = 0
        while True:
            na = dot2(a, a)
            q = _round_div_Z(dot2(a, b), na)
            b = [b[0] - q * a[0], b[1] - q * a[1]]
            u2 = [u2[0] - q * u1[0], u2[1] - q * u1[1]]
            steps += 1
            if dot2(b, b) < na:
                a, b = b, a
                u1, u2 = u2, u1
            else:
                break
        det1 = a[0] * b[1] - a[1] * b[0]
        detU = u1[0] * u2[1] - u1[1] * u2[0]
        reduced_ok = (2 * abs(dot2(a, b)) <= dot2(a, a) <= dot2(b, b))
        return {
            "u1": tuple(a),
            "u2": tuple(b),
            "unimodular_U": (tuple(u1), tuple(u2)),
            "steps": steps,
            "norm_sq_u1": dot2(a, a),
            "norm_sq_u2": dot2(b, b),
            "det_preserved": abs(det1) == abs(det0),
            "unimodular_ok": abs(detU) == 1,
            "lagrange_reduced": reduced_ok,
        }

    @staticmethod
    def resolve_cyclic_prism_before_mask(
        n_cycle: int,
        W_mask: Sequence[Sequence[int | Fraction]],
        x_vec: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """
        Universal exact rational cyclotomic-divisor prism resolution before lossy masking (Face VIII):
        for every cyclic order n >= 2 and every divisor d | n, constructs the exact integer scaled
        minimal rational idempotent
            A_d = sum_{k=0}^{n-1} c_d(k) S^k,    c_d(k) = mu(d/g) * phi(d) / phi(d/g)  (g = gcd(d, k))
        satisfying sum_{d|n} A_d == n*I_n and A_d * A_{d'} == delta_{d,d'} * n * A_d identically
        (reproducing A1, A2, A3, A6 for n=6 and generalizing completely to every composite or prime n),
        comparing W*x against W*A_d*x.
        """
        n = _exact_int(n_cycle)
        if n < 2:
            raise ValueError("n_cycle must be >= 2")
        W = [[_Q(v) for v in row] for row in W_mask]
        x = [[_Q(v)] for v in x_vec]
        if len(W) != n or any(len(r) != n for r in W) or len(x) != n:
            raise ValueError("W_mask (n x n) and x_vec (n) dimension mismatch")

        def mobius(m: int) -> int:
            rem = m
            p_cnt = 0
            f = 2
            while f * f <= rem:
                if rem % f == 0:
                    rem //= f
                    if rem % f == 0:
                        return 0
                    p_cnt += 1
                f += 1 if f == 2 else 2
            if rem > 1:
                p_cnt += 1
            return -1 if (p_cnt & 1) else 1

        def totient(m: int) -> int:
            res = m
            rem = m
            f = 2
            while f * f <= rem:
                if rem % f == 0:
                    while rem % f == 0:
                        rem //= f
                    res -= res // f
                f += 1 if f == 2 else 2
            if rem > 1:
                res -= res // rem
            return res

        def ramanujan_sum(d: int, k: int) -> int:
            g = math.gcd(d, k)
            q = d // g
            mu_q = mobius(q)
            if mu_q == 0:
                return 0
            return mu_q * (totient(d) // totient(q))

        I_n = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
        S = [[Fraction(1 if i == (j + 1) % n else 0) for j in range(n)] for i in range(n)]
        Sp = [I_n]
        for _ in range(n - 1):
            Sp.append(matmul_Q(Sp[-1], S))
        def lin_comb(cs: Sequence[int]) -> list[list[Fraction]]:
            return [[sum(Fraction(cs[k]) * Sp[k][i][j] for k in range(n)) for j in range(n)] for i in range(n)]

        divisors = tuple(d for d in range(1, n + 1) if n % d == 0)
        prisms: dict[str, list[list[Fraction]]] = {
            f"A{d}": lin_comb([ramanujan_sum(d, k) for k in range(n)]) for d in divisors
        }
        wx = matmul_Q(W, x)
        masked_first_zero = all(row[0] == 0 for row in wx)
        wa_vecs = {name: tuple(r[0] for r in matmul_Q(W, matmul_Q(A_op, x))) for name, A_op in prisms.items()}
        detected_by = tuple(sorted(name for name, vec in wa_vecs.items() if any(v != 0 for v in vec)))
        sum_ok = all(
            sum(A_op[i][j] for A_op in prisms.values()) == (n if i == j else 0)
            for i in range(n) for j in range(n)
        )
        # Verify exact pairwise orthogonality & scaled idempotence A_d * A_{d'} == delta_{d,d'} * n * A_d
        orth_ok = True
        p_items = list(prisms.items())
        for idx_a, (na, Aa) in enumerate(p_items):
            for idx_b in range(idx_a, len(p_items)):
                nb, Ab = p_items[idx_b]
                prod = matmul_Q(Aa, Ab)
                if idx_a == idx_b:
                    if any(prod[i][j] != n * Aa[i][j] for i in range(n) for j in range(n)):
                        orth_ok = False
                else:
                    if any(prod[i][j] != 0 for i in range(n) for j in range(n)):
                        orth_ok = False
        return {
            "divisors": divisors,
            "prism_sum_equals_nI": sum_ok,
            "prism_orthogonal_exact": orth_ok,
            "masked_first_vanishes": masked_first_zero,
            "resolved_before_mask_outputs": wa_vecs,
            "detected_components": detected_by,
            "resolve_before_mask_recovers_erased_signal": masked_first_zero and bool(detected_by),
        }


class StochasticAndMetricSystems:
    """
    Exact zero-float stochastic stopping-time, transfer-matrix statistical mechanics,
    and phylogenetic additive-tree metric engines:
      - Exact rational martingale ruin probability k/N & expected stopping time k*(N-k)
      - Exact rational 1D transfer-matrix partition function Z_N & two-spin correlation
      - Exact four-point additive tree metric audit vs 4-cycle obstruction witness
    """

    @staticmethod
    def martingale_ruin_and_stopping(
        n_boundary: int,
        p_right: int | Fraction = Fraction(1, 2),
    ) -> dict[str, Any]:
        """
        Solve exact rational hitting probability P(hit N | X_0 = k) and expected stopping time
        E[tau | X_0 = k] for a 1D random walk on {0, ..., N} with step-right probability p_right.
        Verifies exact martingale laws p_k == k/N and t_k == k*(N-k) when p_right == 1/2
        (and catches deviation when biased p_right != 1/2).
        """
        N = _exact_int(n_boundary)
        if N < 2:
            raise ValueError("n_boundary must be >= 2")
        pr = _Q(p_right)
        if pr <= 0 or pr >= 1:
            raise ValueError("p_right must satisfy 0 < p_right < 1")
        pl = Fraction(1) - pr
        n = N - 1
        ImQ = [
            [
                Fraction(1) if i == j else (-pr if j == i + 1 else (-pl if j == i - 1 else Fraction(0)))
                for j in range(n)
            ]
            for i in range(n)
        ]
        Fund = inv_Q(ImQ)
        t_hit = tuple(sum(Fund[i], Fraction(0)) for i in range(n))
        p_hit_N = tuple(Fund[i][n - 1] * pr for i in range(n))
        fair_p = tuple(Fraction(k, N) for k in range(1, N))
        fair_t = tuple(Fraction(k * (N - k)) for k in range(1, N))
        return {
            "n_boundary": N,
            "p_right": pr,
            "hitting_probabilities": p_hit_N,
            "expected_stopping_times": t_hit,
            "matches_fair_martingale_laws": (p_hit_N == fair_p) and (t_hit == fair_t),
        }

    @staticmethod
    def transfer_matrix_1d_correlation(
        weight_same: int | Fraction,
        weight_diff: int | Fraction,
        ring_size: int,
    ) -> dict[str, Any]:
        """
        Exact rational 1D ring transfer matrix T = [[a, b], [b, a]]:
        verifies Z_N = tr(T^N) == (a+b)^N + (a-b)^N and exact two-spin correlations
        <s_0 s_r> = tr(sig_z T^r sig_z T^(N-r)) / Z_N for every separation r = 0..N.
        """
        a, b = _Q(weight_same), _Q(weight_diff)
        N = _exact_int(ring_size)
        if a <= 0 or b <= 0 or N < 2:
            raise ValueError("Positive rational weights a, b > 0 and ring_size >= 2 required")
        T = [[a, b], [b, a]]
        pows = [[[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]]
        for _ in range(N):
            pows.append(matmul_Q(pows[-1], T))
        Z_mat = pows[N][0][0] + pows[N][1][1]
        Z_closed = (a + b) ** N + (a - b) ** N
        sig_z = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(-1)]]
        corrs: list[Fraction] = []
        corr_ok = True
        for r in range(N + 1):
            M = matmul_Q(matmul_Q(matmul_Q(sig_z, pows[r]), sig_z), pows[N - r])
            c_mat = (M[0][0] + M[1][1]) / Z_mat
            c_closed = ((a + b) ** (N - r) * (a - b) ** r + (a - b) ** (N - r) * (a + b) ** r) / Z_closed
            corrs.append(c_mat)
            if c_mat != c_closed:
                corr_ok = False
        return {
            "ring_size": N,
            "partition_function": Z_mat,
            "partition_formula_exact": Z_mat == Z_closed,
            "correlations": tuple(corrs),
            "correlation_formula_exact": corr_ok,
        }

    @staticmethod
    def four_point_tree_metric_audit(
        dist_matrix: Sequence[Sequence[int | Fraction]],
    ) -> dict[str, Any]:
        """
        Verify the exact additive tree metric conditions over Q:
          1. Triangle inequality d(i, k) <= d(i, j) + d(j, k) across all triples (degenerate 4-point condition),
          2. Four-point condition across all 4-subsets {i, j, k, l}: among
             d(i,j)+d(k,l), d(i,k)+d(j,l), d(i,l)+d(j,k), the two largest sums must be equal.
        Returns explicit failing triangle and/or quartet & defect when obstructed.
        """
        n = len(dist_matrix)
        if n < 4:
            raise ValueError("At least 4 taxa are required for the four-point condition")
        D = [[_Q(v) for v in row] for row in dist_matrix]
        if any(len(row) != n for row in D):
            raise ValueError("Distance matrix must be square")
        for i in range(n):
            if D[i][i] != 0:
                raise ValueError("Distance matrix diagonal must be 0")
            for j in range(i + 1, n):
                if D[i][j] < 0 or D[i][j] != D[j][i]:
                    raise ValueError("Distance matrix must be symmetric and non-negative")
        failing_triangle: tuple[int, int, int] | None = None
        max_tri_defect = Fraction(0)
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                for k in range(i + 1, n):
                    if k == j:
                        continue
                    t_def = D[i][k] - (D[i][j] + D[j][k])
                    if t_def > 0:
                        if failing_triangle is None:
                            failing_triangle = (i, j, k)
                        if t_def > max_tri_defect:
                            max_tri_defect = t_def
        quartets_checked = 0
        failing_quartet: tuple[int, int, int, int] | None = None
        failing_sums: tuple[Fraction, Fraction, Fraction] | None = None
        max_defect = Fraction(0)
        for i, j, k, l in itertools.combinations(range(n), 4):
            quartets_checked += 1
            s = sorted([D[i][j] + D[k][l], D[i][k] + D[j][l], D[i][l] + D[j][k]])
            defect = s[2] - s[1]
            if defect > 0:
                if failing_quartet is None:
                    failing_quartet = (i, j, k, l)
                    failing_sums = (s[0], s[1], s[2])
                if defect > max_defect:
                    max_defect = defect
        return {
            "taxa_count": n,
            "triangle_inequality_exact": failing_triangle is None,
            "failing_triangle": failing_triangle,
            "max_triangle_defect": max_tri_defect,
            "quartets_checked": quartets_checked,
            "is_additive_tree_metric": (failing_triangle is None) and (failing_quartet is None),
            "failing_quartet": failing_quartet,
            "failing_sorted_sums": failing_sums,
            "max_four_point_defect": max_defect,
        }

