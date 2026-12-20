"""Exact Z/Q linear algebra, Smith Normal Form, polynomial helpers, and typed absence/bound sentinels."""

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

class _VoidType:
    """Typed structural absence (out-of-domain / ____); never equal to None or 0."""
    __slots__ = ()
    def __repr__(self) -> str:
        return "VOID"


VOID = _VoidType()


@dataclass(frozen=True)
class AtLeast:
    """Typed one-sided lower bound (>= bound); exact int/Fraction only, never equates in N'T."""
    bound: Fraction

    def __init__(self, bound: int | Fraction) -> None:
        object.__setattr__(self, "bound", _Q(bound))

    def __repr__(self) -> str:
        return f"AtLeast({self.bound})"


@dataclass(frozen=True)
class AtMost:
    """Typed one-sided upper bound (<= bound); exact int/Fraction only, never equates in N'T."""
    bound: Fraction

    def __init__(self, bound: int | Fraction) -> None:
        object.__setattr__(self, "bound", _Q(bound))

    def __repr__(self) -> str:
        return f"AtMost({self.bound})"


def _is_one_sided(val: Any) -> bool:
    return isinstance(val, (AtLeast, AtMost))


def _is_non_equating(val: Any) -> bool:
    return val is VOID or isinstance(val, (AtLeast, AtMost))


def _popcount(x: int) -> int:
    return bin(int(x)).count("1")


def _Q(x: int | Fraction) -> Fraction:
    if isinstance(x, bool):
        raise TypeError("Boolean cannot be coerced to exact rational")
    if isinstance(x, (float, complex)):
        raise TypeError("Floating-point or complex value rejected; use exact int or Fraction")
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        return Fraction(x, 1)
    raise TypeError(f"Exact int or Fraction required, got {type(x).__name__}")


def _typed_key(val: Any) -> Any:
    """Typed equality: False != 0, True != 1, () != (0,), VOID & one-sided/interval bounds distinct; rejects floats and complex."""
    if val is VOID:
        return ("VOID",)
    if val is None:
        return ("None",)
    if isinstance(val, (float, complex)):
        raise TypeError("Floating-point or complex value rejected; use exact int or Fraction")
    if isinstance(val, bool):
        return ("bool", val)
    if isinstance(val, int):
        return ("num", val, 1)
    if isinstance(val, Fraction):
        return ("num", val.numerator, val.denominator)
    if isinstance(val, AtLeast):
        return ("AtLeast", val.bound.numerator, val.bound.denominator)
    if isinstance(val, AtMost):
        return ("AtMost", val.bound.numerator, val.bound.denominator)
    if type(val).__name__ == "CertifiedInterval":
        return ("CertifiedInterval", val.lo.numerator, val.lo.denominator, val.hi.numerator, val.hi.denominator)
    if isinstance(val, tuple):
        return ("tuple", tuple(_typed_key(x) for x in val))
    if isinstance(val, frozenset):
        return ("frozenset", frozenset(_typed_key(x) for x in val))
    if val != val:
        raise ValueError(f"Non-reflexive scalar rejected: {val!r}")
    return (type(val).__qualname__, val)


def rref_Q(matrix: Sequence[Sequence[int | Fraction]]) -> tuple[list[list[Fraction]], list[int]]:
    if not matrix:
        return [], []
    m, n = len(matrix), len(matrix[0])
    A = [[_Q(matrix[i][j]) for j in range(n)] for i in range(m)]
    pivots: list[int] = []
    row = 0
    for col in range(n):
        if row >= m:
            break
        piv = next((r for r in range(row, m) if A[r][col] != 0), None)
        if piv is None:
            continue
        A[row], A[piv] = A[piv], A[row]
        pv = A[row][col]
        A[row] = [v / pv for v in A[row]]
        for r in range(m):
            if r != row and A[r][col] != 0:
                fac = A[r][col]
                A[r] = [A[r][c] - fac * A[row][c] for c in range(n)]
        pivots.append(col)
        row += 1
    return A, pivots


