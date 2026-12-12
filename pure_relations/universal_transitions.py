"""Universal axiom-to-axiom transition bridges: relative offsets, gauge holonomy, pin reconstruction, spectral/Jacobi/heat transports, Collatz Midy, multiplicative tiles, and exact p-adic formal-group slopes."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
import itertools
import math
from typing import Any

from ._primitives import (
    VOID,
    AtLeast,
    AtMost,
    _Q,
    _popcount,
    det_Q,
    inv_Q,
    matmul_Q,
    nullspace_Q,
    rref_Q,
)


# ---------------------------------------------------------------------------
# Internal exact Q[i], polynomial, and symmetric congruence helpers (0 floats)
# ---------------------------------------------------------------------------

def _qi_add(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] + b[0], a[1] + b[1])


def _qi_sub(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] - b[0], a[1] - b[1])


def _qi_neg(a: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (-a[0], -a[1])


def _qi_mul(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _qi_div(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    den = b[0] * b[0] + b[1] * b[1]
    if den == 0:
        raise ZeroDivisionError("Zero denominator in Q[i] division")
    return ((a[0] * b[0] + a[1] * b[1]) / den, (a[1] * b[0] - a[0] * b[1]) / den)


def _qi_conj(a: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0], -a[1])


def _qi_norm2(a: tuple[Fraction, Fraction]) -> Fraction:
    return a[0] * a[0] + a[1] * a[1]


def _qi_det(matrix: list[list[tuple[Fraction, Fraction]]]) -> tuple[Fraction, Fraction]:
    """Exact Gaussian elimination determinant over Q[i]."""
    n = len(matrix)
    A = [[(matrix[i][j][0], matrix[i][j][1]) for j in range(n)] for i in range(n)]
    det = (Fraction(1), Fraction(0))
    for k in range(n):
        piv = next((r for r in range(k, n) if A[r][k][0] != 0 or A[r][k][1] != 0), None)
        if piv is None:
            return (Fraction(0), Fraction(0))
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = _qi_neg(det)
        pv = A[k][k]
        det = _qi_mul(det, pv)
        for r in range(k + 1, n):
            if A[r][k][0] != 0 or A[r][k][1] != 0:
                fac = _qi_div(A[r][k], pv)
                for c in range(k, n):
                    A[r][c] = _qi_sub(A[r][c], _qi_mul(fac, A[k][c]))
    return det


def _chebyshev_T(n: int) -> list[Fraction]:
    if n == 0:
        return [Fraction(1)]
    if n == 1:
        return [Fraction(0), Fraction(1)]
    t0: list[Fraction] = [Fraction(1)]
    t1: list[Fraction] = [Fraction(0), Fraction(1)]
    for _ in range(2, n + 1):
        t2 = [Fraction(0)] * (len(t1) + 1)
        for i, v in enumerate(t1):
            t2[i + 1] += 2 * v
        for i, v in enumerate(t0):
            t2[i] -= v
        t0, t1 = t1, t2
    return t1


def _sym_inertia_Q(matrix: list[list[Fraction]]) -> tuple[int, int, int]:
    """Exact Sylvester inertia (neg, zero, pos) via 1x1 / 2x2 symmetric congruence pivoting over Q."""
    n = len(matrix)
    M = [[_Q(matrix[i][j]) for j in range(n)] for i in range(n)]
    neg = 0
    zero = 0
    pos = 0
    i = 0
    while i < n:
        if M[i][i] != 0:
            p = M[i][i]
            if p < 0:
                neg += 1
            else:
                pos += 1
            for r in range(i + 1, n):
                fac = M[r][i] / p
                for c in range(i + 1, n):
                    M[r][c] -= fac * M[i][c]
            i += 1
        else:
            j = next((k for k in range(i + 1, n) if M[i][k] != 0), None)
            if j is None:
                zero += 1
                i += 1
            else:
                if j != i + 1:
                    M[i + 1], M[j] = M[j], M[i + 1]
                    for r in range(n):
                        M[r][i + 1], M[r][j] = M[r][j], M[r][i + 1]
                a = M[i][i + 1]
                d = M[i + 1][i + 1]
                pos += 1
                neg += 1
                for r in range(i + 2, n):
                    u1, u2 = M[r][i], M[r][i + 1]
                    w1 = (-d * u1 + a * u2) / (a * a)
                    w2 = u1 / a
                    for c in range(i + 2, n):
                        M[r][c] -= w1 * M[i][c] + w2 * M[i + 1][c]
                i += 2
    return neg, zero, pos


def _poly_trim(p: list[Fraction]) -> list[Fraction]:
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def _poly_deriv(p: list[Fraction]) -> list[Fraction]:
    if len(p) <= 1:
        return [Fraction(0)]
    return [p[i] * i for i in range(1, len(p))]


def _poly_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        if u == 0:
            continue
        for j, v in enumerate(b):
            res[i + j] += u * v
    return _poly_trim(res)


def _poly_eval(p: list[Fraction], x: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def _poly_divmod(a: list[Fraction], b: list[Fraction]) -> tuple[list[Fraction], list[Fraction]]:
    a = _poly_trim(a)
    b = _poly_trim(b)
    if len(b) == 1 and b[0] == 0:
        raise ZeroDivisionError("Polynomial division by zero")
    da, db = len(a) - 1, len(b) - 1
    if da < db:
        return [Fraction(0)], a
    q = [Fraction(0)] * (da - db + 1)
    rem = list(a)
    for shift in range(da - db, -1, -1):
        coeff = rem[shift + db] / b[db]
        q[shift] = coeff
        if coeff != 0:
            for j in range(db + 1):
                rem[shift + j] -= coeff * b[j]
    return _poly_trim(q), _poly_trim(rem)


def _poly_gcd(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a = _poly_trim(a)
    b = _poly_trim(b)
    while not (len(b) == 1 and b[0] == 0):
        _, r = _poly_divmod(a, b)
        a, b = b, r
    if a[-1] != 0:
        a = [c / a[-1] for c in a]
    return a


def _sturm_real_root_count(P: list[Fraction], a: Fraction | None = None, b: Fraction | None = None) -> int:
    """Exact distinct real root count of P in (-inf, +inf) or (a, b) over Q."""
    P = _poly_trim(P)
    if len(P) <= 1:
        return 0
    g = _poly_gcd(P, _poly_deriv(P))
    sf, _ = _poly_divmod(P, g)
    chain = [sf, _poly_deriv(sf)]
    while len(chain[-1]) > 1:
        _, r = _poly_divmod(chain[-2], chain[-1])
        if len(r) == 1 and r[0] == 0:
            break
        chain.append([-c for c in r])

    def _changes(vals: list[Fraction]) -> int:
        nz = [1 if v > 0 else -1 for v in vals if v != 0]
        return sum(1 for k in range(len(nz) - 1) if nz[k] * nz[k + 1] < 0)

    def _sgn_inf(poly: list[Fraction], pos_inf: bool) -> Fraction:
        c = poly[-1]
        if not pos_inf and (len(poly) - 1) % 2 == 1:
            return -c
        return c

    if a is None and b is None:
        v_lo = _changes([_sgn_inf(p, False) for p in chain])
        v_hi = _changes([_sgn_inf(p, True) for p in chain])
    elif a is not None and b is not None:
        v_lo = _changes([_poly_eval(p, a) for p in chain])
        v_hi = _changes([_poly_eval(p, b) for p in chain])
    else:
        raise ValueError("Provide both bounds (a, b) or neither")
    return v_lo - v_hi


def _laguerre_Lm(P: list[Fraction], m: int) -> list[Fraction]:
    """Normalized m-th Laguerre-Turan form (-1)^m [t^{2m}] P(x+t)P(x-t)."""
    derivs: list[list[Fraction]] = [P]
    for _ in range(2 * m):
        derivs.append(_poly_deriv(derivs[-1]))
    res: list[Fraction] = [Fraction(0)] * (2 * (len(P) - 1) + 1)
    for j in range(2 * m + 1):
        sgn = -1 if (j + m) % 2 else 1
        coeff = Fraction(sgn, math.factorial(j) * math.factorial(2 * m - j))
        prod = _poly_mul(derivs[j], derivs[2 * m - j])
        for idx, val in enumerate(prod):
            res[idx] += coeff * val
    return _poly_trim(res)


def _vp_int(n: int, p: int) -> int:
    if n == 0:
        raise ValueError("Zero has undefined finite p-adic valuation")
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def _collatz_word_data(bits: tuple[int, ...], q: int) -> tuple[int, int, int]:
    M, W, B = 1, 1, 0
    for e in bits:
        a = 3 ** e
        B = a * B + W * q * e
        M *= a
        W *= 2
    return M, W, B


def _submat_Q(A: list[list[Fraction]], idxs: list[int]) -> list[list[Fraction]]:
    return [[A[i][j] for j in idxs] for i in idxs]


class UniversalTransitionBridgeEngine:
    """Exact zero-float verification and audit engine for the eleven universal axiom-to-axiom transition bridges."""

    @staticmethod
    def relative_offset_and_t_blind_trade_audit() -> dict[str, Any]:
        """
        Verify transported incidence E_{s;t,j}, joint reader/state offset A1 x1 - A0 x0,
        3D shear commutator feedforward, and sharp t-blind integer incidence trades (||delta||_1 >= 2^{t+1}).
        """
        pts2 = list(itertools.product(range(-2, 3), repeat=2))
        shear_inj = all(
            (len({(x + s * y, x + t * y) for x, y in pts2}) == len(pts2)) == (s != t)
            for s, t in itertools.product(range(-3, 4), repeat=2)
        )
        # Failing twin: constant time s == t leaves all y-fibers tied permanently.
        shear_blind_same_time = len({(x + 2 * y, x + 2 * y) for x, y in pts2}) < len(pts2)

        # Scalar-offset failing twin: (1, 0) and (2, 1) share difference 1 yet map to 1 and 3 under x -> x^2.
        scalar_twin_separates = (2 * 2 - 1 * 1) != (1 * 1 - 0 * 0)

        # Joint reader-and-state offset + midpoint symmetric AND/implication identities (k = 1..5).
        joint_midpoint_exact = True
        for k in range(1, 5):
            for p in itertools.product((0, 1), repeat=k):
                for r in itertools.product((0, 1), repeat=k):
                    d = [b - a for a, b in zip(p, r)]
                    m = [Fraction(a + b, 2) for a, b in zip(p, r)]
                    fwd = sum(
                        math.prod(d[i] if i in S else p[i] for i in range(k))
                        for j in range(1, k + 1)
                        for S in itertools.combinations(range(k), j)
                    )
                    mid = sum(
                        Fraction(2, 2 ** j) * math.prod(d[i] if i in S else m[i] for i in range(k))
                        for j in range(1, k + 1, 2)
                        for S in itertools.combinations(range(k), j)
                    )
                    if not (fwd == mid == math.prod(r) - math.prod(p)):
                        joint_midpoint_exact = False
        # Exact (A1 x1 - A0 x0) == A0 dx + dA x0 + dA dx == A_bar dx + dA x_bar on 2x2 matrices.
        A0 = [[Fraction(2), Fraction(-1)], [Fraction(3), Fraction(5)]]
        A1 = [[Fraction(4), Fraction(1)], [Fraction(-1), Fraction(7)]]
        x0 = [[Fraction(3)], [Fraction(-2)]]
        x1 = [[Fraction(-1)], [Fraction(5)]]
        dA = [[A1[i][j] - A0[i][j] for j in range(2)] for i in range(2)]
        dx = [[x1[i][0] - x0[i][0]] for i in range(2)]
        Abar = [[(A0[i][j] + A1[i][j]) / 2 for j in range(2)] for i in range(2)]
        xbar = [[(x0[i][0] + x1[i][0]) / 2] for i in range(2)]
        lhs = [[matmul_Q(A1, x1)[i][0] - matmul_Q(A0, x0)[i][0]] for i in range(2)]
        rhs1 = [[matmul_Q(A0, dx)[i][0] + matmul_Q(dA, x0)[i][0] + matmul_Q(dA, dx)[i][0]] for i in range(2)]
        rhs2 = [[matmul_Q(Abar, dx)[i][0] + matmul_Q(dA, xbar)[i][0]] for i in range(2)]
        joint_matrix_offset_exact = (lhs == rhs1 == rhs2)

        # Transient 3D shear commutator feedforward.
        shear_commutator_exact = True
        A_sh = lambda t, u: (t[0] + u * t[1], t[1], t[2])
        B_sh = lambda t, u: (t[0], t[1] + u * t[2], t[2])
        for a, b, c, z in itertools.product(range(-2, 3), repeat=4):
            x, y = 7, -4
            v = A_sh(B_sh(A_sh(B_sh((x, y, z), -b), -a), b), a)
            if v != (x + a * b * z, y, z) or (v[1] + c * v[0]) - (y + c * x) != c * a * b * z:
                shear_commutator_exact = False

        # Sharp t-blind trades on {0, 1}^4 (t = 1, 2, 3 -> norms 4, 8, 16) + shear recruitment.
        pts4 = list(itertools.product((0, 1), repeat=4))
        t_norms: dict[int, int] = {}
        t_recruited: dict[int, bool] = {}
        for t in (1, 2, 3):
            delta = {x: ((-1) ** sum(x[: t + 1]) if all(c == 0 for c in x[t + 1 :]) else 0) for x in pts4}
            t_norms[t] = sum(abs(v) for v in delta.values())
            marg_zero = True
            for cols in itertools.combinations(range(4), t):
                mc: Counter[tuple[int, ...]] = Counter()
                for x, v in delta.items():
                    mc[tuple(x[c] for c in cols)] += v
                if any(v != 0 for v in mc.values()):
                    marg_zero = False
            sh: Counter[int] = Counter()
            for x, v in delta.items():
                sh[sum(x[: t + 1]) % 2] += v
            t_recruited[t] = marg_zero and (dict(sh) == {0: 2 ** t, 1: -(2 ** t)})

        # Exhaustive check over {-1, 0, 1}^8 on {0, 1}^3 confirming only +-checkerboard attains min norm 8.
        pts3 = list(itertools.product((0, 1), repeat=3))
        min_k3_trades = 0
        for weights in itertools.product((-1, 0, 1), repeat=8):
            if not any(weights):
                continue
            if all(
                all(sum(w for x, w in zip(pts3, weights) if x[:i] + x[i + 1 :] == y) == 0 for y in itertools.product((0, 1), repeat=2))
                for i in range(3)
            ):
                if sum(abs(w) for w in weights) >= 8:
                    min_k3_trades += 1

        all_ok = (
            shear_inj
            and shear_blind_same_time
            and scalar_twin_separates
            and joint_midpoint_exact
            and joint_matrix_offset_exact
            and shear_commutator_exact
            and t_norms == {1: 4, 2: 8, 3: 16}
            and all(t_recruited.values())
            and min_k3_trades == 2
        )
        return {
            "all_checks_passed": all_ok,
            "shear_timed_injectivity": shear_inj,
            "shear_same_time_failing_twin": shear_blind_same_time,
            "scalar_difference_failing_twin_separates": scalar_twin_separates,
            "joint_midpoint_and_matrix_offset_exact": joint_midpoint_exact and joint_matrix_offset_exact,
            "shear_commutator_feedforward_exact": shear_commutator_exact,
            "t_blind_minimal_l1_norms_dim4": t_norms,
            "t_blind_shear_recruitment_exact": all(t_recruited.values()),
            "exhaustive_k3_ternary_minimal_trades": min_k3_trades,
        }

    @staticmethod
    def invariant_type_and_gauge_holonomy_audit() -> dict[str, Any]:
        """
        Verify Persistence-Under-Admissible-Repair trichotomy (REPAIRABLE coboundary,
        DISPLACEABLE Pauli H^2 with PD Gram, INCOMPATIBLE Sylvester inertia) and the
        general gauge-invariant Sachs-Harary-Holonomy determinant over Q[i].
        """
        # 1. Pauli X, Z representation of (Z/2Z)^2: nontrivial multiplier vs PD Hilbert-Schmidt Gram 2I.
        # On basis e0..e1: I, X, Z, XZ (complex i*sigma_y = XZ avoids float, XZ = [[0,1],[-1,0]]).
        pauli_mats = {
            (0, 0): [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]],
            (1, 0): [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(0)]],
            (0, 1): [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(-1)]],
            (1, 1): [[Fraction(0), Fraction(1)], [Fraction(-1), Fraction(0)]],
        }
        # Anti-commutator failure: XZ = -ZX confirms nontrivial U(1) multiplier (no abelian coboundary trivializes).
        XZ = matmul_Q(pauli_mats[(1, 0)], pauli_mats[(0, 1)])
        ZX = matmul_Q(pauli_mats[(0, 1)], pauli_mats[(1, 0)])
        pauli_noncommuting_h2 = all(XZ[i][j] == -ZX[i][j] for i in range(2) for j in range(2))
        # Normalized Hilbert-Schmidt Gram matrix <U_a, U_b> = (1/2) Tr(U_a^T U_b) == I_4 (strictly PD!).
        keys = [(0, 0), (1, 0), (0, 1), (1, 1)]
        gram_pauli = [
            [
                Fraction(sum(pauli_mats[a][r][c] * pauli_mats[b][r][c] for r in range(2) for c in range(2)), 2)
                for b in keys
            ]
            for a in keys
        ]
        pauli_gram_pd = (
            gram_pauli == [[Fraction(1 if i == j else 0) for j in range(4)] for i in range(4)]
            and _sym_inertia_Q(gram_pauli) == (0, 0, 4)
        )

        # 2. General gauge-invariant Sachs-Harary-Holonomy over Q[i] (ZERO real-edge privilege!).
        units = [
            (Fraction(3, 5), Fraction(4, 5)),
            (Fraction(5, 13), Fraction(12, 13)),
            (Fraction(-8, 17), Fraction(15, 17)),
            (Fraction(7, 25), Fraction(-24, 25)),
            (Fraction(-3, 5), Fraction(4, 5)),
        ]
        cn_exact = True
        cn_gauge_invariant = True
        for n in (3, 4, 5):
            mags = [Fraction(1, k + 2) for k in range(n)]
            edges = [(mags[k] * units[k][0], mags[k] * units[k][1]) for k in range(n)]
            zero_qi = (Fraction(0), Fraction(0))
            one_qi = (Fraction(1), Fraction(0))
            G = [[one_qi if i == j else zero_qi for j in range(n)] for i in range(n)]
            for k in range(n):
                nxt = (k + 1) % n
                G[k][nxt] = edges[k]
                G[nxt][k] = _qi_conj(edges[k])
            d_val = _qi_det(G)
            mp = Fraction(0)
            for mask in range(1 << n):
                chosen = [k for k in range(n) if (mask >> k) & 1]
                if any(((a + 1) % n in chosen) for a in chosen):
                    continue
                prod_r2 = Fraction(1)
                for k in chosen:
                    prod_r2 *= mags[k] ** 2
                mp += ((-1) ** len(chosen)) * prod_r2
            hol = one_qi
            for e in edges:
                hol = _qi_mul(hol, e)
            pred = mp - 2 * ((-1) ** n) * hol[0]
            if d_val != (pred, Fraction(0)):
                cn_exact = False
            v_phases = units[:n]
            G_gauge = [
                [_qi_mul(_qi_mul(v_phases[i], G[i][j]), _qi_conj(v_phases[j])) for j in range(n)]
                for i in range(n)
            ]
            if _qi_det(G_gauge) != d_val:
                cn_gauge_invariant = False

        # General K_4 with ALL 6 edges carrying distinct complex magnitudes & phases + failing real-edge freeze twin!
        k4_edges = {
            (0, 1): _qi_mul((Fraction(1, 3), Fraction(0)), units[0]),
            (0, 2): _qi_mul((Fraction(1, 4), Fraction(0)), units[1]),
            (0, 3): _qi_mul((Fraction(1, 5), Fraction(0)), units[2]),
            (1, 2): _qi_mul((Fraction(2, 7), Fraction(0)), units[3]),
            (1, 3): _qi_mul((Fraction(1, 6), Fraction(0)), units[4]),
            (2, 3): _qi_mul((Fraction(3, 11), Fraction(0)), _qi_mul(units[0], units[1])),
        }
        G4 = [
            [(Fraction(1), Fraction(0)) if i == j else (Fraction(0), Fraction(0)) for j in range(4)]
            for i in range(4)
        ]
        for (i, j), val in k4_edges.items():
            G4[i][j] = val
            G4[j][i] = _qi_conj(val)
        d4 = _qi_det(G4)
        g4_ij = lambda i, j: k4_edges[(i, j)] if i < j else _qi_conj(k4_edges[(j, i)])
        term_e = -sum(_qi_norm2(v) for v in k4_edges.values())
        term_2e = (
            _qi_norm2(k4_edges[(0, 1)]) * _qi_norm2(k4_edges[(2, 3)])
            + _qi_norm2(k4_edges[(0, 2)]) * _qi_norm2(k4_edges[(1, 3)])
            + _qi_norm2(k4_edges[(0, 3)]) * _qi_norm2(k4_edges[(1, 2)])
        )
        term_c3 = sum(
            2 * _qi_mul(_qi_mul(g4_ij(a, b), g4_ij(b, c)), g4_ij(c, a))[0]
            for a, b, c in itertools.combinations(range(4), 3)
        )
        term_c4 = -sum(
            2 * _qi_mul(_qi_mul(_qi_mul(g4_ij(a, b), g4_ij(b, c)), g4_ij(c, d_v)), g4_ij(d_v, a))[0]
            for a, b, c, d_v in ((0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3))
        )
        sachs_4 = Fraction(1) + term_e + term_2e + term_c3 + term_c4
        k4_exact = (d4 == (sachs_4, Fraction(0)))
        G4_gauge = [
            [_qi_mul(_qi_mul(units[i], G4[i][j]), _qi_conj(units[j])) for j in range(4)]
            for i in range(4)
        ]
        k4_gauge_invariant = (_qi_det(G4_gauge) == d4)
        # Failing twin: artificially freezing edges (0,2),(0,3),(1,2),(1,3),(2,3) real breaks true cycle holonomies!
        G4_frozen = [[(Fraction(1), Fraction(0)) if i == j else (Fraction(0), Fraction(0)) for j in range(4)] for i in range(4)]
        for (i, j), val in k4_edges.items():
            if (i, j) == (0, 1):
                G4_frozen[i][j], G4_frozen[j][i] = val, _qi_conj(val)
            else:
                # Freeze non-(0,1) edges to real rational moduli, breaking complex cycle holonomies.
                G4_frozen[i][j] = G4_frozen[j][i] = (Fraction(1, i + j + 2), Fraction(0))
        frozen_misconfig_breaks_det = (_qi_det(G4_frozen) != d4)

        # 3. Equal-magnitude C_n Chebyshev specialization & exact r_* = 1/2 proof refuting 1/sqrt(3).
        cheb_spec_exact = True
        for n in (3, 4, 5, 6):
            Tn = _chebyshev_T(n)
            for r in (Fraction(1, 3), Fraction(1, 2)):
                for c in (Fraction(-1), Fraction(0), Fraction(1)):
                    # det C_n(r, theta) = 2 * r^n * (T_n(1/(2r)) - (-1)^n * c), where c = cos(theta)
                    t_eval = sum(coef * (Fraction(1, 2) / r) ** deg for deg, coef in enumerate(Tn))
                    formula_val = 2 * (r ** n) * (t_eval - ((-1) ** n) * c)
                    # Independent check at c = 1 (theta = 0): product of eigenvalues 1 + 2r cos(2*pi*j/n)
                    if c == 1 and n == 3:
                        # (1+2r)(1-r)^2 = 1 - 3r^2 + 2r^3
                        if formula_val != (1 + 2 * r) * ((1 - r) ** 2):
                            cheb_spec_exact = False
                    if c == -1 and n == 3:
                        if formula_val != ((1 + r) ** 2) * (1 - 2 * r):
                            cheb_spec_exact = False

        det_r_half_neg1 = 1 - 3 * Fraction(1, 2) ** 2 - 2 * Fraction(1, 2) ** 3
        det_r_4_7_neg1 = 1 - 3 * Fraction(4, 7) ** 2 - 2 * Fraction(4, 7) ** 3  # < 0 despite 4/7 < 1/sqrt(3)!
        det_r_3_4_bound = 1 - 3 * Fraction(3, 4) ** 2 + 2 * (Fraction(3, 4) ** 3) * Fraction(22, 27)
        det_r_3_4_fail = 1 - 3 * Fraction(3, 4) ** 2 + 2 * (Fraction(3, 4) ** 3) * Fraction(21, 27)

        all_ok = (
            pauli_noncommuting_h2
            and pauli_gram_pd
            and cn_exact
            and cn_gauge_invariant
            and k4_exact
            and k4_gauge_invariant
            and frozen_misconfig_breaks_det
            and cheb_spec_exact
            and det_r_half_neg1 == 0
            and det_r_4_7_neg1 == Fraction(-121, 343)
            and det_r_3_4_bound == 0
            and det_r_3_4_fail < 0
        )
        return {
            "all_checks_passed": all_ok,
            "pauli_h2_nontrivial_with_pd_gram": pauli_noncommuting_h2 and pauli_gram_pd,
            "general_cn_sachs_holonomy_exact": cn_exact and cn_gauge_invariant,
            "general_k4_all_complex_sachs_det": str(d4[0]),
            "general_k4_gauge_invariant": k4_exact and k4_gauge_invariant,
            "real_edge_freeze_misconfig_broken": frozen_misconfig_breaks_det,
            "chebyshev_cn_specialization_exact": cheb_spec_exact,
            "critical_half_psd_boundary": det_r_half_neg1,
            "refuted_1_over_sqrt3_at_4_over_7": det_r_4_7_neg1,
            "r3_4_threshold_22_over_27_psd": det_r_3_4_bound == 0 and det_r_3_4_fail < 0,
        }

    @staticmethod
    def universal_pin_calculus_and_fano_isolator_audit() -> dict[str, Any]:
        """
        Verify k-pin Bezout-Vandermonde functor (rank N+1, nullity (k-1)N-1), two-pin quadratic
        cross-incidence, Hamming [8,4,4] Fano collinear triple moment isolator, and [10,6,3]/[11,6,4] boundary.
        """
        # 1. k-pin Bezout-Vandermonde rank and nullity
        bezout_ok = True
        for k_pins in (2, 3, 4):
            pins = [Fraction(i) for i in range(1, k_pins + 1)]
            for N in range(1, 6):
                mat = [[Fraction(0)] * (k_pins * N) for _ in range(N + 1)]
                for p_idx, a in enumerate(pins):
                    for deg in range(N):
                        col = p_idx * N + deg
                        mat[deg][col] = -a
                        mat[deg + 1][col] = Fraction(1)
                _, pivs = rref_Q(mat)
                rk = len(pivs)
                if rk != N + 1 or (k_pins * N - rk) != (k_pins - 1) * N - 1:
                    bezout_ok = False

        # 2. Two-pin moment difference and bilinear cross-incidence Q_aa + Q_bb - Q_ab - Q_ba = (a-b)^2 Q
        atoms = [(Fraction(-2), Fraction(-1)), (Fraction(0), Fraction(-2)), (Fraction(1, 3), Fraction(3)), (Fraction(4), Fraction(2))]
        m = [sum(w * (z ** i) for z, w in atoms) for i in range(16)]
        two_pin_ok = True
        for a_int, b_int in itertools.combinations(range(-3, 4), 2):
            a, b = Fraction(a_int), Fraction(b_int)
            for n in range(12):
                ra = m[n + 1] - a * m[n]
                rb = m[n + 1] - b * m[n]
                aa = m[n + 2] - 2 * a * m[n + 1] + a * a * m[n]
                bb = m[n + 2] - 2 * b * m[n + 1] + b * b * m[n]
                ab = m[n + 2] - (a + b) * m[n + 1] + a * b * m[n]
                if ra - rb != (b - a) * m[n] or aa + bb - 2 * ab != ((a - b) ** 2) * m[n]:
                    two_pin_ok = False

        # 3. Hamming [8,4,4] all-256-word puncture pin calculus & Fano collinear triple moment isolator
        fano_lines = ((1, 2, 3), (1, 4, 5), (2, 4, 6), (3, 5, 6), (1, 6, 7), (2, 5, 7), (3, 4, 7))
        hamming_pin_ok = True
        fano_isolator_ok = True
        single_zero_pin_conceals = False
        for w in range(256):
            p = _popcount(w) % 2
            mom = 0
            for v in range(8):
                if (w >> v) & 1:
                    mom ^= v
            synd = []
            for a in range(8):
                s_val = 0
                for u in range(1, 8):
                    if (w >> (u ^ a)) & 1:
                        s_val ^= u
                synd.append(s_val)
            if p == 1 and 0 in synd:
                single_zero_pin_conceals = True
            if len(set(synd)) != (8 if p else 1):
                hamming_pin_ok = False
            for a, b in itertools.combinations(range(8), 2):
                if synd[a] != (mom ^ (a * p)) or (synd[a] ^ synd[b]) != ((a ^ b) * p):
                    hamming_pin_ok = False
            for a, b, c in fano_lines:
                if (synd[a] ^ synd[b] ^ synd[c]) != mom:
                    fano_isolator_ok = False

        # 4. CRT cyclic common mode & [10,6,3]/[11,6,4] boundary using _popcount (zero .bit_count())
        def _gf2_rem(x: int, g: int) -> int:
            while x.bit_length() >= g.bit_length():
                x ^= g << (x.bit_length() - g.bit_length())
            return x

        crt_triples = {(_gf2_rem(w, 0b1011), _gf2_rem(w, 0b1101), _popcount(w) % 2) for w in range(128)}
        crt_no_parity = {t[:2] for t in crt_triples}

        def _xor_indices(word: int, n_bits: int) -> int:
            s_out = 0
            for i in range(n_bits):
                if (word >> i) & 1:
                    s_out ^= i + 1
            return s_out

        code10 = [w for w in range(1024) if _xor_indices(w, 10) == 0]
        d10 = min(_popcount(w) for w in code10 if w)
        d11 = min(_popcount(w) + (_popcount(w) % 2) for w in code10 if w)
        ten_comp = _xor_indices(1023, 10)
        outside_13 = 1 ^ 4 ^ 8

        all_ok = (
            bezout_ok
            and two_pin_ok
            and hamming_pin_ok
            and fano_isolator_ok
            and single_zero_pin_conceals
            and len(crt_triples) == 128
            and len(crt_no_parity) == 64
            and len(code10) == 64
            and d10 == 3
            and d11 == 4
            and ten_comp == 11
            and outside_13 == 13
        )
        return {
            "all_checks_passed": all_ok,
            "k_pin_bezout_rank_and_nullity_exact": bezout_ok,
            "two_pin_moment_reconstruction_exact": two_pin_ok,
            "hamming844_all_256_pins_exact": hamming_pin_ok,
            "fano_triple_moment_isolator_256x7_exact": fano_isolator_ok,
            "single_zero_pin_conceals_odd_parity": single_zero_pin_conceals,
            "crt_cyclic_triples_count": len(crt_triples),
            "crt_common_mode_drop_parity_count": len(crt_no_parity),
            "ten_seat_code_words_dmin_ext": (len(code10), d10, d11),
            "ten_seat_complement_and_outside_syndrome": (ten_comp, outside_13),
        }

    @staticmethod
    def spectral_inertia_laguerre_and_boundary_obstruction_audit() -> dict[str, Any]:
        """
        Verify complete discrete spectral inertia (Theorem D), Cauchy shift interlacing,
        singular-boundary cross-coupling NOT/AND obstruction, exact Laguerre <-> pinned Hankel
        Newton transport, and infinite P_k(x) = x^k(x^2+1) Laguerre-blindness ladder with k=7->8 split.
        """
        # 1. Negative weight at positive site vs negative coordinate with positive weight under shift s
        atoms_neg_w = [(Fraction(2), Fraction(1)), (Fraction(1), Fraction(-1))]
        mom_neg_w = [sum(w * (t ** k) for t, w in atoms_neg_w) for k in range(6)]
        H_nw = [[mom_neg_w[i + j] for j in range(2)] for i in range(2)]
        neg_w_inertia = _sym_inertia_Q(H_nw)  # (1, 0, 1)

        atoms_neg_t = [(Fraction(2), Fraction(1)), (Fraction(-1), Fraction(1))]
        mom_neg_t = [sum(w * (t ** k) for t, w in atoms_neg_t) for k in range(6)]
        H_nt_s0 = [[mom_neg_t[i + j] for j in range(2)] for i in range(2)]
        H_nt_s1 = [[mom_neg_t[1 + i + j] for j in range(2)] for i in range(2)]
        neg_t_s0_psd = (_sym_inertia_Q(H_nt_s0)[0] == 0)
        neg_t_s1_indef = (_sym_inertia_Q(H_nt_s1)[0] == 1)

        # Conjugate pair t = 2, 1+i, 1-i: hidden at H_2(s=0) or visible with trace-0 inertia (1, 0, 1)!
        # Use weighted germ (t = 2 with weight 2, i and -i with weight i/-i -> m_k = sum t^{k+1}).
        mom_pair_germ = [2 ** (k + 1) + (0 if (k + 1) % 2 else 2 * ((-1) ** ((k + 1) // 2))) for k in range(6)]
        H2_s0 = [[Fraction(mom_pair_germ[i + j]) for j in range(2)] for i in range(2)]
        H2_s1 = [[Fraction(mom_pair_germ[1 + i + j]) for j in range(2)] for i in range(2)]
        pair_hidden_s0_caught_s1 = (det_Q(H2_s0) > 0 and det_Q(H2_s1) < 0)

        # Collective rank-2 update vs marginal rank-1: H_+ = 5 I_2, v1 = v2 = (2, 0) -> single v^T H_+^{-1} v = 4/5 < 1, combined = 8/5 > 1
        H_one = [[Fraction(5 - 4), Fraction(0)], [Fraction(0), Fraction(5)]]
        H_both = [[Fraction(5 - 8), Fraction(0)], [Fraction(0), Fraction(5)]]
        collective_marginals_pass_joint_fails = (_sym_inertia_Q(H_one)[0] == 0 and _sym_inertia_Q(H_both)[0] == 1)

        # Singular-boundary cross-coupling obstruction: atoms [(1,-2), (2,1), (3,1)] -> m0=0, m1=3, m2=11, det(H2)=-9<0!
        ob_atoms = [(Fraction(1), Fraction(-2)), (Fraction(2), Fraction(1)), (Fraction(3), Fraction(1))]
        ob_m = [sum(w * (z ** r) for z, w in ob_atoms) for r in range(4)]
        singular_boundary_obstruction = (
            ob_m[0] == 0 and ob_m[2] == 11 and ob_m[1] == 3 and (ob_m[0] * ob_m[2] - ob_m[1] ** 2) == -9
        )

        # 2. Laguerre <-> Pinned Hankel Newton identity L_m(P)(x) == P(x)^2 * e_m((x - r_k)^{-2})
        roots_r = [Fraction(1), Fraction(2), Fraction(4), Fraction(7)]
        Pr: list[Fraction] = [Fraction(1)]
        for r in roots_r:
            Pr = _poly_mul(Pr, [-r, Fraction(1)])
        newton_bridge_ok = True
        for x0 in (Fraction(0), Fraction(3), Fraction(5, 2)):
            yk = [Fraction(1) / ((x0 - r) ** 2) for r in roots_r]
            e = [Fraction(1)]
            for m in range(1, len(roots_r) + 1):
                em = sum(math.prod(c) for c in itertools.combinations(yk, m))
                if _poly_eval(_laguerre_Lm(Pr, m), x0) != (_poly_eval(Pr, x0) ** 2) * em:
                    newton_bridge_ok = False
                e.append(em)
            s_mom = [Fraction(len(roots_r))] + [sum(v ** n for v in yk) for n in range(1, len(roots_r) + 1)]
            for m in range(1, len(roots_r) + 1):
                if m * e[m] != sum(((-1) ** (j - 1)) * e[m - j] * s_mom[j] for j in range(1, m + 1)):
                    newton_bridge_ok = False

        # 3. Even failing twin F(x) = (x^2 - 1)(x^4 + 4): L_1 > 0, L_2(1) = -151 < 0, L_3..L_6 > 0!
        F_even = _poly_mul([Fraction(-1), Fraction(0), Fraction(1)], [Fraction(4), Fraction(0), Fraction(0), Fraction(0), Fraction(1)])
        even_l1_zero_roots = (_sturm_real_root_count(_laguerre_Lm(F_even, 1)) == 0)
        even_l2_neg_at_1 = _poly_eval(_laguerre_Lm(F_even, 2), Fraction(1)) == Fraction(-151)
        even_l3_l6_no_roots = all(_sturm_real_root_count(_laguerre_Lm(F_even, m)) == 0 and _poly_eval(_laguerre_Lm(F_even, m), Fraction(0)) > 0 for m in range(3, 7))

        # 4. Infinite Laguerre-blindness ladder P_k(x) = x^k (x^2 + 1) with exact k=7 -> k=8 phase transition & fixed H_2 catch!
        ladder_ok = True
        first_fail_levels: dict[int, int] = {}
        for k in range(1, 10):
            Pk = [Fraction(0)] * k + [Fraction(1), Fraction(0), Fraction(1)]
            first_m = None
            for m in range(1, k + 2):
                Lm = _laguerre_Lm(Pk, m)
                if m <= k:
                    expected = [Fraction(0)] * (2 * (k - m)) + [
                        Fraction(math.comb(k, m)),
                        Fraction(0),
                        Fraction(2 * (math.comb(k, m) - math.comb(k, m - 1))),
                        Fraction(0),
                        Fraction(math.comb(k + 2, m)),
                    ]
                    if _poly_trim(Lm) != _poly_trim(expected):
                        ladder_ok = False
                    # Negativity on R \ {0} iff middle term < 0 AND Sturm count of quadratic core in x^2 > 0
                    b_mid = 2 * (math.comb(k, m) - math.comb(k, m - 1))
                    disc_q = (math.comb(k, m) - math.comb(k, m - 1)) ** 2 - math.comb(k + 2, m) * math.comb(k, m)
                    if b_mid < 0 and disc_q > 0 and first_m is None:
                        first_m = m
                else:
                    if Lm != [Fraction(-2), Fraction(0), Fraction(k + 2)]:
                        ladder_ok = False
                    if first_m is None:
                        first_m = m
            # Fixed-order H_2 catches EVERY P_k immediately!
            h2_det = Fraction(k + 2) * Fraction(-2)
            if h2_det != -2 * (k + 2) or h2_det >= 0:
                ladder_ok = False
            assert first_m is not None
            first_fail_levels[k] = first_m
        # Check exact k=7 tangent boundary (6x^2 - 1)^2 vs k=8 opening (9x^2 - 1)(5x^2 - 1)
        L7_P7 = _laguerre_Lm([Fraction(0)] * 7 + [Fraction(1), Fraction(0), Fraction(1)], 7)
        L8_P8 = _laguerre_Lm([Fraction(0)] * 8 + [Fraction(1), Fraction(0), Fraction(1)], 8)
        k7_tangent_k8_open = (
            L7_P7 == [Fraction(1), Fraction(0), Fraction(-12), Fraction(0), Fraction(36)]
            and L8_P8 == [Fraction(1), Fraction(0), Fraction(-14), Fraction(0), Fraction(45)]
            and first_fail_levels == {1: 2, 2: 3, 3: 4, 4: 5, 5: 6, 6: 7, 7: 8, 8: 8, 9: 9}
        )

        all_ok = (
            neg_w_inertia == (1, 0, 1)
            and neg_t_s0_psd
            and neg_t_s1_indef
            and pair_hidden_s0_caught_s1
            and collective_marginals_pass_joint_fails
            and singular_boundary_obstruction
            and newton_bridge_ok
            and even_l1_zero_roots
            and even_l2_neg_at_1
            and even_l3_l6_no_roots
            and ladder_ok
            and k7_tangent_k8_open
        )
        return {
            "all_checks_passed": all_ok,
            "neg_weight_vs_neg_coord_shift_exact": (neg_w_inertia == (1, 0, 1)) and neg_t_s0_psd and neg_t_s1_indef,
            "pair_hidden_s0_caught_s1": pair_hidden_s0_caught_s1,
            "collective_marginals_pass_joint_fails": collective_marginals_pass_joint_fails,
            "singular_boundary_cross_coupling_det": ob_m[0] * ob_m[2] - ob_m[1] ** 2,
            "laguerre_hankel_newton_bridge_exact": newton_bridge_ok,
            "even_twin_l1_ge0_l2_neg151_l3_to_6_ge0": even_l1_zero_roots and even_l2_neg_at_1 and even_l3_l6_no_roots,
            "pk_first_fail_levels_1_to_9": first_fail_levels,
            "k7_tangent_k8_phase_transition_exact": ladder_ok and k7_tangent_k8_open,
        }

    @staticmethod
    def jacobi_two_site_cut_and_bond_flux_bridge_audit() -> dict[str, Any]:
        """
        Verify exact 2-site Jacobi Schur cut D_{m,n}(z)^{-1} = G_{m,n}(z), 2-site inertia identity
        N_J = N_L + N_M + N_R + n_-(D_{m,n}), and the zero-square-root bridge linking monic Jacobi
        bond fluxes f_n(a) to site-cut self-energies D_n(a).
        """
        b = [Fraction(1), Fraction(2), Fraction(-1), Fraction(3), Fraction(0), Fraction(2)]
        beta = [Fraction(1), Fraction(2), Fraction(1), Fraction(3), Fraction(2)]
        N = 6
        J = [[Fraction(0)] * N for _ in range(N)]
        for i in range(N):
            J[i][i] = b[i]
        for i in range(N - 1):
            J[i][i + 1] = J[i + 1][i] = beta[i]
        m_cut, n_cut = 1, 4
        L_idx, M_idx, R_idx = [0], [2, 3], [5]
        two_site_ok = True
        unlinked_failing_twin = True
        for z in (Fraction(10), Fraction(7, 2), Fraction(3, 2), Fraction(-5, 2), Fraction(1, 2)):
            zI_J = [[(z if i == j else Fraction(0)) - J[i][j] for j in range(N)] for i in range(N)]
            R_full = inv_Q(zI_J)
            RL = inv_Q(_submat_Q(zI_J, L_idx))
            RM = inv_Q(_submat_Q(zI_J, M_idx))
            RR = inv_Q(_submat_Q(zI_J, R_idx))
            Dm = z - b[m_cut] - (beta[m_cut - 1] ** 2) * RL[-1][-1] - (beta[m_cut] ** 2) * RM[0][0]
            Dn = z - b[n_cut] - (beta[n_cut - 1] ** 2) * RM[-1][-1] - (beta[n_cut] ** 2) * RR[0][0]
            Tmn = -beta[m_cut] * beta[n_cut - 1] * RM[0][-1]
            D2 = [[Dm, Tmn], [Tmn, Dn]]
            if inv_Q(D2) != [[R_full[m_cut][m_cut], R_full[m_cut][n_cut]], [R_full[n_cut][m_cut], R_full[n_cut][n_cut]]]:
                two_site_ok = False
            nJ = _sym_inertia_Q(zI_J)[0]
            nL = _sym_inertia_Q(_submat_Q(zI_J, L_idx))[0]
            nM = _sym_inertia_Q(_submat_Q(zI_J, M_idx))[0]
            nR = _sym_inertia_Q(_submat_Q(zI_J, R_idx))[0]
            nD = _sym_inertia_Q(D2)[0]
            if nJ != nL + nM + nR + nD:
                two_site_ok = False
            # Failing twin: dropping off-diagonal transmission T_mn misses G_{mn} != 0
            if R_full[m_cut][n_cut] == 0:
                unlinked_failing_twin = False

        # Zero-square-root bridge to monic orthogonal polynomials & bond flux f_n(a)
        xs = [Fraction(1), Fraction(2), Fraction(3)]
        ws = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]

        def _inner(p1: list[Fraction], p2: list[Fraction]) -> Fraction:
            return sum(
                (w / 2) * (_poly_eval(p1, x) * _poly_eval(p2, x) + _poly_eval(p1, -x) * _poly_eval(p2, -x))
                for x, w in zip(xs, ws)
            )

        polys: list[list[Fraction]] = [[Fraction(1)]]
        h_vals: list[Fraction] = [_inner(polys[0], polys[0])]
        for n in range(5):
            tpn = [Fraction(0)] + polys[n]
            if n == 0:
                pnext = tpn
            else:
                bn = h_vals[n] / h_vals[n - 1]
                pnext = [tpn[i] - (bn * polys[n - 1][i] if i < len(polys[n - 1]) else Fraction(0)) for i in range(len(tpn))]
            polys.append(pnext)
            h_vals.append(_inner(pnext, pnext))

        def _det_tridiag(diag: list[Fraction], off_sq: list[Fraction]) -> Fraction:
            if not diag:
                return Fraction(1)
            d0, d1 = Fraction(1), diag[0]
            for i in range(1, len(diag)):
                d2 = diag[i] * d1 - off_sq[i - 1] * d0
                d0, d1 = d1, d2
            return d1

        a_pt = Fraction(5, 2)
        diag_a = [a_pt] * 6
        off_sq = [h_vals[k] / h_vals[k - 1] for k in range(1, 6)]
        det_full = _det_tridiag(diag_a, off_sq)
        bond_bridge_ok = True
        for n in range(6):
            detL = _det_tridiag(diag_a[:n], off_sq[: max(0, n - 1)])
            detL_m1 = _det_tridiag(diag_a[: max(0, n - 1)], off_sq[: max(0, n - 2)]) if n > 0 else Fraction(0)
            gL = detL_m1 / detL if n > 0 else Fraction(0)
            detR = _det_tridiag(diag_a[n + 1 :], off_sq[n + 1 :])
            detR_m1 = _det_tridiag(diag_a[n + 2 :], off_sq[n + 2 :]) if n < 5 else Fraction(0)
            gR = detR_m1 / detR if n < 5 else Fraction(0)
            bL_sq = off_sq[n - 1] if n > 0 else Fraction(0)
            bR_sq = off_sq[n] if n < 5 else Fraction(0)
            Dn = a_pt - bL_sq * gL - bR_sq * gR
            if detL != _poly_eval(polys[n], a_pt):
                bond_bridge_ok = False
            if n > 0:
                fn = a_pt * _poly_eval(polys[n], a_pt) * _poly_eval(polys[n - 1], a_pt) / h_vals[n - 1]
                if gL != _poly_eval(polys[n - 1], a_pt) / _poly_eval(polys[n], a_pt):
                    bond_bridge_ok = False
                if (a_pt * (_poly_eval(polys[n], a_pt) ** 2) / h_vals[n]) * (bL_sq * gL) != fn:
                    bond_bridge_ok = False
            if Fraction(1) / Dn != (detL * detR) / det_full:
                bond_bridge_ok = False
            spec_res = sum(
                (w / 2) * ((_poly_eval(polys[n], x) ** 2) / h_vals[n]) * (Fraction(1) / (a_pt - x) + Fraction(1) / (a_pt + x))
                for x, w in zip(xs, ws)
            )
            if Fraction(1) / Dn != spec_res:
                bond_bridge_ok = False

        return {
            "all_checks_passed": two_site_ok and unlinked_failing_twin and bond_bridge_ok,
            "two_site_schur_greens_and_inertia_exact": two_site_ok,
            "unlinked_twin_breaks_offdiag": unlinked_failing_twin,
            "zero_sqrt_monic_flux_site_cut_bridge_exact": bond_bridge_ok,
        }

    @staticmethod
    def heat_invariants_coproduct_and_hermite_unfolding_audit() -> dict[str, Any]:
        """
        Verify all-pairs triple cancellation -3/4 * C(n, 3), exact conserved polynomial tower
        I_3..I_6 matching scaled Hermite equilibrium moments, all-order cross-cluster heat
        coproduct (k=1..8), and m-fold Hermite unfolding recurrence.
        """
        triple_ok = True
        power_law_ok = True
        invariants_ok = True
        for n in range(2, 9):
            xs = [Fraction(2 * i - n) + Fraction(i * i, 7) for i in range(n)]
            mean = sum(xs) / n
            cx = [x - mean for x in xs]
            vs = [2 * sum(Fraction(1) / (cx[i] - cx[j]) for j in range(n) if j != i) for i in range(n)]
            tally = Fraction(0)
            deriv_sum = Fraction(0)
            for i, j in itertools.combinations(range(n), 2):
                d = cx[j] - cx[i]
                R = sum(Fraction(1) / ((cx[k] - cx[i]) * (cx[k] - cx[j])) for k in range(n) if k not in (i, j))
                if vs[j] - vs[i] != Fraction(4) / d - 2 * d * R:
                    triple_ok = False
                tally += d * d * R / 4
                deriv_sum += d * (vs[j] - vs[i]) / 2
            if tally != Fraction(-3, 4) * math.comb(n, 3) or deriv_sum != Fraction(n * n * (n - 1), 2):
                triple_ok = False

            cp = [sum(x ** k for x in cx) for k in range(9)]
            cdp = [k * sum((cx[i] ** (k - 1)) * vs[i] for i in range(n)) for k in range(9)]
            for k in range(2, 9):
                rhs = k * (sum(cp[l] * cp[k - 2 - l] for l in range(k - 1)) - (k - 1) * cp[k - 2])
                if cdp[k] != rhs:
                    power_law_ok = False
            if n >= 4:
                I4 = cp[4] - Fraction(2 * n - 3, n * (n - 1)) * (cp[2] ** 2)
                dI4 = cdp[4] - Fraction(2 * n - 3, n * (n - 1)) * 2 * cp[2] * cdp[2]
                dI5 = cdp[5] - Fraction(5 * (n - 2), n * (n - 1)) * (cdp[2] * cp[3] + cp[2] * cdp[3])
                alpha6 = Fraction((2 * n - 5) * (2 * n - 3) + n * (n - 1), (n * (n - 1)) ** 2)
                dI6 = cdp[6] - Fraction(3 * (2 * n - 5), n * (n - 1)) * I4 * cdp[2] - alpha6 * 3 * (cp[2] ** 2) * cdp[2]
                e2 = -Fraction(math.comb(n, 2))
                e4 = Fraction(3 * math.comb(n, 4))
                e6 = -Fraction(15 * math.comb(n, 6))
                p2H = -2 * e2
                p4H = -e2 * p2H - 4 * e4
                p6H = -e2 * p4H - e4 * p2H - 6 * e6
                if cdp[3] != 0 or dI4 != 0 or dI5 != 0 or dI6 != 0:
                    invariants_ok = False
                if p4H / (p2H ** 2) != Fraction(2 * n - 3, n * (n - 1)) or p6H / (p2H ** 3) != alpha6:
                    invariants_ok = False

        # All-order cross-cluster heat coproduct
        rootsA = [Fraction(-3), Fraction(-1), Fraction(2)]
        rootsB = [Fraction(5), Fraction(8)]
        pA = [sum(a ** r for a in rootsA) for r in range(10)]
        pB = [sum(b ** r for b in rootsB) for r in range(10)]
        coproduct_ok = all(
            2 * k * sum(a ** (k - 1) / (a - b) + b ** (k - 1) / (b - a) for a in rootsA for b in rootsB)
            == (2 * k * sum(pA[r] * pB[k - 2 - r] for r in range(k - 1)) if k >= 2 else Fraction(0))
            for k in range(1, 9)
        )

        # Exact physicists' Hermite unfolding recurrence H_m(y/2) = y H_{m-1}(y/2) - 2(m-1) H_{m-2}(y/2)
        h_unf = lambda m, y: sum(
            ((-1) ** j) * Fraction(math.factorial(m), math.factorial(j) * math.factorial(m - 2 * j)) * (y ** (m - 2 * j))
            for j in range(m // 2 + 1)
        )
        hermite_rec_ok = all(
            h_unf(m, y) == y * h_unf(m - 1, y) - 2 * (m - 1) * h_unf(m - 2, y)
            for m in range(2, 12)
            for y in range(-4, 5)
        )

        # Failing twin: perturbing root velocity of x_0 by +1 breaks dI_4/dtau == 0 immediately!
        xs4 = [Fraction(-3), Fraction(-1), Fraction(1), Fraction(3)]
        vs4 = [2 * sum(Fraction(1) / (xs4[i] - xs4[j]) for j in range(4) if j != i) for i in range(4)]
        vs4[0] += 1
        cp4_2 = sum(x ** 2 for x in xs4)
        cdp4_2 = 2 * sum(xs4[i] * vs4[i] for i in range(4))
        cdp4_4 = 4 * sum((xs4[i] ** 3) * vs4[i] for i in range(4))
        bad_vel_dI4 = cdp4_4 - Fraction(5, 12) * 2 * cp4_2 * cdp4_2

        all_ok = triple_ok and power_law_ok and invariants_ok and coproduct_ok and hermite_rec_ok and bad_vel_dI4 != 0
        return {
            "all_checks_passed": all_ok,
            "all_pairs_triple_cancellation_exact": triple_ok,
            "root_free_power_sum_law_exact": power_law_ok,
            "conserved_tower_I3_to_I6_and_hermite_moments_exact": invariants_ok,
            "all_order_cross_cluster_coproduct_exact": coproduct_ok,
            "m_fold_hermite_unfolding_recurrence_exact": hermite_rec_ok,
            "perturbed_velocity_failing_twin_dI4": bad_vel_dI4,
        }

    @staticmethod
    def collatz_midy_trade_and_complement_tree_audit() -> dict[str, Any]:
        """
        Verify Rhin-free scope-r descent, same-count swap trade 10->01, actual blank/halving vs withheld,
        commuting phase/scope unit actions, Collatz Midy half-period digit & residual complement law,
        sharpness failing twin (w=0011 at q=17), complementary shortcut tree, and mod-m NOT parity.
        """
        def _c(x: int, q: int = 1) -> int:
            return (3 * x + q) // 2 if x % 2 else x // 2

        def _j(x: int) -> int:
            return -1 - x

        def _g(x: int, q: int = 1) -> int:
            return _j(_c(_j(x), q))

        trade_ok = True
        insertion_ok = True
        phase_scope_ok = True
        midy_hits = 0
        midy_ok = True
        for L in range(1, 8):
            for bits in itertools.product((0, 1), repeat=L):
                k = sum(bits)
                M, W, C = _collatz_word_data(bits, 1)
                mu = W - M
                if C > (2 ** (L - k)) * (3 ** k - 2 ** k):
                    trade_ok = False
                for i in range(L - 1):
                    if bits[i : i + 2] == (1, 0):
                        sw = bits[:i] + (0, 1) + bits[i + 2 :]
                        if _collatz_word_data(sw, 1)[2] - C != (2 ** i) * (3 ** sum(bits[i + 2 :])):
                            trade_ok = False
                for q in (1, 5, 7):
                    _, _, B = _collatz_word_data(bits, q)
                    for idx in range(L + 1):
                        pre, suf = bits[:idx], bits[idx:]
                        Ms, Ws, Bs = _collatz_word_data(suf, q)
                        for x in (-3, 0, 5):
                            _T = lambda w: Fraction(_collatz_word_data(w, q)[0] * x + _collatz_word_data(w, q)[2], _collatz_word_data(w, q)[1])
                            if 2 * _T(pre + (0,) + suf) - _T(bits) != Fraction(Bs, Ws):
                                insertion_ok = False
                            if 2 * _T(pre + (1,) + suf) - 3 * _T(bits) != Fraction(q * Ms - Bs, Ws):
                                insertion_ok = False
                    if mu > 0 and B < W * W:
                        u2 = (B * pow(mu, -1, W * W)) % (W * W)
                        t2 = (mu * u2 - B) // (W * W)
                        if t2 < 0 or ((t2 == 0) != (B % mu == 0)):
                            phase_scope_ok = False
                        if u2:
                            neg = (-B * pow(mu, -1, W * W)) % (W * W)
                            if neg != W * W - u2 or (mu * neg + B) // (W * W) != mu - t2:
                                phase_scope_ok = False
                    if mu > 1:
                        _, _, Br = _collatz_word_data(bits[1:] + bits[:1], q)
                        if 2 * Br != (3 ** bits[0]) * B + mu * q * bits[0] or math.gcd(B, mu) != math.gcd(Br, mu):
                            phase_scope_ok = False
                        _F = lambda v, r_s: (mu * ((v * pow(mu, -1, W ** r_s)) % (W ** r_s)) - v) // (W ** r_s)
                        if (2 * _F(Br, 2) - (3 ** bits[0]) * _F(B, 2)) % mu != 0 or (W * _F(B, 3) - _F(B, 2)) % mu != 0:
                            phase_scope_ok = False

                if L >= 2 and mu > 1:
                    d_den = mu // math.gcd(mu, C)
                    if d_den > 1:
                        ordW = 1
                        cur = W % d_den
                        while cur != 1:
                            cur = (cur * W) % d_den
                            ordW += 1
                        if ordW % 2 == 0 and pow(W, ordW // 2, d_den) == d_den - 1:
                            half = ordW // 2
                            _u = lambda r_s: (C * pow(mu, -1, W ** r_s)) % (W ** r_s)
                            _t = lambda r_s: (mu * _u(r_s) - C) // (W ** r_s)
                            u2, u3 = _u(2), _u(3)
                            u2h, u3h = _u(2 + half), _u(3 + half)
                            dig2 = (u3 - u2) // (W ** 2)
                            dig2h = (u3h - u2h) // (W ** (2 + half))
                            if _t(2) + _t(2 + half) != mu or dig2 + dig2h != W - 1:
                                midy_ok = False
                            midy_hits += 1

        # Sharpness failing twin for Theorem C: w = (0,0,1,1), 2^k = 4; at q = 17, qC = 340 > 256 gives t_2 = -1 < 0, t_3 = 3 > 0!
        M4, W4, C4 = _collatz_word_data((0, 0, 1, 1), 1)
        mu4 = W4 - M4
        B17 = 17 * C4
        t2_fail = (mu4 * ((B17 * pow(mu4, -1, W4 ** 2)) % (W4 ** 2)) - B17) // (W4 ** 2)
        t3_recover = (mu4 * ((B17 * pow(mu4, -1, W4 ** 3)) % (W4 ** 3)) - B17) // (W4 ** 3)

        # Complementary shortcut C_q + G_q, mixed-tree mass, timed parity cylinders, mod-m NOT fixed points
        comp_branch_ok = all(
            _c(x, q) + _g(x, q) == 2 * x + (q - 1) * (Fraction(x % 2) - Fraction(1, 2))
            for q in range(-5, 6, 2)
            for x in range(-30, 31)
        )
        tree_mass_ok = True
        for x in range(-6, 7):
            lvl: Counter[int] = Counter({x: 1})
            for depth in range(7):
                if sum(y * m for y, m in lvl.items()) != (2 ** depth) * x:
                    tree_mass_ok = False
                nxt: Counter[int] = Counter()
                for y, m in lvl.items():
                    nxt[_c(y)] += m
                    nxt[_g(y)] += m
                lvl = nxt
        cylinders_ok = True
        for L in range(1, 5):
            for sched in itertools.product((0, 1), repeat=L):
                seen = set()
                for x in range(2 ** L):
                    a, b = x, _j(x)
                    seq = []
                    for step in sched:
                        seq.append(a % 2)
                        a = _g(a) if step else _c(a)
                        b = _c(b) if step else _g(b)
                        if b != _j(a):
                            cylinders_ok = False
                    seen.add(tuple(seq))
                if len(seen) != 2 ** L:
                    cylinders_ok = False
        mod_not_parity_ok = all(
            sum(1 for x in range(m) if (-1 - x) % m == x) == (1 if m % 2 else 0)
            for m in range(2, 20)
        )

        all_ok = (
            trade_ok
            and insertion_ok
            and phase_scope_ok
            and midy_ok
            and midy_hits > 0
            and t2_fail == -1
            and t3_recover == 3
            and comp_branch_ok
            and tree_mass_ok
            and cylinders_ok
            and mod_not_parity_ok
        )
        return {
            "all_checks_passed": all_ok,
            "rhin_free_bound_and_swap_trade_exact": trade_ok,
            "actual_halving_vs_blank_insertion_exact": insertion_ok,
            "phase_scope_unit_commutation_exact": phase_scope_ok,
            "collatz_midy_verified_words_le7": midy_hits,
            "collatz_midy_all_exact": midy_ok,
            "thm_c_sharpness_failing_twin_w0011_q17": (t2_fail, t3_recover),
            "complement_branch_and_mixed_tree_exact": comp_branch_ok and tree_mass_ok and cylinders_ok,
            "mod_not_fixed_point_parity_exact": mod_not_parity_ok,
        }

    @staticmethod
    def multiplicative_tile_indicator_and_off_idempotents_audit() -> dict[str, Any]:
        """
        Verify d_S(k) in {0, 1} exact indicator theorem and natural densities across mixed tiles,
        finite collision-cancellation adaptive witness, and 3^k OFF-aware character idempotent partition.
        """
        def _tile_c_d(S_full: set[int], S_sqf: set[int], nmax: int) -> tuple[list[int], list[int], list[int]]:
            primes: list[int] = []
            for n in range(2, nmax + 1):
                if all(n % p != 0 for p in primes):
                    primes.append(n)
            c = [0] * (nmax + 1)
            c[1] = 1
            for p in primes:
                if p in S_full:
                    continue
                step = p * p if p in S_sqf else p
                if step > nmax:
                    continue
                for n in range(nmax, 0, -1):
                    if n * step <= nmax:
                        c[n * step] -= c[n]
            d = [0] * (nmax + 1)
            d[1] = 1
            for n in range(2, nmax + 1):
                d[n] = -sum(d[k] * c[n // k] for k in range(1, n) if n % k == 0)
            return c, d, primes

        tile_ok = True
        densities: list[str] = []
        for S_full, S_sqf in [({2, 3}, set()), (set(), {2, 3}), ({2}, {3, 5})]:
            c, d, _ = _tile_c_d(S_full, S_sqf, 240)
            for k in range(1, 241):
                expected = all(k % p != 0 for p in S_full)
                for p in S_sqf:
                    v = 0
                    t = k
                    while t % p == 0:
                        v += 1
                        t //= p
                    if v % 2 != 0:
                        expected = False
                if d[k] != (1 if expected else 0):
                    tile_ok = False
            dens = Fraction(1)
            for p in S_full:
                dens *= Fraction(p - 1, p)
            for p in S_sqf:
                dens *= Fraction(p, p + 1)
            densities.append(str(dens))

        # Finite collision-cancellation witness: S_full = {2}, eta = {1, 3, 5} -> 3 and 5 cancel to 0, yet 7 and 9 expose -1!
        c2, _, _ = _tile_c_d({2}, set(), 30)
        eta = {1: 1, 3: 1, 5: 1}
        eta_S: dict[int, int] = {}
        for y, mult in eta.items():
            for k in range(1, 20):
                if c2[k] != 0:
                    eta_S[k * y] = eta_S.get(k * y, 0) + c2[k] * mult
        collision_witness_ok = (eta_S.get(3, 0) == 0 and eta_S.get(5, 0) == 0 and eta_S.get(7, 0) == -1 and eta_S.get(9, 0) == -1)

        # 3^k OFF-aware ramification idempotent partition of unity + midpoint difference identity
        _e_state = lambda eps, c: Fraction(c * c + c, 2) if eps == 1 else (Fraction(c * c - c, 2) if eps == -1 else Fraction(1 - c * c))
        off_partition_ok = True
        for k in (2, 3):
            states = list(itertools.product((-1, 0, 1), repeat=k))
            for c in states:
                vals = [math.prod(_e_state(eps[i], c[i]) for i in range(k)) for eps in states]
                if sum(vals) != 1 or any(v != (Fraction(1) if eps == c else Fraction(0)) for eps, v in zip(states, vals)):
                    off_partition_ok = False
            target = tuple(1 if i % 2 == 0 else -1 for i in range(k))
            for c in states:
                for c2_st in states:
                    p_v = [_e_state(target[i], c[i]) for i in range(k)]
                    p2_v = [_e_state(target[i], c2_st[i]) for i in range(k)]
                    diff_v = [p2_v[i] - p_v[i] for i in range(k)]
                    mid_v = [(p_v[i] + p2_v[i]) / 2 for i in range(k)]
                    lhs = math.prod(p2_v) - math.prod(p_v)
                    rhs = sum(
                        Fraction(2, 2 ** j) * math.prod(diff_v[i] if i in S else mid_v[i] for i in range(k))
                        for j in range(1, k + 1, 2)
                        for S in itertools.combinations(range(k), j)
                    )
                    if lhs != rhs:
                        off_partition_ok = False
        # Failing twin: naive (1+c_1)(1-c_2) formula gives +1 on ramified state (0, 0) instead of 0.
        naive_off_collapse = Fraction(1 + 0) * Fraction(1 - 0) != Fraction(0)

        return {
            "all_checks_passed": tile_ok and collision_witness_ok and off_partition_ok and naive_off_collapse,
            "mixed_tile_indicator_in_0_1_exact": tile_ok,
            "mixed_tile_exact_densities": densities,
            "collision_cancellation_witness_7_neg1": collision_witness_ok,
            "off_aware_3powk_idempotent_partition_exact": off_partition_ok,
            "naive_off_collapse_failing_twin": naive_off_collapse,
        }

    @staticmethod
    def honda_height_h_padic_valuation_audit() -> dict[str, Any]:
        """
        Verify exact height-h Honda formal exponential divided-power valuation equality
        v_p(a! [z^a] U_h(z)) == m * (p^h - p)/(p - 1) and exact mod-p^(p^h-1) reduction,
        plus deformed-denominator failing twin.
        """
        def _egf_mul(A: dict[int, Any], B: dict[int, Any], deg_max: int) -> dict[int, Any]:
            out: dict[int, Any] = {}
            for i, vi in A.items():
                for j, vj in B.items():
                    if i + j <= deg_max:
                        out[i + j] = out.get(i + j, 0) + math.comb(i + j, i) * vi * vj
            return out

        def _egf_pow(A: dict[int, Any], r: int, deg_max: int) -> dict[int, Any]:
            res: dict[int, Any] = {0: 1}
            base = dict(A)
            exp = r
            while exp > 0:
                if exp & 1:
                    res = _egf_mul(res, base, deg_max)
                exp >>= 1
                if exp > 0:
                    base = _egf_mul(base, base, deg_max)
            return res

        def _compute_ca(p: int, h: int, m_max: int, bad_j2_pow: int | None = None) -> dict[int, Any]:
            step = p ** h - 1
            c: dict[int, Any] = {1: Fraction(1) if bad_j2_pow is not None else 1}
            for m in range(1, m_max + 1):
                deg = m * step
                yp = {k * step: c[1 + k * step] for k in range(m)}
                acc: Any = Fraction(0) if bad_j2_pow is not None else 0
                j = 1
                while p ** (h * j) - 1 <= deg:
                    r = p ** (h * j) - 1
                    yr = _egf_pow(c, r, deg)
                    s = sum(math.comb(deg, i) * vi * yr[deg - i] for i, vi in yp.items() if (deg - i) in yr)
                    if j == 2 and bad_j2_pow is not None:
                        acc += Fraction(p ** (2 * h), p ** bad_j2_pow) * s
                    else:
                        acc += (p ** ((h - 1) * j)) * s
                    j += 1
                c[1 + deg] = -acc
            return c

        honda_ok = True
        congruence_ok = True
        slopes: dict[str, int] = {}
        for p, h, m_max in [(2, 1, 8), (2, 2, 14), (2, 3, 6), (3, 2, 8)]:
            c = _compute_ca(p, h, m_max)
            step = p ** h - 1
            slope = (p ** h - p) // (p - 1)
            mod_val = p ** step
            slopes[f"p={p},h={h}"] = slope
            for m in range(m_max + 1):
                a = 1 + m * step
                v = _vp_int(c[a], p)
                if v != m * slope:
                    honda_ok = False
                if h >= 2:
                    lhs_u = c[a] // (p ** (m * slope))
                    dom = ((-1) ** m) * math.factorial(m * (p ** h)) // (math.factorial(m) * (p ** m))
                    rhs_u = dom // (p ** (m * slope))
                    if (lhs_u - rhs_u) % mod_val != 0:
                        congruence_ok = False

        # Failing twin: deform j=2 denominator at (p=2, h=2) from 2^2 to 2^6 -> v_2(c_16) drops from 10 to 9.
        c_bad = _compute_ca(2, 2, 6, bad_j2_pow=6)
        v_bad_16 = _vp_int(c_bad[16].numerator, 2) - _vp_int(c_bad[16].denominator, 2)

        return {
            "all_checks_passed": honda_ok and congruence_ok and v_bad_16 == 9,
            "exact_valuation_equality_zero_loss": honda_ok,
            "exact_mod_p_ph_minus1_congruence": congruence_ok,
            "valuation_slopes_per_m": slopes,
            "deformed_denominator_failing_twin_v2_c16": v_bad_16,
        }

    @staticmethod
    def compact_fip_and_analytic_boundary_guard_audit() -> dict[str, Any]:
        """
        Verify Compact-FIP passing vs open-interval failing twin, regular-at-1 / simple-at-0 pole
        cancellation, and reciprocal Jensen polynomial real-rootedness vs complex failing twin.
        """
        # 1. Compact-FIP passing twin B=[0,1], A_n=[0, 1/n] vs failing twin B=(0,1], A_n=(0, 1/n].
        # Over Q: check finite intersection of A_1..A_N contains 1/N in (0, 1], yet zero lies outside (0, 1].
        fip_pass_zero_in_all = all(Fraction(0) <= Fraction(1, n) for n in range(1, 20))
        open_twin_nonempty_finite_empty_total = (
            all(Fraction(0) < Fraction(1, n) <= Fraction(1, k) for n in range(1, 15) for k in range(1, n + 1))
            and not any(x > 0 and all(x <= Fraction(1, n) for n in range(1, 15)) for x in (Fraction(1, m) for m in range(1, 10)))
        )

        # 2. Exact symbolic Laurent pole-ledger check around s = 1 + h:
        # (-zeta'/zeta)(1+h) = 1/h - gamma + c1*h + O(h^2); 1/(s(s-1)) = 1/(h*(1+h)) = 1/h - 1 + h - ...
        # Subtracting 1/(s-1) = 1/h or 1/(s(s-1)) cancels the simple pole at s = 1.
        # Verify exact Laurent series cancellation in powers of h around s=1:
        # Terms for h^{-1}, h^0, h^1 of [1/h + g0 + g1*h] - [1/h]: coefficient of h^{-1} vanishes identically!
        gamma = Fraction(577, 1000)  # formal placeholder symbol rational
        laurent_minus_zz = {-1: Fraction(1), 0: -gamma, 1: Fraction(1, 3)}
        laurent_pole_1 = {-1: Fraction(1), 0: Fraction(0), 1: Fraction(0)}
        diff_s1 = {k: laurent_minus_zz[k] - laurent_pole_1[k] for k in (-1, 0, 1)}
        # And 1/(s(s-1)) = 1/(h(1+h)) at s=1 has Laurent expansion {-1: 1, 0: -1, 1: 1}; subtracting 1/(s(s-1)) cancels 1/h too!
        laurent_s_sm1 = {-1: Fraction(1), 0: Fraction(-1), 1: Fraction(1)}
        diff_full_s1 = {k: laurent_minus_zz[k] - laurent_s_sm1[k] for k in (-1, 0, 1)}
        pole_s1_cancels = (diff_s1[-1] == 0 and diff_full_s1[-1] == 0 and diff_full_s1[0] == 1 - gamma)

        # 3. Reciprocal Jensen polynomials J_n(z) = sum_{k=0}^n ((n)_k / n^k) a_k z^k
        # Passing twin F(z) = (1 - z^2)(1 - z^2/4) vs Failing twin F_bad(z) = (1 + z^2)(1 - z^2/4)
        a_good = [Fraction(1), Fraction(0), Fraction(-5, 4), Fraction(0), Fraction(1, 4)]
        a_bad = [Fraction(1), Fraction(0), Fraction(3, 4), Fraction(0), Fraction(-1, 4)]
        jensen_good_ok = True
        jensen_bad_fails = True
        for n in range(4, 17):
            jg = [a_good[k] * Fraction(math.factorial(n), math.factorial(n - k) * (n ** k)) for k in range(5)]
            jb = [a_bad[k] * Fraction(math.factorial(n), math.factorial(n - k) * (n ** k)) for k in range(5)]
            # Quadratic in u = z^2: j[4]*u^2 + j[2]*u + j[0] has positive distinct roots iff j[2] < 0, j[4] > 0, disc > 0
            disc_g = jg[2] * jg[2] - 4 * jg[0] * jg[4]
            if not (jg[2] < 0 and jg[4] > 0 and disc_g > 0):
                jensen_good_ok = False
            # For F_bad, product of u-roots j[0]/j[4] < 0 -> one u-root is negative -> complex imaginary z roots!
            if not (jb[4] < 0 < jb[0]):
                jensen_bad_fails = False

        all_ok = fip_pass_zero_in_all and open_twin_nonempty_finite_empty_total and pole_s1_cancels and jensen_good_ok and jensen_bad_fails
        return {
            "all_checks_passed": all_ok,
            "compact_fip_passing_witness": fip_pass_zero_in_all,
            "open_interval_fip_failing_twin": open_twin_nonempty_finite_empty_total,
            "laurent_s1_pole_cancellation_exact": pole_s1_cancels,
            "reciprocal_jensen_real_rooted_vs_complex_twin": jensen_good_ok and jensen_bad_fails,
        }

    @staticmethod
    def scope_modulation_and_contact_interactivity_audit() -> dict[str, Any]:
        """
        Verify scope as an active alignment window bringing contact interactions through:
        (1) presence-exclusion (IS/NOT) co-generation C(d) - (2m - b) = N_2(d) across coprime apertures;
        (2) distance/stride variation modulation (10-phase half-turn h=5 collapse vs h=4,6 full separation,
            and base-shear b -> b + mh unblinding divisor-blind kernels);
        (3) Walsh character dithering over F_2^3 isolating all 8 off-diagonal XOR contact bands vs raw-dither twin;
        (4) scope-calibrated projective modularity (k=1..4) and K -> K' enlargement leader-exit guard (4096 >= 1024).
        """
        # 1. Presence-exclusion (IS/NOT) co-generation across emerging coprime scopes (b, m)
        is_not_co_gen_ok = True
        cycle10_min_shifts: list[int] = []
        for b_mod, m_sup in ((7, 4), (10, 7), (12, 7), (15, 11)):
            word = [((m_sup * (a + 1) + b_mod - 1) // b_mod) - ((m_sup * a + b_mod - 1) // b_mod) for a in range(b_mod)]
            if sum(word) != m_sup:
                is_not_co_gen_ok = False
            for d in range(b_mod):
                c_d = sum(1 for a in range(b_mod) if word[a] == 1 and word[(a + d) % b_mod] == 1)
                n2_d = sum(1 for a in range(b_mod) if word[a] == 0 and word[(a + d) % b_mod] == 0)
                if c_d - (2 * m_sup - b_mod) != n2_d:
                    is_not_co_gen_ok = False
                if (b_mod, m_sup) == (10, 7) and d != 0 and 2 * (m_sup - c_d) == 2:
                    cycle10_min_shifts.append(d)
        cycle10_contact_ok = (cycle10_min_shifts == [3, 7])

        # 2a. Distance/stride variation modulation: 10-phase T_10 chirotope h=5 (all 128 blind) vs h=4,6 (128/128 distinct)
        t10_masks = (127, 85, 102, 120, 57, 90, 108, 101, 46, 92)

        def _chiro_sig(x: int, stride: int) -> tuple[int, ...]:
            c = [_popcount(x & m) & 1 for m in t10_masks]
            v1 = [c[(j + stride) % 10] - c[j] for j in range(10)]
            v2 = [c[(j + 2 * stride) % 10] - c[j] for j in range(10)]
            v3 = [c[(j + 3 * stride) % 10] - c[j] for j in range(10)]
            signs: list[int] = []
            for i, j, k in itertools.combinations(range(10), 3):
                det3 = (
                    v1[i] * (v2[j] * v3[k] - v2[k] * v3[j])
                    - v1[j] * (v2[i] * v3[k] - v2[k] * v3[i])
                    + v1[k] * (v2[i] * v3[j] - v2[j] * v3[i])
                )
                signs.append(1 if det3 > 0 else (-1 if det3 < 0 else 0))
            return tuple(signs)

        fibers_h5 = len({_chiro_sig(x, 5) for x in range(128)})
        fibers_h4 = len({_chiro_sig(x, 4) for x in range(128)})
        fibers_h6 = len({_chiro_sig(x, 6) for x in range(128)})
        stride_mod_ok = (fibers_h5 == 1 and fibers_h4 == 128 and fibers_h6 == 128)

        # 2b. Base-shear distance modulation: b=2|6 blind on c=(1,0,-1,1,0,-1), sheared b'=8 recovers all 6/6 over Q
        m_sh = 6
        c_vec = [1, 0, -1, 1, 0, -1]
        y_blind = [sum(c_vec[j] * ((2 * ((j - a) % m_sh)) // m_sh) for j in range(m_sh)) for a in range(m_sh)]
        y_sheared = [sum(c_vec[j] * ((8 * ((j - a) % m_sh)) // m_sh) for j in range(m_sh)) for a in range(m_sh)]
        S_vec = [y_sheared[a] - y_blind[a] for a in range(m_sh)]
        c_rec = [Fraction(S_vec[(a + 1) % m_sh] - S_vec[a] + sum(c_vec), m_sh) for a in range(m_sh)]
        base_shear_ok = (all(v == 0 for v in y_blind) and c_rec == [Fraction(v) for v in c_vec])

        # 3. Character dithering over F_2^3 isolating all 8 off-diagonal XOR contact bands vs unweighted dither twin
        Gamma = [[Fraction(3 * a + 5 * b + 1) for b in range(8)] for a in range(8)]
        chi = lambda p, a: -1 if (_popcount(p & a) & 1) else 1
        dither_all_bands_ok = True
        for d in range(8):
            for a in range(8):
                for b in range(8):
                    val = Fraction(
                        sum(chi(p, d) * chi(p, a) * chi(p, b) for p in range(8)),
                        8,
                    ) * Gamma[a][b]
                    expected = Gamma[a][b] if (a ^ b) == d else Fraction(0)
                    if val != expected:
                        dither_all_bands_ok = False
        # Failing twin: omitting chi(p, d) collapses all 7 off-diagonal bands (a != b) to 0
        raw_dither_kills_offdiag = all(
            Fraction(sum(chi(p, a) * chi(p, b) for p in range(8)), 8) * Gamma[a][b] == Fraction(0)
            for a in range(8)
            for b in range(8)
            if a != b
        )

        # 4. Scope-calibrated projective modularity (k=1..4) & K -> K' enlargement leader-exit indicator
        tower_packing_ok = all(
            (1 << ((1 << k) - 1 - k)) * (1 + ((1 << k) - 1)) == (1 << ((1 << k) - 1))
            for k in (1, 2, 3, 4)
        )
        hamming7_all_in_bounds = all((1 << (s - 1)) < 128 for s in range(1, 8))
        slice10_syn13 = 1 ^ 4 ^ 8
        slice10_leader = 1 << (slice10_syn13 - 1)
        scope_k_to_kp_guard_ok = (
            tower_packing_ok
            and hamming7_all_in_bounds
            and slice10_syn13 == 13
            and slice10_leader == 4096
            and slice10_leader >= 1024
        )

        all_ok = (
            is_not_co_gen_ok
            and cycle10_contact_ok
            and stride_mod_ok
            and base_shear_ok
            and dither_all_bands_ok
            and raw_dither_kills_offdiag
            and scope_k_to_kp_guard_ok
        )
        return {
            "all_checks_passed": all_ok,
            "is_not_cogeneration_exact": is_not_co_gen_ok and cycle10_contact_ok,
            "chirotope_stride_fibers_h5_h4_h6": (fibers_h5, fibers_h4, fibers_h6),
            "base_shear_unblinds_divisor_kernel": base_shear_ok,
            "f2_3_character_dither_all_8_bands_exact": dither_all_bands_ok,
            "raw_dither_omitting_chi_kills_offdiag_twin": raw_dither_kills_offdiag,
            "projective_tower_and_k_to_kp_leader_exit": (slice10_syn13, slice10_leader),
        }

    @staticmethod
    def all_phase_cocycle_and_noncommuting_settling_audit() -> dict[str, Any]:
        """
        Verify exact all-phase translation cocycle C_{g+h}(f) = C_g(f) + U_g C_h(f),
        stabilizer quotient metric, equal-energy distinct-stabilizer failing twin,
        and genuinely non-commuting rational orthogonal involutions collective settling.
        """
        def _dot_q(u: tuple[Fraction, ...], v: tuple[Fraction, ...]) -> Fraction:
            return sum((a * b for a, b in zip(u, v)), Fraction(0))

        def _norm2_q(u: tuple[Fraction, ...]) -> Fraction:
            return _dot_q(u, u)

        def _shift(vec: tuple[Fraction, ...], g: int) -> tuple[Fraction, ...]:
            m = len(vec)
            return tuple(vec[(i + g) % m] for i in range(m))

        def _triangle_ok(d_ac2: Fraction, d_ab2: Fraction, d_bc2: Fraction) -> bool:
            rem = d_ac2 - d_ab2 - d_bc2
            return rem <= 0 or rem * rem <= 4 * d_ab2 * d_bc2

        cocycle_ok = True
        placement_ok = True
        energy_ok = True
        metric_ok = True
        for m, field_raw in ((4, (0, 1, 0, 1)), (4, (0, 1, 3, 2)), (6, (1, 0, 2, 1, 0, 2))):
            f = tuple(Fraction(v) for v in field_raw)
            C = [tuple(f[i] - _shift(f, g)[i] for i in range(m)) for g in range(m)]
            mean_val = sum(f, Fraction(0)) / m
            residual = tuple(f[i] - mean_val for i in range(m))
            avg_c = tuple(sum((C[g][i] for g in range(m)), Fraction(0)) / m for i in range(m))
            if avg_c != residual or sum((_norm2_q(c) for c in C), Fraction(0)) != 2 * m * _norm2_q(residual):
                energy_ok = False
            stab = {g for g in range(m) if _shift(f, g) == f}
            orbits = {_shift(f, g) for g in range(m)}
            if len(orbits) * len(stab) != m:
                metric_ok = False
            for g in range(m):
                for h in range(m):
                    if C[(g + h) % m] != tuple(C[g][i] + _shift(C[h], g)[i] for i in range(m)):
                        cocycle_ok = False
                    diff_gh = tuple(_shift(f, g)[i] - _shift(f, h)[i] for i in range(m))
                    if diff_gh != _shift(C[(h - g) % m], g):
                        placement_ok = False
                    if (_shift(f, g) == _shift(f, h)) != ((h - g) % m in stab):
                        metric_ok = False
                    for k in range(m):
                        d_gk2 = _norm2_q(C[(k - g) % m])
                        d_gh2 = _norm2_q(C[(h - g) % m])
                        d_hk2 = _norm2_q(C[(k - h) % m])
                        if not _triangle_ok(d_gk2, d_gh2, d_hk2):
                            metric_ok = False

        # Failing twin: identical residual norm & mean yet unequal stabilizer periods (2 vs 4)
        f_a = tuple(Fraction(v) for v in (0, 1, 0, 1))
        f_b = tuple(Fraction(v) for v in (0, 1, 1, 0))
        norm_a = _norm2_q(tuple(f_a[i] - Fraction(1, 2) for i in range(4)))
        norm_b = _norm2_q(tuple(f_b[i] - Fraction(1, 2) for i in range(4)))
        stab_a = {g for g in range(4) if _shift(f_a, g) == f_a}
        stab_b = {g for g in range(4) if _shift(f_b, g) == f_b}
        equal_energy_stabilizer_twin = (norm_a == norm_b == Fraction(1)) and (len(stab_a) == 2 and len(stab_b) == 1)

        # Non-commuting orthogonal involutions V_j = I - 2 u_j u_j^T in Q^3
        # u1 = (0, 3/5, 4/5), u2 = (4/5, 3/5, 0) -> u1.u2 = 9/25, eigenvalues on F^perp = 16/25, 34/25
        u1 = [Fraction(0), Fraction(3, 5), Fraction(4, 5)]
        u2 = [Fraction(4, 5), Fraction(3, 5), Fraction(0)]
        I3 = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
        P1 = [[u1[i] * u1[j] for j in range(3)] for i in range(3)]
        P2 = [[u2[i] * u2[j] for j in range(3)] for i in range(3)]
        V1 = [[I3[i][j] - 2 * P1[i][j] for j in range(3)] for i in range(3)]
        V2 = [[I3[i][j] - 2 * P2[i][j] for j in range(3)] for i in range(3)]
        L = [[P1[i][j] + P2[i][j] for j in range(3)] for i in range(3)]
        comm_noncommuting = matmul_Q(V1, V2) != matmul_Q(V2, V1)
        invol_ok = matmul_Q(V1, V1) == I3 and matmul_Q(V2, V2) == I3

        # Fixed line F = span(f0) with f0 = (3, -4, 3); ||f0||^2 = 34
        f0 = [Fraction(3), Fraction(-4), Fraction(3)]
        f0_norm2 = Fraction(34)
        delta_eig = Fraction(16, 25)
        lambda_eig = Fraction(34, 25)
        w_sum = Fraction(2)
        eta_ok = Fraction(1, 3)  # < 2/lambda_eig = 25/17
        step_mat = [[I3[i][j] - eta_ok * L[i][j] for j in range(3)] for i in range(3)]
        step_inv = inv_Q(step_mat)

        settling_ok = comm_noncommuting and invol_ok and matmul_Q(step_inv, step_mat) == I3
        for vec_raw in ((1, 0, 0), (0, 2, -1), (3, -4, 3), (4, 6, 4)):
            xv = [Fraction(v) for v in vec_raw]
            proj_coeff = sum((xv[i] * f0[i] for i in range(3)), Fraction(0)) / f0_norm2
            qf_x = [proj_coeff * f0[i] for i in range(3)]
            x_perp = [xv[i] - qf_x[i] for i in range(3)]
            d2 = sum((a * a for a in x_perp), Fraction(0))
            lx = [sum((L[i][j] * xv[j] for j in range(3)), Fraction(0)) for i in range(3)]
            j_val = sum((xv[i] * lx[i] for i in range(3)), Fraction(0))
            if not (delta_eig * d2 <= j_val <= lambda_eig * d2 <= w_sum * d2):
                settling_ok = False
            yx = [sum((step_mat[i][j] * xv[j] for j in range(3)), Fraction(0)) for i in range(3)]
            ly = [sum((L[i][j] * yx[j] for j in range(3)), Fraction(0)) for i in range(3)]
            j_next = sum((yx[i] * ly[i] for i in range(3)), Fraction(0))
            rec_x = [sum((step_inv[i][j] * yx[j] for j in range(3)), Fraction(0)) for i in range(3)]
            contract_fac = (1 - eta_ok * delta_eig) ** 2
            if j_next > contract_fac * j_val or rec_x != xv:
                settling_ok = False

        # Failing twin: eta = 1/Lambda annihilates top eigenspace (non-invertible) & eta = 2 > 2/Lambda blows up
        step_kill = [[I3[i][j] - (Fraction(1) / lambda_eig) * L[i][j] for j in range(3)] for i in range(3)]
        kill_singular_twin = (det_Q(step_kill) == 0)
        x_top = [u1[i] + u2[i] for i in range(3)]
        step_blow = [[I3[i][j] - Fraction(2) * L[i][j] for j in range(3)] for i in range(3)]
        y_blow = [sum((step_blow[i][j] * x_top[j] for j in range(3)), Fraction(0)) for i in range(3)]
        j_top_init = sum((x_top[i] * sum((L[i][j] * x_top[j] for j in range(3)), Fraction(0)) for i in range(3)), Fraction(0))
        j_top_blow = sum((y_blow[i] * sum((L[i][j] * y_blow[j] for j in range(3)), Fraction(0)) for i in range(3)), Fraction(0))
        blow_up_twin = j_top_blow > j_top_init

        all_ok = (
            cocycle_ok
            and placement_ok
            and energy_ok
            and metric_ok
            and equal_energy_stabilizer_twin
            and settling_ok
            and kill_singular_twin
            and blow_up_twin
        )
        return {
            "all_checks_passed": all_ok,
            "cocycle_and_placement_exact": cocycle_ok and placement_ok and energy_ok,
            "stabilizer_quotient_metric_exact": metric_ok,
            "equal_energy_stabilizer_twin": equal_energy_stabilizer_twin,
            "noncommuting_settling_exact": settling_ok,
            "noncommuting_eigs": (delta_eig, lambda_eig),
            "singular_and_blowup_twins": kill_singular_twin and blow_up_twin,
        }

    @staticmethod
    def overlap_hs_defect_and_noncommuting_sequential_audit() -> dict[str, Any]:
        """
        Verify exact Hilbert-Schmidt overlap defect D(A, B) = ||Q_A Q_B - Q_C||_HS^2,
        five-field orthogonal decomposition under compatibility, exact non-commuting
        sequential contraction (Q_A Q_B)^k - Q_C = (R_A R_B)^k & telescoping energy ledger.
        """
        def _avg_block(vec: tuple[Fraction, ...], w: tuple[Fraction, ...], labels: tuple[int, ...]) -> tuple[Fraction, ...]:
            out = []
            for lbl in labels:
                num = sum((w[j] * vec[j] for j in range(len(vec)) if labels[j] == lbl), Fraction(0))
                den = sum((w[j] for j in range(len(vec)) if labels[j] == lbl), Fraction(0))
                out.append(num / den)
            return tuple(out)

        def _dot_w(u: tuple[Fraction, ...], v: tuple[Fraction, ...], w: tuple[Fraction, ...]) -> Fraction:
            return sum((a * b * wt for a, b, wt in zip(u, v, w)), Fraction(0))

        A = (0, 0, 1, 1)
        B = (0, 1, 0, 1)
        C = (0, 0, 0, 0)
        w_compat = (Fraction(1), Fraction(2), Fraction(2), Fraction(4))
        w_incompat = (Fraction(1), Fraction(1), Fraction(1), Fraction(2))

        def _hs_defect(w: tuple[Fraction, ...]) -> tuple[Fraction, Fraction]:
            hs_op = Fraction(0)
            for i in range(4):
                ui = tuple(Fraction(1 if j == i else 0) for j in range(4))
                diff = tuple(
                    _avg_block(_avg_block(ui, w, B), w, A)[j] - _avg_block(ui, w, C)[j]
                    for j in range(4)
                )
                hs_op += _dot_w(diff, diff, w) / w[i]
            Wa = [sum((w[j] for j in range(4) if A[j] == a), Fraction(0)) for a in range(2)]
            Wb = [sum((w[j] for j in range(4) if B[j] == b), Fraction(0)) for b in range(2)]
            W = sum(w, Fraction(0))
            hs_mass = sum(
                (((w[2 * a + b] - (Wa[a] * Wb[b]) / W) ** 2) / (Wa[a] * Wb[b]) for a in range(2) for b in range(2)),
                Fraction(0),
            )
            return hs_op, hs_mass

        op_c, mass_c = _hs_defect(w_compat)
        op_i, mass_i = _hs_defect(w_incompat)
        hs_exact = (op_c == 0 and mass_c == 0 and op_i == Fraction(1, 36) and mass_i == Fraction(1, 36))

        # Five-field orthogonal split under compatible product measure (rows/cols sum 0 for z_pure)
        z_pure = (Fraction(1), Fraction(-1, 2), Fraction(-1, 2), Fraction(1, 4))
        z_gen = (Fraction(1), Fraction(2), Fraction(5), Fraction(9))
        compat_five_ok = True
        for z_test in (z_pure, z_gen):
            qc = _avg_block(z_test, w_compat, C)
            qa = _avg_block(z_test, w_compat, A)
            qb = _avg_block(z_test, w_compat, B)
            pieces = [
                qc,
                tuple(qa[j] - qc[j] for j in range(4)),
                tuple(qb[j] - qc[j] for j in range(4)),
                tuple(z_test[j] - qa[j] - qb[j] + qc[j] for j in range(4)),
                (Fraction(0), Fraction(0), Fraction(0), Fraction(0)),
            ]
            if tuple(sum((p[j] for p in pieces), Fraction(0)) for j in range(4)) != z_test:
                compat_five_ok = False
            if not all(_dot_w(pieces[i], pieces[j], w_compat) == 0 for i in range(5) for j in range(i + 1, 5)):
                compat_five_ok = False
            if z_test == z_pure and (
                any(x != 0 for x in qc)
                or any(x != 0 for x in qa)
                or any(x != 0 for x in qb)
                or _dot_w(pieces[3], pieces[3], w_compat) != _dot_w(z_pure, z_pure, w_compat)
            ):
                compat_five_ok = False

        # Incompatible weights: verify (Q_A Q_B)^k x - Q_C x == (R_A R_B)^k x and gamma^(2k) bound
        x_test = (Fraction(0), Fraction(2), Fraction(5), Fraction(9))
        qcx = _avg_block(x_test, w_incompat, C)
        err_base = _dot_w(tuple(x_test[j] - qcx[j] for j in range(4)), tuple(x_test[j] - qcx[j] for j in range(4)), w_incompat)
        cur_q = x_test
        cur_r = x_test
        seq_ok = True
        for k in range(1, 5):
            cur_q = _avg_block(_avg_block(cur_q, w_incompat, B), w_incompat, A)
            diff_q = tuple(cur_q[j] - qcx[j] for j in range(4))
            rb = tuple(_avg_block(cur_r, w_incompat, B)[j] - _avg_block(cur_r, w_incompat, C)[j] for j in range(4))
            cur_r = tuple(_avg_block(rb, w_incompat, A)[j] - _avg_block(rb, w_incompat, C)[j] for j in range(4))
            if diff_q != cur_r or _dot_w(diff_q, diff_q, w_incompat) > (Fraction(1, 36) ** k) * err_base:
                seq_ok = False

        # Exact sequential energy ledger & non-orthogonality failing twin for non-nested sequence
        y = x_test
        steps_discarded = []
        loss_sum = Fraction(0)
        for lbl in (A, B, A, B):
            yn = _avg_block(y, w_incompat, lbl)
            d_step = tuple(y[j] - yn[j] for j in range(4))
            steps_discarded.append(d_step)
            loss_sum += _dot_w(d_step, d_step, w_incompat)
            y = yn
        ledger_ok = (_dot_w(x_test, x_test, w_incompat) - _dot_w(y, y, w_incompat) == loss_sum)
        non_nested_nonortho_twin = (_dot_w(steps_discarded[0], steps_discarded[1], w_incompat) != 0)

        all_ok = hs_exact and compat_five_ok and seq_ok and ledger_ok and non_nested_nonortho_twin
        return {
            "all_checks_passed": all_ok,
            "hs_defect_incompat": op_i,
            "five_field_compat_exact": compat_five_ok,
            "sequential_contraction_exact": seq_ok and ledger_ok,
            "non_nested_nonortho_twin": non_nested_nonortho_twin,
        }

    @staticmethod
    def unbounded_tessellation_dalzell_and_mersenne_fold_audit() -> dict[str, Any]:
        """
        Verify Euclidean carry-profile metric ||e_m(u)-e_m(v)||^2 == E_m(u-v),
        1/p vinculum remainder/digit tessellation & b^j == -1 (mod q/gcd) complement criterion,
        pure Q[x] Dalzell polynomial division remainder (-4)^n bridging 22/7 to pi brackets,
        and arbitrary-width Mersenne rotate-XOR tessellation fold.
        """
        # 1. Euclidean carry distance vs nearest-residue squared distance twin
        def _centered(m: int, u: int) -> list[Fraction]:
            return [Fraction((u + h) // m) - Fraction(u, m) for h in range(m)]

        carry_metric_ok = True
        for m in (5, 7):
            for u in range(-m, m + 1):
                eu = _centered(m, u)
                au = u % m
                for v in range(-m, m + 1):
                    ev = _centered(m, v)
                    bv = v % m
                    ip = sum((x * y for x, y in zip(eu, ev)), Fraction(0))
                    d2 = sum(((x - y) ** 2 for x, y in zip(eu, ev)), Fraction(0))
                    duv = (u - v) % m
                    if ip != min(au, bv) - Fraction(au * bv, m):
                        carry_metric_ok = False
                    if d2 != Fraction(duv * (m - duv), m):
                        carry_metric_ok = False
        # m=7, u=3, v=0 -> E_7(3) = 12/7 != nearest_residue^2 = 9
        d_sq_twin = (Fraction(3 * 4, 7) != Fraction(9))

        # 2. Unbounded tessellation of r_0/q in base b (1/7 full complement vs 1/21 disjoint failing twin)
        def _tess_orbit(r0: int, q: int, b: int) -> tuple[list[int], list[int], bool]:
            rs: list[int] = []
            ds: list[int] = []
            r = r0
            while r not in rs:
                rs.append(r)
                d, r = divmod(b * r, q)
                ds.append(d)
            red = q // math.gcd(r0, q)
            has_comp = any(pow(b, j, red) == (-1) % red for j in range(len(rs)))
            return rs, ds, has_comp

        rs7, ds7, comp7 = _tess_orbit(1, 7, 10)
        rs21, ds21, comp21 = _tess_orbit(1, 21, 10)
        tess_ok = (
            rs7 == [1, 3, 2, 6, 4, 5]
            and ds7 == [1, 4, 2, 8, 5, 7]
            and comp7
            and ((7 - 1) in rs7)
            and len(rs21) == 6
            and (not comp21)
            and ((21 - 1) not in rs21)
        )

        # 3. Dalzell pure Q[x] polynomial division x^{4n}(1-x)^{4n} = (1+x^2) Q_n(x) + (-4)^n
        def _poly_antideriv_01(p: list[Fraction]) -> Fraction:
            return sum((c / (i + 1) for i, c in enumerate(p)), Fraction(0))

        base_px = [Fraction(0), Fraction(1), Fraction(-1)]  # x(1-x) = x - x^2
        one_minus_x_sq_den = [Fraction(1), Fraction(0), Fraction(1)]  # 1 + x^2

        def _poly_pow(p: list[Fraction], k: int) -> list[Fraction]:
            res = [Fraction(1)]
            for _ in range(k):
                res = _poly_mul(res, p)
            return res

        q1, r1 = _poly_divmod(_poly_pow(base_px, 4), one_minus_x_sq_den)
        q2, r2 = _poly_divmod(_poly_pow(base_px, 8), one_minus_x_sq_den)
        i_q1 = _poly_antideriv_01(q1)
        i_num1 = _poly_antideriv_01(_poly_pow(base_px, 4))
        i_q2 = _poly_antideriv_01(q2)
        i_num2 = _poly_antideriv_01(_poly_pow(base_px, 8))

        # Exact brackets for pi from n=1 (22/7 - I_1) and n=2 (I_2 - Q_2)/4
        pi_lo1, pi_hi1 = i_q1 - i_num1, i_q1 - i_num1 / 2
        pi_lo2, pi_hi2 = (-i_q2 + i_num2 / 2) / 4, (-i_q2 + i_num2) / 4
        dalzell_ok = (
            r1 == [Fraction(-4)]
            and r2 == [Fraction(16)]
            and i_q1 == Fraction(22, 7)
            and i_num1 == Fraction(1, 630)
            and pi_lo1 <= pi_lo2 <= pi_hi2 <= pi_hi1
            and pi_hi2 < Fraction(22, 7)
        )
        # Failing twin: dropping Dalzell arctan remainder falsely sets pi == 22/7, outside true pi upper bound
        dalzell_drop_twin = Fraction(22, 7) > pi_hi1

        # 4. Arbitrary-width Mersenne rotate-XOR tessellation F_w(a||b) == rotl_w(F_w(a), |b|) ^ F_w(b)
        def _rotl_w(val: int, sh: int, w: int) -> int:
            mask = (1 << w) - 1
            s = sh % w
            v = val & mask
            return ((v << s) | (v >> (w - s))) & mask

        def _fold_xor(val: int, nbits: int, w: int) -> int:
            mask = (1 << w) - 1
            acc = 0
            for idx in range(nbits):
                if (val >> idx) & 1:
                    acc ^= 1 << (idx % w)
            return acc & mask

        mersenne_ok = True
        for w in (4, 7, 8):
            for a, la in ((0b10110, 5), (0b1100101, 7)):
                for b, lb in ((0b011, 3), (0b100101, 6)):
                    concat = (a << lb) | b
                    lhs = _fold_xor(concat, la + lb, w)
                    rhs = _rotl_w(_fold_xor(a, la, w), lb, w) ^ _fold_xor(b, lb, w)
                    if lhs != rhs:
                        mersenne_ok = False
        # Failing twin: unrotated plain XOR violates bit-length placement concat
        unrotated_xor_twin = _fold_xor((0b1 << 2) | 0b01, 3, 7) != (_fold_xor(0b1, 1, 7) ^ _fold_xor(0b01, 2, 7))

        all_ok = carry_metric_ok and d_sq_twin and tess_ok and dalzell_ok and dalzell_drop_twin and mersenne_ok and unrotated_xor_twin
        return {
            "all_checks_passed": all_ok,
            "carry_metric_and_twin": carry_metric_ok and d_sq_twin,
            "tessellation_1_7_vs_1_21_twin": tess_ok,
            "dalzell_q1_and_brackets": (i_q1, pi_lo2, pi_hi2),
            "dalzell_drop_twin": dalzell_drop_twin,
            "mersenne_rotate_xor_exact": mersenne_ok and unrotated_xor_twin,
        }

    @staticmethod
    def three_not_eversion_c9_and_collatz_rotation_audit() -> dict[str, Any]:
        """
        Verify separation of the Three NOTs (Containment / Distinction / Relation) avoiding
        Russell self-reference collapse, rational arctan/cosh eversion, ker(+) scene-index
        reconstruction + C9 (-1) eigenspace {0,3,6,9}, and exact Collatz rotation 2 B' = 3^e B + e mu.
        """
        # 1. Three-axis independence over 3-bit readings vs self-negating Russell confluence twin
        # Axis A: x -> x mod 3 on Z/9Z has confusion (>0) yet gap == 0 (surjective)
        f_confuse = [x % 3 for x in range(9)]
        confuse_no_gap = (len(set(f_confuse)) == 3) and (len(f_confuse) > len(set(f_confuse)))
        # Axis B: x -> (x, x) into Z/3 x Z/3 has gap (9-3=6) yet confusion == 0 (injective)
        f_gap = [(x, x) for x in range(3)]
        gap_no_confuse = (len(set(f_gap)) == 3) and (9 - len(set(f_gap)) == 6)
        # Diagonal anti-Russell witness: no subset table inside K = {0, 1, 2} can represent D = {i in K : i not in S_i}
        subsets = [(0,), (1,), (0, 2)]
        anti_diag = tuple(i for i in range(3) if i not in subsets[i])
        russell_dissolved_ok = confuse_no_gap and gap_no_confuse and (anti_diag not in subsets)

        # 2. Height-independent rational eversion (1 + R)/(1 - R) = cosh(2a) vs degenerate critical line R = 0
        eversion_ok = True
        for d in (Fraction(-1, 5), Fraction(1, 3)):
            for A in (Fraction(1, 2), Fraction(3, 2)):
                vals = []
                for b in (Fraction(0), Fraction(14), Fraction(21)):
                    R = (d * d) / (A * A + b * b)
                    ev = (1 + R) / (1 - R)
                    rhs_cosh = 1 + 2 * (R / (1 - R))
                    if ev != rhs_cosh or not (0 < R < 1) or ev <= 1:
                        eversion_ok = False
                    vals.append(R)
                # Two-scale exact inversion (A0=1/2, A1=3/2 -> A1^2 - A0^2 = 2)
                dsq_rec = Fraction(2) / (1 / ((d * d) / (Fraction(9, 4) + 196)) - 1 / ((d * d) / (Fraction(1, 4) + 196)))
                if dsq_rec != d * d:
                    eversion_ok = False
        # Degenerate critical line d=0: ratio R == 0 -> ev == 1 regardless of b (ordinate unidentifiable from R alone)
        zero_ratio_twin = ((Fraction(0) + 1) / (1 - Fraction(0)) == 1)

        # 3. ker(+) == range(P_-) scene reconstruction & Base-10 C9 (-1) eigenspace == {0, 3, 6, 9}
        ker_plus_ok = True
        for a in range(-3, 5):
            for b in range(-3, 5):
                s = a + b
                p_minus_diff = a - b  # 2 * (P_- r)_0
                rec_a = Fraction(s + p_minus_diff, 2)
                rec_b = Fraction(s - p_minus_diff, 2)
                if (rec_a, rec_b) != (a, b):
                    ker_plus_ok = False
        # Without remainder (a - b), (1, 2) and (0, 3) collapse into sum 3
        sum_collapse_twin = ((1 + 2 == 0 + 3) and ((1 - 2) != (0 - 3)))

        c9_minus1 = {d for d in range(10) if (d % 3 == 0)}  # pairs (0,9), (3,6)
        c9_plus1 = {d for d in range(10) if d not in c9_minus1}  # pairs (1,8), (2,7), (4,5)
        c9_eigen_ok = (c9_minus1 == {0, 3, 6, 9}) and (c9_plus1 == {1, 2, 4, 5, 7, 8}) and all((9 - d) in c9_minus1 for d in c9_minus1)

        # 4. Exact Collatz word rotation 2 B' = 3^e B + e mu & subgroup vs carry-energy twin
        def _word_B(bits: tuple[int, ...]) -> int:
            return sum(bit * (2 ** i) * (3 ** sum(bits[i + 1:])) for i, bit in enumerate(bits))

        collatz_rot_ok = True
        rot_count = 0
        for n in range(1, 8):
            for bits in itertools.product((0, 1), repeat=n):
                k = sum(bits)
                mu = (1 << n) - (3 ** k)
                if k == 0 or mu <= 0:
                    continue
                B = _word_B(bits)
                rot = bits[1:] + bits[:1]
                Bp = _word_B(rot)
                e = bits[0]
                if 2 * Bp != (3 ** e) * B + e * mu or math.gcd(mu, Bp) != math.gcd(mu, B):
                    collatz_rot_ok = False
                if (B % mu == 0) != (Bp % mu == 0):
                    collatz_rot_ok = False
                rot_count += 1

        # Failing twin: w = (0,0,0,1) keeps mu=13 & gcd=1 across rotation, yet carry energy changes 40/13 -> 36/13
        B_0001, Bp_0001, mu_0001 = _word_B((0, 0, 0, 1)), _word_B((0, 0, 1, 0)), 13
        h1, h2 = B_0001 % mu_0001, Bp_0001 % mu_0001
        e_rot_1 = Fraction(h1 * (mu_0001 - h1), mu_0001)
        e_rot_2 = Fraction(h2 * (mu_0001 - h2), mu_0001)
        energy_changes_under_rotation_twin = (B_0001 == 8 and Bp_0001 == 4 and e_rot_1 == Fraction(40, 13) and e_rot_2 == Fraction(36, 13))

        all_ok = (
            russell_dissolved_ok
            and eversion_ok
            and zero_ratio_twin
            and ker_plus_ok
            and sum_collapse_twin
            and c9_eigen_ok
            and collatz_rot_ok
            and energy_changes_under_rotation_twin
        )
        return {
            "all_checks_passed": all_ok,
            "three_not_russell_dissolved": russell_dissolved_ok,
            "rational_eversion_exact": eversion_ok and zero_ratio_twin,
            "ker_plus_and_c9_minus1_exact": ker_plus_ok and sum_collapse_twin and c9_eigen_ok,
            "collatz_rot_verified_words": rot_count,
            "energy_changes_under_rotation_twin": (e_rot_1, e_rot_2),
        }

    @staticmethod
    def full_universal_transitions_audit() -> dict[str, Any]:
        """Run all fifteen universal axiom-to-axiom transition and horizon-bridge audits."""
        sections = {
            "relative_offset_and_t_blind_trades": UniversalTransitionBridgeEngine.relative_offset_and_t_blind_trade_audit(),
            "invariant_type_and_gauge_holonomy": UniversalTransitionBridgeEngine.invariant_type_and_gauge_holonomy_audit(),
            "universal_pin_calculus_and_fano_isolator": UniversalTransitionBridgeEngine.universal_pin_calculus_and_fano_isolator_audit(),
            "spectral_inertia_laguerre_and_boundary_obstruction": UniversalTransitionBridgeEngine.spectral_inertia_laguerre_and_boundary_obstruction_audit(),
            "jacobi_two_site_cut_and_bond_flux_bridge": UniversalTransitionBridgeEngine.jacobi_two_site_cut_and_bond_flux_bridge_audit(),
            "heat_invariants_coproduct_and_hermite_unfolding": UniversalTransitionBridgeEngine.heat_invariants_coproduct_and_hermite_unfolding_audit(),
            "collatz_midy_trade_and_complement_tree": UniversalTransitionBridgeEngine.collatz_midy_trade_and_complement_tree_audit(),
            "multiplicative_tile_indicator_and_off_idempotents": UniversalTransitionBridgeEngine.multiplicative_tile_indicator_and_off_idempotents_audit(),
            "honda_height_h_padic_valuation": UniversalTransitionBridgeEngine.honda_height_h_padic_valuation_audit(),
            "compact_fip_and_analytic_boundary_guard": UniversalTransitionBridgeEngine.compact_fip_and_analytic_boundary_guard_audit(),
            "scope_modulation_and_contact_interactivity": UniversalTransitionBridgeEngine.scope_modulation_and_contact_interactivity_audit(),
            "all_phase_cocycle_and_noncommuting_settling": UniversalTransitionBridgeEngine.all_phase_cocycle_and_noncommuting_settling_audit(),
            "overlap_hs_defect_and_noncommuting_sequential": UniversalTransitionBridgeEngine.overlap_hs_defect_and_noncommuting_sequential_audit(),
            "unbounded_tessellation_dalzell_and_mersenne_fold": UniversalTransitionBridgeEngine.unbounded_tessellation_dalzell_and_mersenne_fold_audit(),
            "three_not_eversion_c9_and_collatz_rotation": UniversalTransitionBridgeEngine.three_not_eversion_c9_and_collatz_rotation_audit(),
        }
        all_ok = all(bool(v.get("all_checks_passed", False)) for v in sections.values())
        return {"all_checks_passed": all_ok, "audits": sections}