def nullspace_Q(matrix: Sequence[Sequence[int | Fraction]]) -> list[list[Fraction]]:
    if not matrix:
        return []
    n = len(matrix[0])
    R, pivots = rref_Q(matrix)
    piv_set = set(pivots)
    basis: list[list[Fraction]] = []
    for fc in (c for c in range(n) if c not in piv_set):
        vec = [Fraction(0)] * n
        vec[fc] = Fraction(1)
        for r_idx, pc in enumerate(pivots):
            vec[pc] = -R[r_idx][fc]
        basis.append(vec)
    return basis


def matmul_Q(A: Sequence[Sequence[int | Fraction]], B: Sequence[Sequence[int | Fraction]]) -> list[list[Fraction]]:
    rows, inner, cols = len(A), len(B), len(B[0])
    Aq = [[_Q(A[i][k]) for k in range(inner)] for i in range(rows)]
    Bq = [[_Q(B[k][j]) for j in range(cols)] for k in range(inner)]
    return [[sum(Aq[i][k] * Bq[k][j] for k in range(inner)) for j in range(cols)] for i in range(rows)]


def inv_Q(matrix: Sequence[Sequence[int | Fraction]]) -> list[list[Fraction]]:
    n = len(matrix)
    aug = [[_Q(matrix[i][j]) for j in range(n)] + [Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    R, pivots = rref_Q(aug)
    if pivots != list(range(n)):
        raise ValueError("Matrix is singular over Q")
    return [row[n:] for row in R]


def det_Q(matrix: Sequence[Sequence[int | Fraction]]) -> Fraction:
    n = len(matrix)
    A = [[_Q(matrix[i][j]) for j in range(n)] for i in range(n)]
    det = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            det = -det
        pv = A[col][col]
        det *= pv
        for r in range(col + 1, n):
            if A[r][col] != 0:
                fac = A[r][col] / pv
                for c in range(col, n):
                    A[r][c] -= fac * A[col][c]
    return det


def _part_meet(p1: tuple[frozenset[int], ...], p2: tuple[frozenset[int], ...]) -> tuple[frozenset[int], ...]:
    return tuple(sorted((b1 & b2 for b1 in p1 for b2 in p2 if b1 & b2), key=lambda b: (min(b), len(b))))


def _part_join(p1: tuple[frozenset[int], ...], p2: tuple[frozenset[int], ...], n: int) -> tuple[frozenset[int], ...]:
    par = list(range(n))
    def find(x: int) -> int:
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for part in (p1, p2):
        for blk in part:
            it = iter(blk)
            first = next(it)
            for other in it:
                ra, rb = find(first), find(other)
                if ra != rb:
                    par[rb] = ra
    groups: dict[int, set[int]] = defaultdict(set)
    for i in range(n):
        groups[find(i)].add(i)
    return tuple(sorted((frozenset(g) for g in groups.values()), key=lambda b: (min(b), len(b))))


def _exact_int(x: Any) -> int:
    """Strict integer coercer rejecting bool and floating-point instances."""
    if type(x).__name__ == "float":
        raise TypeError("Floating-point value rejected; use exact int")
    if isinstance(x, bool) or not isinstance(x, int):
        raise TypeError(f"Exact int required, got {type(x).__name__}")
    return int(x)


def _round_div_Z(a: int, b: int) -> int:
    """Exact nearest-integer quotient round(a / b) using integer arithmetic only."""
    if b == 0:
        raise ZeroDivisionError("Division by zero in _round_div_Z")
    if b < 0:
        a, b = -a, -b
    q, r = divmod(a, b)
    if 2 * r > b:
        q += 1
    return q


def _matmul_Z(A: Sequence[Sequence[int]], B: Sequence[Sequence[int]]) -> list[list[int]]:
    if not A or not B:
        return []
    m, k, n = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(n)] for i in range(m)]


def smith_normal_form_Z(A: Sequence[Sequence[int]]) -> dict[str, Any]:
    """
    Exact unimodular integral diagonalization (Smith Normal Form) over Z:
        U * A * V == D = diag(d_1, ..., d_k, 0, ..., 0)
    with U in GL_r(Z), V in GL_c(Z), d_i > 0, and d_1 | d_2 | ... | d_k.
    Retains all integral torsion factors (d_i > 1) erased by rational linear algebra.
    """
    r = len(A)
    c = len(A[0]) if r > 0 else 0
    if any(len(row) != c for row in A):
        raise ValueError("Input matrix must be rectangular (non-ragged rows)")
    M = [[_exact_int(A[i][j]) for j in range(c)] for i in range(r)]
    U = [[1 if i == j else 0 for j in range(r)] for i in range(r)]
    V = [[1 if i == j else 0 for j in range(c)] for i in range(c)]

    def swap_rows(i1: int, i2: int) -> None:
        if i1 != i2:
            M[i1], M[i2] = M[i2], M[i1]
            U[i1], U[i2] = U[i2], U[i1]

    def swap_cols(j1: int, j2: int) -> None:
        if j1 != j2:
            for row in M:
                row[j1], row[j2] = row[j2], row[j1]
            for row in V:
                row[j1], row[j2] = row[j2], row[j1]

    def add_row(dst: int, src: int, mult: int) -> None:
        if mult == 0:
            return
        for j in range(c):
            M[dst][j] += mult * M[src][j]
        for j in range(r):
            U[dst][j] += mult * U[src][j]

    def add_col(dst: int, src: int, mult: int) -> None:
        if mult == 0:
            return
        for i in range(r):
            M[i][dst] += mult * M[i][src]
        for i in range(c):
            V[i][dst] += mult * V[i][src]

    def neg_row(i0: int) -> None:
        for j in range(c):
            M[i0][j] = -M[i0][j]
        for j in range(r):
            U[i0][j] = -U[i0][j]

    s = 0
    lim = min(r, c)
    while s < lim:
        # Pick smallest nonzero |M[i][j]| in trailing submatrix
        best_pos: tuple[int, int] | None = None
        best_abs = 0
        for i in range(s, r):
            for j in range(s, c):
                v = abs(M[i][j])
                if v > 0 and (best_pos is None or v < best_abs):
                    best_abs = v
                    best_pos = (i, j)
        if best_pos is None:
            break
        swap_rows(s, best_pos[0])
        swap_cols(s, best_pos[1])

        while True:
            # Reduce all entries in column s below s, then pivot on smallest nonzero remainder
            min_i, min_v = -1, 0
            for i in range(s + 1, r):
                if M[i][s] != 0:
                    q = _round_div_Z(M[i][s], M[s][s])
                    add_row(i, s, -q)
                    av = abs(M[i][s])
                    if av > 0 and (min_i == -1 or av < min_v):
                        min_i, min_v = i, av
            if min_i != -1:
                swap_rows(s, min_i)
                continue
            # Reduce all entries in row s right of s, then pivot on smallest nonzero remainder
            min_j, min_v = -1, 0
            for j in range(s + 1, c):
                if M[s][j] != 0:
                    q = _round_div_Z(M[s][j], M[s][s])
                    add_col(j, s, -q)
                    av = abs(M[s][j])
                    if av > 0 and (min_j == -1 or av < min_v):
                        min_j, min_v = j, av
            if min_j != -1:
                swap_cols(s, min_j)
                continue
            # Ensure M[s][s] divides every entry in trailing submatrix
            piv = M[s][s]
            bad_i = -1
            for i in range(s + 1, r):
                for j in range(s + 1, c):
                    if M[i][j] % piv != 0:
                        bad_i = i
                        break
                if bad_i != -1:
                    break
            if bad_i != -1:
                add_row(s, bad_i, 1)
                continue
            break

        if M[s][s] < 0:
            neg_row(s)
        s += 1

    inv_factors = tuple(M[i][i] for i in range(s))
    torsion = tuple(d for d in inv_factors if d > 1)
    A_int = [[_exact_int(A[i][j]) for j in range(c)] for i in range(r)]
    if r > 0 and c > 0:
        uav = _matmul_Z(_matmul_Z(U, A_int), V)
    else:
        uav = [[] for _ in range(r)]
    div_ok = all(inv_factors[i + 1] % inv_factors[i] == 0 for i in range(len(inv_factors) - 1))
    unim_u = True if r == 0 else (abs(det_Q(U)) == 1)
    unim_v = True if c == 0 else (abs(det_Q(V)) == 1)
    kernel_basis = tuple(tuple(V[row][col] for row in range(c)) for col in range(s, c))
    return {
        "D": tuple(tuple(row) for row in M),
        "U": tuple(tuple(row) for row in U),
        "V": tuple(tuple(row) for row in V),
        "rank": s,
        "invariant_factors": inv_factors,
        "torsion_factors": torsion,
        "free_cokernel_rank": r - s,
        "kernel_basis_Z": kernel_basis,
        "divisibility_chain_exact": div_ok,
        "uav_equals_d": uav == M,
        "unimodular_ok": unim_u and unim_v,
    }


def solve_diophantine_Z(A: Sequence[Sequence[int]], b: Sequence[int]) -> dict[str, Any]:
    """
    Exact integer linear solver A * x == b over Z using unimodular Smith Normal Form.
    Returns either:
      - solvable=True with verified particular integer solution x in Z^c and kernel_basis_Z, or
      - solvable=False with an exact row obstruction certificate u in Z^r:
          * RANK_INCONSISTENT: u^T A == 0 and u^T b != 0
          * INTEGRAL_TORSION_OBSTRUCTION: u^T A == 0 (mod d) and u^T b != 0 (mod d)
    """
    r = len(A)
    c = len(A[0]) if r > 0 else 0
    b_int = [_exact_int(v) for v in b]
    if len(b_int) != r:
        raise ValueError("Right-hand side length must match matrix row count")
    snf = smith_normal_form_Z(A)
    U, V, D, k = snf["U"], snf["V"], snf["D"], snf["rank"]
    rhs = [sum(U[i][j] * b_int[j] for j in range(r)) for i in range(r)]
    for i in range(k, r):
        if rhs[i] != 0:
            u_cert = U[i]
            uA = tuple(sum(u_cert[t] * _exact_int(A[t][j]) for t in range(r)) for j in range(c))
            return {
                "solvable": False,
                "status": "RANK_INCONSISTENT",
                "solution": None,
                "kernel_basis_Z": snf["kernel_basis_Z"],
                "obstruction_row": u_cert,
                "obstruction_modulus": 0,
                "certificate_verified": all(v == 0 for v in uA) and (rhs[i] != 0),
            }
    y = [0] * c
    for i in range(k):
        d_i = D[i][i]
        if rhs[i] % d_i != 0:
            u_cert = U[i]
            uA_mod = tuple(sum(u_cert[t] * _exact_int(A[t][j]) for t in range(r)) % d_i for j in range(c))
            ub_mod = rhs[i] % d_i
            return {
                "solvable": False,
                "status": "INTEGRAL_TORSION_OBSTRUCTION",
                "solution": None,
                "kernel_basis_Z": snf["kernel_basis_Z"],
                "obstruction_row": u_cert,
                "obstruction_modulus": d_i,
                "certificate_verified": all(v == 0 for v in uA_mod) and (ub_mod != 0),
            }
        y[i] = rhs[i] // d_i
    x = tuple(sum(V[j][t] * y[t] for t in range(c)) for j in range(c))
    ax = [sum(_exact_int(A[i][j]) * x[j] for j in range(c)) for i in range(r)]
    return {
        "solvable": True,
        "status": "EXACT_INTEGER_SOLUTION",
        "solution": x,
        "kernel_basis_Z": snf["kernel_basis_Z"],
        "obstruction_row": None,
        "obstruction_modulus": None,
        "solution_verified": ax == b_int,
    }


def integral_homology_Z(boundary_matrices: Sequence[Sequence[Sequence[int]]]) -> dict[str, Any]:
    """
    Exact integral homology H_k(X; Z) = Z^(beta_k) + sum Z/(d_i Z) for a finite chain complex
        C_m --d_m--> C_{m-1} --...--> C_1 --d_1--> C_0
    where `boundary_matrices` = [d_1, d_2, ..., d_m] (d_k has shape dim(C_{k-1}) x dim(C_k)).
    Checks exact chain law d_k * d_{k+1} == 0 before extracting free ranks and torsion factors.
    """
    m = len(boundary_matrices)
    if m == 0:
        raise ValueError("At least one boundary matrix d_1 is required")
    ds = [[[ _exact_int(val) for val in row] for row in mat] for mat in boundary_matrices]
    dims: list[int] = [len(ds[0])]
    for idx, d_mat in enumerate(ds):
        if len(d_mat) != dims[-1]:
            raise ValueError(f"Boundary d_{idx + 1} row count {len(d_mat)} != C_{idx} dim {dims[-1]}")
        col_dim = len(d_mat[0]) if d_mat else 0
        if any(len(row) != col_dim for row in d_mat):
            raise ValueError(f"Ragged rows in boundary d_{idx + 1}")
        dims.append(col_dim)
    # Verify d_k * d_{k+1} == 0
    chain_ok = True
    for k in range(m - 1):
        prod = _matmul_Z(ds[k], ds[k + 1])
        if any(v != 0 for row in prod for v in row):
            chain_ok = False
    if not chain_ok:
        return {"chain_complex_exact": False, "homology": (), "euler_characteristic": None}
    snfs = [smith_normal_form_Z(d_mat) for d_mat in ds]
    homology: list[dict[str, Any]] = []
    for k in range(m + 1):
        ker_dim = dims[0] if k == 0 else (dims[k] - snfs[k - 1]["rank"])
        im_rank = 0 if k == m else snfs[k]["rank"]
        torsion = () if k == m else snfs[k]["torsion_factors"]
        homology.append({
            "degree": k,
            "betti": ker_dim - im_rank,
            "torsion": torsion,
        })
    chi = sum(((-1) ** k) * dims[k] for k in range(m + 1))
    chi_betti = sum(((-1) ** h["degree"]) * h["betti"] for h in homology)
    return {
        "chain_complex_exact": True,
        "chain_dims": tuple(dims),
        "homology": tuple(homology),
        "euler_characteristic": chi,
        "euler_matches_betti": chi == chi_betti,
    }


def _sparse_solve_multi_Q(
    n: int,
    row_maps: Sequence[Mapping[int, Fraction]],
    rhs_maps: Sequence[Mapping[Any, Fraction]],
) -> list[dict[Any, Fraction]]:
    """
    Exact sparse-pivot rational Gaussian elimination over Q (zero floats) solving A * X == B
    where A is nonsingular n x n stored as sparse row dicts and B is a list of sparse RHS dicts.
    """
    rows: list[dict[int, Fraction]] = [{c: v for c, v in rm.items() if v != 0} for rm in row_maps]
    rhs: list[dict[Any, Fraction]] = [{k: v for k, v in bm.items() if v != 0} for bm in rhs_maps]
    col_rows: list[set[int]] = [set() for _ in range(n)]
    for r in range(n):
        for c in rows[r]:
            col_rows[c].add(r)
    active_rows: set[int] = set(range(n))
    elim_order: list[tuple[int, int]] = []
    for _ in range(n):
        piv_r = min(active_rows, key=lambda r: len(rows[r]))
        if not rows[piv_r]:
            raise ValueError("Sparse rational linear system is singular")
        piv_c = min(rows[piv_r].keys(), key=lambda c: len(col_rows[c]))
        piv_v = rows[piv_r][piv_c]
        elim_order.append((piv_r, piv_c))
        active_rows.remove(piv_r)
        for c in rows[piv_r]:
            col_rows[c].discard(piv_r)
        piv_row = rows[piv_r]
        piv_rhs = rhs[piv_r]
        targets = list(col_rows[piv_c])
        for r2 in targets:
            col_rows[piv_c].discard(r2)
            r2_row = rows[r2]
            fac = r2_row.pop(piv_c) / piv_v
            for c, pv in piv_row.items():
                if c == piv_c:
                    continue
                nv = r2_row.get(c, Fraction(0)) - fac * pv
                if nv == 0:
                    if c in r2_row:
                        del r2_row[c]
                        col_rows[c].discard(r2)
                else:
                    if c not in r2_row:
                        col_rows[c].add(r2)
                    r2_row[c] = nv
            r2_rhs = rhs[r2]
            for k, bv in piv_rhs.items():
                nv = r2_rhs.get(k, Fraction(0)) - fac * bv
                if nv == 0:
                    r2_rhs.pop(k, None)
                else:
                    r2_rhs[k] = nv

    sol: list[dict[Any, Fraction]] = [{} for _ in range(n)]
    for piv_r, piv_c in reversed(elim_order):
        piv_row = rows[piv_r]
        piv_v = piv_row[piv_c]
        acc: dict[Any, Fraction] = dict(rhs[piv_r])
        for c, coeff in piv_row.items():
            if c == piv_c:
                continue
            for k, xv in sol[c].items():
                nv = acc.get(k, Fraction(0)) - coeff * xv
                if nv == 0:
                    acc.pop(k, None)
                else:
                    acc[k] = nv
        sol[piv_c] = {k: v / piv_v for k, v in acc.items() if v != 0}
    return sol


def _solve_Q_linear(A: Sequence[Sequence[int | Fraction]], rhs: Sequence[int | Fraction]) -> tuple[Fraction, ...]:
    """Solve nonsingular square linear system A * x == rhs exactly over Q."""
    n = len(A)
    if n == 0 or len(rhs) != n or any(len(row) != n for row in A):
        raise ValueError("Square matrix and matching rhs vector required")
    aug = [[_Q(A[i][j]) for j in range(n)] + [_Q(rhs[i])] for i in range(n)]
    R, pivs = rref_Q(aug)
    if len(pivs) != n or pivs[-1] != n - 1:
        raise ValueError("Linear system is singular over Q")
    return tuple(R[i][n] for i in range(n))


def _poly_trim_Q(coeffs: Sequence[int | Fraction]) -> list[Fraction]:
    out = [_Q(v) for v in coeffs]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out if out else [Fraction(0)]


def _poly_add_Q(a: Sequence[Fraction], b: Sequence[Fraction]) -> list[Fraction]:
    n = max(len(a), len(b))
    res = [
        (a[i] if i < len(a) else Fraction(0)) + (b[i] if i < len(b) else Fraction(0))
        for i in range(n)
    ]
    return _poly_trim_Q(res)


def _poly_mul_Q(a: Sequence[Fraction], b: Sequence[Fraction]) -> list[Fraction]:
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj != 0:
                res[i + j] += ai * bj
    return _poly_trim_Q(res)


def _poly_deriv_Q(p: Sequence[int | Fraction]) -> list[Fraction]:
    return _poly_trim_Q([i * _Q(p[i]) for i in range(1, len(p))])


def _poly_eval_Q(p: Sequence[int | Fraction], x: int | Fraction) -> Fraction:
    acc = Fraction(0)
    x = _Q(x)
    for c in reversed(p):
        acc = acc * x + _Q(c)
    return acc


def _poly_divmod_Q(a: Sequence[int | Fraction], b: Sequence[int | Fraction]) -> tuple[list[Fraction], list[Fraction]]:
    r, d = _poly_trim_Q(a), _poly_trim_Q(b)
    if d == [0]:
        raise ZeroDivisionError("Polynomial division by zero")
    if len(r) < len(d):
        return [Fraction(0)], r
    q = [Fraction(0)] * (len(r) - len(d) + 1)
    while len(r) >= len(d) and r != [0]:
        j = len(r) - len(d)
        q[j] = r[-1] / d[-1]
        for i, c in enumerate(d):
            r[i+j] -= q[j] * c
        r = _poly_trim_Q(r)
    return _poly_trim_Q(q), r


def _poly_gcd_Q(a: Sequence[int | Fraction], b: Sequence[int | Fraction]) -> list[Fraction]:
    a, b = _poly_trim_Q(a), _poly_trim_Q(b)
    while b != [0]:
        _, rem = _poly_divmod_Q(a, b)
        a, b = b, rem
    return [c / a[-1] for c in a] if a[-1] else a


def _poly_sturm_profile_Q(poly: Sequence[int | Fraction], a=None, b=None) -> dict[str, Any]:
    """Distinct roots with explicit endpoints, or all real roots when both bounds are absent."""
    P = _poly_trim_Q(poly)
    if P == [0]:
        raise ValueError("the zero polynomial has infinitely many real roots")
    if (a is None) != (b is None):
        raise ValueError("provide both interval endpoints or neither")
    if a is not None:
        a, b = _Q(a), _Q(b)
        if a >= b:
            raise ValueError("interval requires a < b")
    g = _poly_gcd_Q(P, _poly_deriv_Q(P))
    sf, _ = _poly_divmod_Q(P, g)
    chain = [sf]
    if len(sf) > 1:
        chain.append(_poly_deriv_Q(sf))
        while len(chain[-1]) > 1:
            _, rem = _poly_divmod_Q(chain[-2], chain[-1])
            if rem == [0]:
                break
            chain.append([-c for c in rem])
    def variations(values):
        signs = [1 if x > 0 else -1 for x in values if x]
        return sum(u != v for u, v in zip(signs, signs[1:]))
    report = {"degree": len(P)-1, "has_multiple_root": len(g) > 1}
    if a is None:
        lo = variations([p[-1] * (-1)**(len(p)-1) for p in chain])
        hi = variations([p[-1] for p in chain])
        return dict(report, distinct_roots_real=lo-hi)
    # Omitting zeros at a root gives the right-hand sign variation;
    # the drop therefore counts (a,b], not (a,b).
    ra, rb = _poly_eval_Q(sf, a) == 0, _poly_eval_Q(sf, b) == 0
    half = variations([_poly_eval_Q(p, a) for p in chain]) - variations([_poly_eval_Q(p, b) for p in chain])
    return dict(report, root_at_a=ra, root_at_b=rb, distinct_roots_half_open=half,
                distinct_roots_open=half-int(rb), distinct_roots_closed=half+int(ra),
                distinct_roots_left_closed=half+int(ra)-int(rb))


def _poly_multiplicity_profile_Q(poly: Sequence[int | Fraction], a=None, b=None, *, first=None) -> dict[str, tuple[int, ...]]:
    """Counts of roots of each actual multiplicity, indexed by multiplicity minus one."""
    P = _poly_trim_Q(poly)
    report = _poly_sturm_profile_Q(P, a, b) if first is None else first
    readings = ({"real": "distinct_roots_real"} if a is None else
                {"open": "distinct_roots_open", "half_open": "distinct_roots_half_open",
                 "closed": "distinct_roots_closed", "left_closed": "distinct_roots_left_closed",
                 "a": "root_at_a", "b": "root_at_b"})
    layers = {name: [int(report[key])] for name, key in readings.items()}
    while len(P) > 1:
        P = _poly_gcd_Q(P, _poly_deriv_Q(P))
        if len(P) <= 1:
            break
        report = _poly_sturm_profile_Q(P, a, b)
        for name, key in readings.items():
            layers[name].append(int(report[key]))
    result = {}
    for name, counts in layers.items():
        # Each gcd removes one from every algebraic multiplicity, so
        # differences of successive counts give the individual orders.
        exact = [x-y for x,y in zip(counts,counts[1:]+[0])]
        while exact and exact[-1] == 0:
            exact.pop()
        result[name] = tuple(exact)
    return result


def _poly_compose_Q(f: Sequence[Fraction], g: Sequence[Fraction]) -> list[Fraction]:
    """Exact polynomial composition f(g(x)) over Q using Horner's scheme."""
    res = [Fraction(0)]
    for coeff in reversed(f):
        res = _poly_add_Q(_poly_mul_Q(res, g), [coeff])
    return _poly_trim_Q(res)


def _solve_Q_opt(
    A: Sequence[Sequence[int | Fraction]],
    b: Sequence[int | Fraction],
) -> list[Fraction] | None:
    """Exact rational linear solver A x = b over Q; returns None if inconsistent."""
    if not A or not A[0]:
        raise ValueError("Linear system matrix must be non-empty")
    m, n = len(A), len(A[0])
    if len(b) != m:
        raise ValueError(f"RHS length {len(b)} does not match row count {m}")
    aug = [[_Q(A[i][j]) for j in range(n)] + [_Q(b[i])] for i in range(m)]
    R, pivs = rref_Q(aug)
    for row in R:
        if all(row[j] == 0 for j in range(n)) and row[n] != 0:
            return None
    x = [Fraction(0)] * n
    for ri, pc in enumerate(pivs):
        if pc < n:
            x[pc] = R[ri][n]
    return x


def _mat_T_exact(A: Sequence[Sequence[Any]]) -> list[list[Any]]:
    if not A:
        return []
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def _mat_vec_Q_exact(
    A: Sequence[Sequence[int | Fraction]],
    v: Sequence[int | Fraction],
) -> list[Fraction]:
    vq = [_Q(x) for x in v]
    return [sum(_Q(row[j]) * vq[j] for j in range(len(vq))) for row in A]


def _dot_Q_exact(u: Sequence[int | Fraction], v: Sequence[int | Fraction]) -> Fraction:
    return sum(_Q(a) * _Q(b) for a, b in zip(u, v))


def _project_colspace_Q(
    A: Sequence[Sequence[int | Fraction]],
    y: Sequence[int | Fraction],
) -> list[Fraction]:
    """Exact Euclidean orthogonal projection of y onto col(A) over Q."""
    if not A or not A[0]:
        return [Fraction(0)] * len(y)
    _, pivs = rref_Q(A)
    if not pivs:
        return [Fraction(0)] * len(y)
    B = [[_Q(A[i][c]) for c in pivs] for i in range(len(A))]
    BT = _mat_T_exact(B)
    G = matmul_Q(BT, B)
    rhs = _mat_vec_Q_exact(BT, y)
    coeffs = _solve_Q_opt(G, rhs)
    if coeffs is None:
        raise RuntimeError("Normal equations unexpectedly inconsistent")
    return _mat_vec_Q_exact(B, coeffs)


def _mobius_int(n: int) -> int:
    n = _exact_int(n)
    if n <= 0:
        raise ValueError("Mobius input must be >= 1")
    if n == 1:
        return 1
    factors = 0
    d = 2
    temp = n
    while d * d <= temp:
        if temp % d == 0:
            temp //= d
            if temp % d == 0:
                return 0
            factors += 1
        d += 1
    if temp > 1:
        factors += 1
    return -1 if (factors % 2 == 1) else 1


def _euler_phi_int(n: int) -> int:
    n = _exact_int(n)
    if n <= 0:
        raise ValueError("Totient modulus must be >= 1")
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)


def _carmichael_lambda_int(n: int) -> int:
    n = _exact_int(n)
    if n <= 0:
        raise ValueError("Modulus must be >= 1")
    units = [a for a in range(1, n) if math.gcd(a, n) == 1]
    if not units:
        return 1
    lam = 1
    for a in units:
        ord_a = 1
        cur = a % n
        while cur != 1:
            cur = (cur * a) % n
            ord_a += 1
        lam = lam * ord_a // math.gcd(lam, ord_a)
    return lam


def _nearest_int_Q(frac: Fraction) -> int:
    """Exact nearest integer to a Fraction (ties rounded toward +infinity, zero floats)."""
    q = _Q(frac)
    return (2 * q.numerator + q.denominator) // (2 * q.denominator)

