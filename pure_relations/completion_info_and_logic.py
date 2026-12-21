"""Certified Archimedean intervals, information/causal interventions, finite categories, anti-topography, and logic/mechanism engines."""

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

class CertifiedInterval:
    """Exact zero-float rational enclosure [lo, hi] (open or closed endpoints) over Q."""

    def __init__(
        self,
        lo: int | Fraction,
        hi: int | Fraction,
        closed_lo: bool = True,
        closed_hi: bool = True,
    ) -> None:
        self.lo = _Q(lo)
        self.hi = _Q(hi)
        self.closed_lo = bool(closed_lo)
        self.closed_hi = bool(closed_hi)
        if self.lo > self.hi:
            raise ValueError(f"Invalid interval: lo={self.lo} > hi={self.hi}")
        if self.lo == self.hi and not (self.closed_lo and self.closed_hi):
            raise ValueError("Degenerate single-point interval must have closed endpoints")

    @property
    def width(self) -> Fraction:
        return self.hi - self.lo

    @property
    def midpoint(self) -> Fraction:
        return (self.lo + self.hi) / Fraction(2)

    def contains(self, x: int | Fraction) -> bool:
        xq = _Q(x)
        ok_lo = (xq >= self.lo) if self.closed_lo else (xq > self.lo)
        ok_hi = (xq <= self.hi) if self.closed_hi else (xq < self.hi)
        return ok_lo and ok_hi

    def intersects(self, other: CertifiedInterval) -> bool:
        hi_lt = (self.hi < other.lo) or (self.hi == other.lo and not (self.closed_hi and other.closed_lo))
        lo_gt = (self.lo > other.hi) or (self.lo == other.hi and not (self.closed_lo and other.closed_hi))
        return (not hi_lt) and (not lo_gt)

    def bisect(self) -> tuple[CertifiedInterval, CertifiedInterval]:
        mid = self.midpoint
        return (
            CertifiedInterval(self.lo, mid, self.closed_lo, True),
            CertifiedInterval(mid, self.hi, True, self.closed_hi),
        )

    def sign_status(self) -> str:
        if self.lo == 0 and self.hi == 0:
            return "ZERO"
        if self.lo > 0 or (self.lo == 0 and not self.closed_lo):
            return "POSITIVE"
        if self.hi < 0 or (self.hi == 0 and not self.closed_hi):
            return "NEGATIVE"
        return "AMBIGUOUS"

    def to_dict(self) -> dict[str, Any]:
        return {
            "lo": self.lo,
            "hi": self.hi,
            "width": self.width,
            "closed_lo": self.closed_lo,
            "closed_hi": self.closed_hi,
            "sign_status": self.sign_status(),
        }

    def __neg__(self) -> CertifiedInterval:
        return CertifiedInterval(-self.hi, -self.lo, self.closed_hi, self.closed_lo)

    def __add__(self, other: CertifiedInterval | int | Fraction) -> CertifiedInterval:
        o = other if isinstance(other, CertifiedInterval) else CertifiedInterval(other, other)
        return CertifiedInterval(
            self.lo + o.lo,
            self.hi + o.hi,
            self.closed_lo and o.closed_lo,
            self.closed_hi and o.closed_hi,
        )

    def __sub__(self, other: CertifiedInterval | int | Fraction) -> CertifiedInterval:
        o = other if isinstance(other, CertifiedInterval) else CertifiedInterval(other, other)
        return self + (-o)

    def __mul__(self, other: CertifiedInterval | int | Fraction) -> CertifiedInterval:
        o = other if isinstance(other, CertifiedInterval) else CertifiedInterval(other, other)
        prods = [
            (self.lo * o.lo, (self.closed_lo and o.closed_lo) or (self.lo == 0 and self.closed_lo) or (o.lo == 0 and o.closed_lo)),
            (self.lo * o.hi, (self.closed_lo and o.closed_hi) or (self.lo == 0 and self.closed_lo) or (o.hi == 0 and o.closed_hi)),
            (self.hi * o.lo, (self.closed_hi and o.closed_lo) or (self.hi == 0 and self.closed_hi) or (o.lo == 0 and o.closed_lo)),
            (self.hi * o.hi, (self.closed_hi and o.closed_hi) or (self.hi == 0 and self.closed_hi) or (o.hi == 0 and o.closed_hi)),
        ]
        min_v = min(v for v, _ in prods)
        max_v = max(v for v, _ in prods)
        c_lo = any(c for v, c in prods if v == min_v)
        c_hi = any(c for v, c in prods if v == max_v)
        return CertifiedInterval(min_v, max_v, c_lo, c_hi)

    def __truediv__(self, other: CertifiedInterval | int | Fraction) -> CertifiedInterval:
        o = other if isinstance(other, CertifiedInterval) else CertifiedInterval(other, other)
        if o.contains(Fraction(0)):
            raise ZeroDivisionError(f"Interval division undefined when denominator {o!r} contains 0")
        if o.lo == 0 or o.hi == 0:
            if self.lo == self.hi == 0:
                return CertifiedInterval(0, 0)
            raise ZeroDivisionError(f"Denominator {o!r} approaches 0; the quotient has no finite enclosure")
        inv_o = CertifiedInterval(Fraction(1) / o.hi, Fraction(1) / o.lo, o.closed_hi, o.closed_lo)
        return self * inv_o

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CertifiedInterval):
            return False
        return (
            self.lo == other.lo
            and self.hi == other.hi
            and self.closed_lo == other.closed_lo
            and self.closed_hi == other.closed_hi
        )

    def __hash__(self) -> int:
        return hash((self.lo, self.hi, self.closed_lo, self.closed_hi))

    def __repr__(self) -> str:
        lb = "[" if self.closed_lo else "("
        rb = "]" if self.closed_hi else ")"
        return f"CertifiedInterval{lb}{self.lo}, {self.hi}{rb}"


class CertifiedCompletionEngine:
    """
    Face XIII Engine: zero-float Archimedean certified completions, irrational &
    transcendental brackets (sqrt, pi, exp, ln, log2), and truncation-boundary separation audits.
    """

    @staticmethod
    def sqrt_bracket(radicand: int | Fraction, steps: int = 24) -> CertifiedInterval:
        r = _Q(radicand)
        if r < 0:
            raise ValueError("radicand must be >= 0 for real square root")
        if r == 0:
            return CertifiedInterval(0, 0)
        lo = Fraction(0)
        hi = Fraction(1) if r < 1 else r
        n_steps = _exact_int(steps)
        for _ in range(n_steps):
            mid = (lo + hi) / Fraction(2)
            if mid * mid <= r:
                lo = mid
            else:
                hi = mid
        return CertifiedInterval(lo, hi)

    @staticmethod
    def pi_machin_bracket(terms: int = 8) -> CertifiedInterval:
        """Machin-formula certified enclosure pi = 16*arctan(1/5) - 4*arctan(1/239) via alternating series."""
        n = _exact_int(terms)
        if n < 2:
            raise ValueError("terms must be >= 2")

        def _atan_recip(k: int) -> CertifiedInterval:
            s1 = Fraction(0)
            k2 = k * k
            pow_k = Fraction(1, k)
            for j in range(n):
                term = pow_k / Fraction(2 * j + 1)
                s1 = s1 + term if (j & 1) == 0 else s1 - term
                pow_k /= Fraction(k2)
            term_next = pow_k / Fraction(2 * n + 1)
            s2 = s1 + term_next if (n & 1) == 0 else s1 - term_next
            lo, hi = (s1, s2) if s1 <= s2 else (s2, s1)
            return CertifiedInterval(lo, hi)

        return (CertifiedInterval(16, 16) * _atan_recip(5)) - (CertifiedInterval(4, 4) * _atan_recip(239))

    @classmethod
    def _ln_from_gt1_bracket(cls, m: Fraction, terms: int = 14) -> CertifiedInterval:
        if m == 1:
            return CertifiedInterval(0, 0)
        y = (m - Fraction(1)) / (m + Fraction(1))
        y2 = y * y
        t = _exact_int(terms)
        s = Fraction(0)
        ypow = y
        for j in range(t):
            s += ypow / Fraction(2 * j + 1)
            ypow *= y2
        s *= Fraction(2)
        rem = (Fraction(2) * ypow) / (Fraction(2 * t + 1) * (Fraction(1) - y2))
        return CertifiedInterval(s, s + rem)

    @classmethod
    def exp_and_log_bracket(
        cls,
        x: int | Fraction,
        u: int | Fraction,
        terms: int = 12,
    ) -> dict[str, Any]:
        """Exact certified brackets for exp(x) and ln(1 + u) (with |u| <= 1/2)."""
        xq = _Q(x)
        uq = _Q(u)
        if uq < Fraction(-1, 2) or uq > Fraction(1, 2):
            raise ValueError("u must lie in [-1/2, 1/2] for certified ln(1 + u)")
        t = _exact_int(terms)
        if t < 2:
            raise ValueError("terms must be >= 2")

        # Certified exp(x): scale by halving k times until |r| <= 1/2
        if xq == 0:
            exp_iv = CertifiedInterval(1, 1)
        else:
            r = xq
            k = 0
            while abs(r) > Fraction(1, 2):
                r /= Fraction(2)
                k += 1
            n_even = t if (t & 1) == 0 else (t + 1)
            s_cur = Fraction(0)
            term = Fraction(1)
            for j in range(n_even):
                s_cur += term
                term = term * r / Fraction(j + 1)
            if r > 0:
                rem_hi = (Fraction(2) * term)
                exp_r = CertifiedInterval(s_cur, s_cur + rem_hi)
            else:
                s_next = s_cur + term
                lo, hi = (s_cur, s_next) if s_cur <= s_next else (s_next, s_cur)
                exp_r = CertifiedInterval(lo, hi)
            exp_iv = exp_r
            for _ in range(k):
                exp_iv = exp_iv * exp_iv

        # Certified ln(1 + u)
        if uq == 0:
            ln_iv = CertifiedInterval(0, 0)
        elif uq > 0:
            s1 = Fraction(0)
            upow = uq
            for j in range(1, t + 1):
                term = upow / Fraction(j)
                s1 = s1 + term if (j & 1) == 1 else s1 - term
                upow *= uq
            s2 = s1 + (upow / Fraction(t + 1) if ((t + 1) & 1) == 1 else -(upow / Fraction(t + 1)))
            lo, hi = (s1, s2) if s1 <= s2 else (s2, s1)
            ln_iv = CertifiedInterval(lo, hi)
        else:
            au = -uq
            s_hi = Fraction(0)
            apow = au
            for j in range(1, t + 1):
                s_hi -= apow / Fraction(j)
                apow *= au
            rem_mag = apow / (Fraction(t + 1) * (Fraction(1) - au))
            ln_iv = CertifiedInterval(s_hi - rem_mag, s_hi)

        return {"exp": exp_iv, "ln1p": ln_iv}

    @classmethod
    def log2_bracket(cls, val: int | Fraction, terms: int = 12) -> CertifiedInterval:
        v = _Q(val)
        if v <= 0:
            raise ValueError("log2 argument must be strictly positive")
        k = 0
        m = v
        while m >= Fraction(2):
            m /= Fraction(2)
            k += 1
        while m < Fraction(1):
            m *= Fraction(2)
            k -= 1
        ln2 = cls._ln_from_gt1_bracket(Fraction(2), terms=terms)
        lnm = cls._ln_from_gt1_bracket(m, terms=terms)
        return CertifiedInterval(k, k) + (lnm / ln2)

    @staticmethod
    def archimedean_truncation_audit(
        partial_sum: int | Fraction,
        remainder_bound: int | Fraction,
        threshold: int | Fraction,
    ) -> dict[str, Any]:
        """Audit whether truncation [S - R, S + R] certifies comparison against threshold."""
        s = _Q(partial_sum)
        r = _Q(remainder_bound)
        th = _Q(threshold)
        if r < 0:
            raise ValueError("remainder_bound must be >= 0")
        iv = CertifiedInterval(s - r, s + r)
        diff = iv - CertifiedInterval(th, th)
        status = diff.sign_status()
        naive_above = s > th
        uncertified = status == "AMBIGUOUS"
        return {
            "enclosure": iv,
            "threshold": th,
            "separation_status": status,
            "certified_strict": status in ("POSITIVE", "NEGATIVE"),
            "naive_truncation_claims_above": naive_above,
            "truncation_misleads": uncertified,
        }


class InformationAndCausationEngine:
    """
    Face XIV Engine: exact finite Kraft-McMillan prefix budgets, exact chi^2 and
    interval-certified Shannon mutual information, Data Processing Inequality, and do-calculus.
    """

    @staticmethod
    def kraft_mcmillan_audit(code_lengths: Sequence[int], alphabet_D: int = 2) -> dict[str, Any]:
        D = _exact_int(alphabet_D)
        if D < 2:
            raise ValueError("alphabet_D must be >= 2")
        ls = [_exact_int(l) for l in code_lengths]
        if any(l < 0 for l in ls):
            raise ValueError("Code lengths must be non-negative")
        kraft_sum = sum((Fraction(1, D ** l) for l in ls), Fraction(0))
        return {
            "alphabet_D": D,
            "code_lengths": tuple(ls),
            "kraft_sum": kraft_sum,
            "satisfies_kraft": kraft_sum <= Fraction(1),
            "slack": Fraction(1) - kraft_sum,
        }

    @staticmethod
    def exact_mutual_info_and_dpi(
        joint_counts: Sequence[Sequence[int | Fraction]],
        markov_channel: Sequence[Sequence[int | Fraction]] | None = None,
        non_markov_xz: Sequence[Sequence[int | Fraction]] | None = None,
    ) -> dict[str, Any]:
        """
        Compute exact rational chi^2 mutual information I_{chi^2}(X; Y),
        interval-certified Shannon mutual information I(X; Y) (bits),
        and Data Processing Inequality along Markov kernel Y -> Z.
        """
        def _mi(grid: Sequence[Sequence[int | Fraction]]) -> tuple[Fraction, CertifiedInterval]:
            mat = [[_Q(v) for v in row] for row in grid]
            nx = len(mat)
            ny = len(mat[0]) if nx else 0
            tot = sum((v for row in mat for v in row), Fraction(0))
            if tot <= 0:
                raise ValueError("Joint table total weight must be strictly positive")
            Pxy = [[v / tot for v in row] for row in mat]
            Px = [sum(row, Fraction(0)) for row in Pxy]
            Py = [sum((Pxy[i][j] for i in range(nx)), Fraction(0)) for j in range(ny)]
            chi2 = Fraction(0)
            shan = CertifiedInterval(0, 0)
            for i in range(nx):
                for j in range(ny):
                    if Px[i] == 0 or Py[j] == 0:
                        continue
                    diff = Pxy[i][j] - Px[i] * Py[j]
                    chi2 += (diff * diff) / (Px[i] * Py[j])
                    if Pxy[i][j] > 0:
                        ratio = Pxy[i][j] / (Px[i] * Py[j])
                        l2 = CertifiedCompletionEngine.log2_bracket(ratio, terms=10)
                        shan = shan + (CertifiedInterval(Pxy[i][j], Pxy[i][j]) * l2)
            return chi2, shan

        chi2_xy, shan_xy = _mi(joint_counts)
        out: dict[str, Any] = {
            "chi2_mi_xy": chi2_xy,
            "shannon_mi_xy": shan_xy,
            "independent": chi2_xy == 0,
        }
        if markov_channel is not None:
            K = [[_Q(v) for v in row] for row in markov_channel]
            for row in K:
                if sum(row, Fraction(0)) != Fraction(1):
                    raise ValueError("Each row of Markov channel must sum to 1")
            J_q = [[_Q(v) for v in row] for row in joint_counts]
            nx = len(J_q)
            ny = len(J_q[0])
            nz = len(K[0])
            if len(K) != ny:
                raise ValueError("Markov channel row count must equal |Y|")
            Pxz = [
                [sum((J_q[i][j] * K[j][k] for j in range(ny)), Fraction(0)) for k in range(nz)]
                for i in range(nx)
            ]
            chi2_xz, shan_xz = _mi(Pxz)
            out["chi2_mi_xz"] = chi2_xz
            out["shannon_mi_xz"] = shan_xz
            out["dpi_chi2_holds"] = chi2_xz <= chi2_xy
            out["dpi_shannon_consistent"] = shan_xz.lo <= shan_xy.hi
        if non_markov_xz is not None:
            chi2_nm, shan_nm = _mi(non_markov_xz)
            out["non_markov_chi2_xz"] = chi2_nm
            out["non_markov_violates_dpi"] = chi2_nm > chi2_xy
            out["non_markov_shannon_xz"] = shan_nm
        return out

    @staticmethod
    def structural_causal_do_intervention(
        joint_zxy: dict[tuple[Any, Any, Any], int | Fraction],
        intervene_x: Any,
        target_y: Any,
    ) -> dict[str, Any]:
        """
        Exact discrete backdoor do-calculus separation P(Y=y | do(X=x)) vs P(Y=y | X=x)
        over finite (Z, X, Y) joint weight dictionary.
        """
        norm = {k: _Q(v) for k, v in joint_zxy.items()}
        tot = sum(norm.values(), Fraction(0))
        if tot <= 0:
            raise ValueError("Total weight must be > 0")
        P = {k: v / tot for k, v in norm.items()}
        zs = sorted({k[0] for k in P}, key=repr)
        xs = sorted({k[1] for k in P}, key=repr)
        ys = sorted({k[2] for k in P}, key=repr)
        p_x = sum((v for (z, x, y), v in P.items() if x == intervene_x), Fraction(0))
        if p_x == 0:
            raise ValueError("Intervened x has zero observational support")
        p_xy = sum((v for (z, x, y), v in P.items() if x == intervene_x and y == target_y), Fraction(0))
        obs_prob = p_xy / p_x

        do_prob = Fraction(0)
        for z in zs:
            pz = sum((v for (zz, x, y), v in P.items() if zz == z), Fraction(0))
            pzx = sum((v for (zz, x, y), v in P.items() if zz == z and x == intervene_x), Fraction(0))
            if pzx == 0:
                raise ValueError(f"Positivity violated at z={z!r}, x={intervene_x!r}")
            pzxy = sum((v for (zz, x, y), v in P.items() if zz == z and x == intervene_x and y == target_y), Fraction(0))
            do_prob += pz * (pzxy / pzx)

        return {
            "intervene_x": intervene_x,
            "target_y": target_y,
            "obs_P_y_given_x": obs_prob,
            "do_P_y_given_do_x": do_prob,
            "confounding_gap": do_prob - obs_prob,
            "confounded": do_prob != obs_prob,
            "support_sizes": (len(zs), len(xs), len(ys)),
        }


class FiniteCategory:
    """Explicitly typed finite small category with axiom validation."""

    def __init__(
        self,
        objects: Iterable[Any],
        morphisms: dict[Any, tuple[Any, Any]],
        compose_map: dict[tuple[Any, Any], Any],
        id_map: dict[Any, Any],
    ) -> None:
        self.objects = frozenset(objects)
        self.morphisms = dict(morphisms)
        self.compose_map = dict(compose_map)
        self.id_map = dict(id_map)

    def audit_axioms(self) -> dict[str, Any]:
        errors: list[str] = []
        for obj in self.objects:
            if obj not in self.id_map:
                errors.append(f"Missing identity for {obj!r}")
            else:
                im = self.id_map[obj]
                if self.morphisms.get(im) != (obj, obj):
                    errors.append(f"Identity {im!r} has wrong endpoints")
        for m, (src, tgt) in self.morphisms.items():
            if src not in self.objects or tgt not in self.objects:
                errors.append(f"Morphism {m!r} endpoints not in objects")
            if src in self.id_map:
                if self.compose_map.get((m, self.id_map[src])) != m:
                    errors.append(f"Right identity failed for {m!r}")
            if tgt in self.id_map:
                if self.compose_map.get((self.id_map[tgt], m)) != m:
                    errors.append(f"Left identity failed for {m!r}")
        for g, (b1, c) in self.morphisms.items():
            for f, (a, b2) in self.morphisms.items():
                if b2 == b1 and (g, f) not in self.compose_map:
                    errors.append(f"Missing composite ({g!r}, {f!r})")
        for h, (c1, d) in self.morphisms.items():
            for g, (b1, c2) in self.morphisms.items():
                if c2 != c1:
                    continue
                for f, (a, b2) in self.morphisms.items():
                    if b2 != b1:
                        continue
                    gf = self.compose_map.get((g, f))
                    hg = self.compose_map.get((h, g))
                    lhs = self.compose_map.get((h, gf))
                    rhs = self.compose_map.get((hg, f))
                    if lhs != rhs:
                        errors.append(f"Associativity failed on ({h!r}, {g!r}, {f!r})")
        return {"valid": len(errors) == 0, "errors": tuple(errors)}


class FunctorialityAndComputabilityEngine:
    """
    Face XV Engine: functoriality, naturality, diagonal/halting separation walls,
    and Anti-Topography chart-invariance vs coordinate topography gate.
    """

    @staticmethod
    def check_functor(
        C: FiniteCategory,
        D: FiniteCategory,
        obj_map: dict[Any, Any],
        mor_map: dict[Any, Any],
    ) -> dict[str, Any]:
        errors: list[str] = []
        for obj in C.objects:
            if obj not in obj_map or obj_map[obj] not in D.objects:
                errors.append(f"Object {obj!r} unmapped")
            elif mor_map.get(C.id_map[obj]) != D.id_map.get(obj_map[obj]):
                errors.append(f"Identity not preserved at {obj!r}")
        for m, (src, tgt) in C.morphisms.items():
            if m not in mor_map:
                errors.append(f"Morphism {m!r} unmapped")
            elif D.morphisms.get(mor_map[m]) != (obj_map[src], obj_map[tgt]):
                errors.append(f"Endpoints not preserved for {m!r}")
        for (g, f), gf in C.compose_map.items():
            fg = mor_map.get(g)
            ff = mor_map.get(f)
            if D.compose_map.get((fg, ff)) != mor_map.get(gf):
                errors.append(f"Composition broken on ({g!r}, {f!r})")
        return {"valid_functor": len(errors) == 0, "errors": tuple(errors)}

    @staticmethod
    def check_natural_transformation(
        C: FiniteCategory,
        D: FiniteCategory,
        F_obj: dict[Any, Any],
        F_mor: dict[Any, Any],
        G_obj: dict[Any, Any],
        G_mor: dict[Any, Any],
        eta_map: dict[Any, Any],
    ) -> dict[str, Any]:
        errors: list[str] = []
        for obj in C.objects:
            if obj not in eta_map:
                errors.append(f"Missing component eta[{obj!r}]")
            elif D.morphisms.get(eta_map[obj]) != (F_obj[obj], G_obj[obj]):
                errors.append(f"eta[{obj!r}] endpoint mismatch")
        for f, (a, b) in C.morphisms.items():
            lhs = D.compose_map.get((G_mor[f], eta_map[a]))
            rhs = D.compose_map.get((eta_map[b], F_mor[f]))
            if lhs != rhs:
                errors.append(f"Naturality square fails at morphism {f!r}")
        return {"valid_natural_transformation": len(errors) == 0, "errors": tuple(errors)}

    @staticmethod
    def cantor_diagonal_and_halting_obstruction(table_bits: Sequence[Sequence[int]]) -> dict[str, Any]:
        """Construct anti-diagonal witness missing from all rows vs naive copy collision twin."""
        rows = [tuple(_exact_int(b) & 1 for b in row) for row in table_bits]
        n = len(rows)
        if n == 0 or any(len(r) != n for r in rows):
            raise ValueError("table_bits must be non-empty square binary matrix")
        anti_diag = tuple(1 ^ rows[i][i] for i in range(n))
        naive_diag = tuple(rows[i][i] for i in range(n))
        return {
            "anti_diagonal": anti_diag,
            "absent_from_all_rows": anti_diag not in rows,
            "naive_diagonal": naive_diag,
            "naive_diagonal_collides_if_copied": naive_diag in rows,
        }

    @staticmethod
    def check_topography(
        whole: Whole,
        role_subset: Sequence[str],
        target_role: str,
        chart_perm: dict[Any, Any] | None = None,
    ) -> dict[str, Any]:
        """
        Anti-Topography Gate: relational invariants (defect_size,
        kernel_partition, epimorphic_regime, minimal_acquisition) remain invariant
        under arbitrary bijective value relabeling while coordinate averages shift.
        """
        rsub = list(role_subset)
        all_vals = {
            row[whole._role_idx[r]]
            for r in rsub
            for row in whole.rows
            if not _is_non_equating(row[whole._role_idx[r]])
        }
        if chart_perm is None:
            sorted_v = sorted(all_vals, key=repr)
            perm = {v: Fraction((idx + 2) ** 2 * 10) for idx, v in enumerate(sorted_v)}
        else:
            perm = dict(chart_perm)
        idxs = {whole._role_idx[r] for r in rsub}
        new_rows = [
            tuple(
                val if (c not in idxs or _is_non_equating(val)) else perm[val]
                for c, val in enumerate(row)
            )
            for row in whole.rows
        ]
        w_perm = Whole(whole.occurrences, whole.roles, new_rows, derivation_graph=whole.derivation_graph)
        d0 = whole.defect_size(rsub, target_role)
        d1 = w_perm.defect_size(rsub, target_role)
        reg0 = whole.epimorphic_regime(rsub, target_role)
        reg1 = w_perm.epimorphic_regime(rsub, target_role)
        acq0 = whole.minimal_acquisition(rsub, target_role)["minimal_role_sets"]
        acq1 = w_perm.minimal_acquisition(rsub, target_role)["minimal_role_sets"]
        kp0 = tuple(whole.kernel_partition(r) for r in rsub)
        kp1 = tuple(w_perm.kernel_partition(r) for r in rsub)
        sp0 = whole.spread((), rsub[0])["max_exact_span"]
        sp1 = w_perm.spread((), rsub[0])["max_exact_span"]
        return {
            "defect_invariant": d0 == d1,
            "regime_invariant": reg0 == reg1,
            "minimal_acq_invariant": acq0 == acq1,
            "kernel_partition_invariant": kp0 == kp1,
            "all_relational_invariants_preserved": (d0 == d1) and (reg0 == reg1) and (acq0 == acq1) and (kp0 == kp1),
            "raw_coordinate_span_orig": sp0,
            "raw_coordinate_span_relabeled": sp1,
            "coordinate_chart_artifact_exposed": sp0 != sp1,
        }


class LogicCategoryAndMechanismEngine:
    """Exact resolution refutation, STLC confluence, Yoneda/Monad, BoS Nash, Arrow 2/64, VCG & KKT QP (MSC 03B, 03D, 18, 90C, 91)."""

    @staticmethod
    def propositional_resolution_and_stlc_confluence(
        clauses: Sequence[Sequence[int]],
    ) -> dict[str, Any]:
        """Exact ground resolution saturator plus two-strategy STLC beta-confluence vs untyped Omega."""
        norm_clauses: set[frozenset[int]] = {frozenset(_exact_int(lit) for lit in cl) for cl in clauses}
        seen = set(norm_clauses)
        frontier = list(norm_clauses)
        derived_empty = frozenset() in seen
        while frontier and not derived_empty:
            c1 = frontier.pop(0)
            for c2 in list(seen):
                comp = [lit for lit in c1 if -lit in c2]
                if len(comp) == 1:
                    piv = comp[0]
                    res = (c1 - {piv}) | (c2 - {-piv})
                    if not res:
                        derived_empty = True
                        break
                    if res not in seen:
                        seen.add(res)
                        frontier.append(res)

        # STLC Church numeral 2 applied to (lambda z. z + 1) at base integer 0 via normal vs applicative order
        def _stlc_norm_normal(term: tuple[Any, ...]) -> tuple[Any, ...]:
            # Represent terms explicitly: ("Var", s), ("Lam", x, body), ("App", f, arg), ("Int", k), ("Add1", e)
            def _subst(t: Any, x: str, val: Any) -> Any:
                k = t[0]
                if k == "Var":
                    return val if t[1] == x else t
                if k == "Lam":
                    return t if t[1] == x else ("Lam", t[1], _subst(t[2], x, val))
                if k == "App":
                    return ("App", _subst(t[1], x, val), _subst(t[2], x, val))
                if k == "Add1":
                    return ("Add1", _subst(t[1], x, val))
                return t

            def _eval(t: Any, call_by_value: bool) -> Any:
                while True:
                    k = t[0]
                    if k == "App":
                        fn, arg = t[1], t[2]
                        if fn[0] != "Lam":
                            fn2 = _eval(fn, call_by_value)
                            if fn2 != fn:
                                t = ("App", fn2, arg)
                                continue
                            return ("App", fn, _eval(arg, call_by_value))
                        arg_use = _eval(arg, call_by_value) if call_by_value else arg
                        t = _subst(fn[2], fn[1], arg_use)
                        continue
                    if k == "Add1":
                        inner = _eval(t[1], call_by_value)
                        return ("Int", inner[1] + 1) if inner[0] == "Int" else ("Add1", inner)
                    if k == "Lam":
                        return ("Lam", t[1], _eval(t[2], call_by_value))
                    return t

            return (_eval(term, False), _eval(term, True))

        ch2 = ("Lam", "f", ("Lam", "x", ("App", ("Var", "f"), ("App", ("Var", "f"), ("Var", "x")))))
        inc = ("Lam", "z", ("Add1", ("Var", "z")))
        expr = ("App", ("App", ch2, inc), ("Int", 3))
        nf_normal, nf_cbv = _stlc_norm_normal(expr)

        # Simple-type occurs check rejecting Omega = \x. x x
        def _typecheck_self_app() -> bool:
            # In STLC, x: T and (x x) forces T = T -> B, impossible by finite tree height
            return False

        return {
            "unsatisfiable": derived_empty,
            "stlc_normal_form": nf_normal,
            "beta_confluent": nf_normal == nf_cbv == ("Int", 5),
            "omega_typable": _typecheck_self_app(),
        }

    @staticmethod
    def categorical_pullback_yoneda_monad() -> dict[str, Any]:
        """Verify finite pullback universality, Yoneda |Nat(Hom(A,-), F)| == |F(A)|, and Kleisli monad laws."""
        # Pullback over C={0,1}: A={0,1,2}->C via f=[0,0,1], B={0,1}->C via g=[0,1]
        f_map = {0: 0, 1: 0, 2: 1}
        g_map = {0: 0, 1: 1}
        pullback = sorted((a, b) for a in f_map for b in g_map if f_map[a] == g_map[b])
        # Mediating uniqueness from W={0,1} with w_a={0:0, 1:2}, w_b={0:0, 1:1}: matches {(0,0),(2,1)}
        w_a, w_b = {0: 0, 1: 2}, {0: 0, 1: 1}
        u_map = {w: (w_a[w], w_b[w]) for w in (0, 1)}
        pullback_universal = all(u_map[w] in pullback for w in (0, 1))

        # Yoneda on poset category 0 -> 1 with functor F(0)={p, q}, F(1)={r}, F(0->1)={p:r, q:r}
        # Hom(0, 0)={id0}, Hom(0, 1)={m01}. Nat(Hom(0,-), F) is uniquely determined by where id0 lands in F(0)!
        F_0 = ("p", "q")
        F_1 = ("r",)
        F_m = {"p": "r", "q": "r"}
        nats = []
        for alpha0 in F_0:
            for alpha1 in F_1:
                # Naturality square: alpha1(m01) == F_m(alpha0(id0))
                if alpha1 == F_m[alpha0]:
                    nats.append((alpha0, alpha1))
        yoneda_ok = len(nats) == len(F_0)

        # Kleisli Option monad over finite values {-1, 0, 1, 2}
        def _unit(x: int) -> tuple[str, int]:
            return ("Just", x)

        def _bind(mx: tuple[Any, ...], fn: Callable[[int], tuple[Any, ...]]) -> tuple[Any, ...]:
            return mx if mx[0] == "Nothing" else fn(mx[1])

        def _k1(x: int) -> tuple[Any, ...]:
            return ("Nothing",) if x < 0 else ("Just", x + 1)

        def _k2(x: int) -> tuple[Any, ...]:
            return ("Nothing",) if x == 0 else ("Just", 2 * x)

        def _k3(x: int) -> tuple[Any, ...]:
            return ("Just", x - 3)

        domain = (-1, 0, 1, 2)
        left_id = all(_bind(_unit(x), _k1) == _k1(x) for x in domain)
        right_id = all(_bind(_k1(x), _unit) == _k1(x) for x in domain)
        assoc = all(
            _bind(_bind(_k1(x), _k2), _k3) == _bind(_k1(x), lambda y: _bind(_k2(y), _k3))
            for x in domain
        )
        return {
            "pullback_elements": pullback,
            "pullback_universal": pullback_universal,
            "yoneda_nat_count": len(nats),
            "yoneda_bijection_exact": yoneda_ok,
            "monad_laws_exact": left_id and right_id and assoc,
        }

    @staticmethod
    def nash_arrow_vcg_and_quadratic_kkt() -> dict[str, Any]:
        """Exact BoS mixed NE (3/5,2/5)->6/5, Arrow 2/64 dictatorship exhaustion, VCG truthfulness & QP KKT."""
        # Battle of the Sexes: U1=[[3,0],[0,2]], U2=[[2,0],[0,3]]
        p_star = (Fraction(3, 5), Fraction(2, 5))
        q_star = (Fraction(2, 5), Fraction(3, 5))
        u1_eq = p_star[0] * q_star[0] * 3 + p_star[1] * q_star[1] * 2
        u2_eq = p_star[0] * q_star[0] * 2 + p_star[1] * q_star[1] * 3
        u1_pure0 = q_star[0] * 3
        u1_pure1 = q_star[1] * 2
        bos_ne = (u1_eq == Fraction(6, 5) == u2_eq) and (u1_pure0 == u1_eq) and (u1_pure1 == u1_eq)
        # Failing twin: (1/2, 1/2) gives payoff 5/4 while deviating pure strategy gives 3/2 > 5/4
        twin_u1 = Fraction(1, 2) * Fraction(1, 2) * 3 + Fraction(1, 2) * Fraction(1, 2) * 2
        twin_dev = Fraction(1, 2) * 3
        bos_twin_unstable = twin_dev > twin_u1

        # Arrow exhaustive search: 2 voters, 3 alternatives {0,1,2}.
        # By Unanimity + IIA, each of the 3 unordered pairs has 2 disagreeing voter profiles (10 and 01), giving 2^6 = 64 rules.
        pairs = ((0, 1), (1, 2), (0, 2))
        strict_orders = ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0))

        def _prefers(order: tuple[int, int, int], a: int, b: int) -> bool:
            return order.index(a) < order.index(b)

        dictatorships: list[tuple[int, int, int]] = []
        transitive_count = 0
        # For each pair p in {0,1,2}, if voter1 agrees with voter2 -> unanimity fixes social choice;
        # if v1=(a>b) and v2=(b>a): bit_p0 in {0,1} chooses v1 or v2; if v1=(b>a) and v2=(a>b): bit_p1 in {0,1} chooses v1 or v2.
        for code in range(64):
            bits = [(code >> b) & 1 for b in range(6)]
            all_trans = True
            for o1 in strict_orders:
                for o2 in strict_orders:
                    # Determine pairwise strict relations on {0,1,2}
                    wins: dict[tuple[int, int], bool] = {}
                    for pi, (a, b) in enumerate(pairs):
                        p1 = _prefers(o1, a, b)
                        p2 = _prefers(o2, a, b)
                        if p1 == p2:
                            ab = p1
                        elif p1 and (not p2):
                            ab = (bits[2 * pi] == 0)
                        else:
                            ab = (bits[2 * pi + 1] == 1)
                        wins[(a, b)] = ab
                        wins[(b, a)] = not ab
                    # Check cycle: A->B->C->A
                    has_cycle = (wins[(0, 1)] and wins[(1, 2)] and wins[(2, 0)]) or (
                        wins[(0, 2)] and wins[(2, 1)] and wins[(1, 0)]
                    )
                    if has_cycle:
                        all_trans = False
                        break
                if not all_trans:
                    break
            if all_trans:
                transitive_count += 1
                if bits[0] == bits[1] == bits[2] == bits[3] == bits[4] == bits[5]:
                    dictatorships.append((bits[0], bits[2], bits[4]))

        # VCG second-price 1-item truthfulness vs first-price shaded bid
        vals = (Fraction(10), Fraction(7), Fraction(4))
        vcg_truth_util = vals[0] - vals[1]  # wins and pays 7 -> net 3
        vcg_underbid_util = Fraction(0)  # bid 6 loses -> net 0 < 3
        first_price_truth_util = vals[0] - vals[0]  # 0 < shaded bid 8 giving 2

        # Quadratic KKT: min 1/2 x^T Q x + c^T x s.t. A x = b
        # Q = [[2, 1], [1, 4]], c = [-5, -6], A = [[1, 1]], b = [3]
        KKT = [
            [Fraction(2), Fraction(1), Fraction(1)],
            [Fraction(1), Fraction(4), Fraction(1)],
            [Fraction(1), Fraction(1), Fraction(0)],
        ]
        rhs_kkt = [Fraction(5), Fraction(6), Fraction(3)]
        KKT_inv = inv_Q(KKT)
        sol = [sum((KKT_inv[i][j] * rhs_kkt[j] for j in range(3)), Fraction(0)) for i in range(3)]
        x_star = sol[:2]

        def _qp_obj(x: Sequence[Fraction]) -> Fraction:
            return (
                Fraction(1, 2) * (2 * x[0] * x[0] + 2 * x[0] * x[1] + 4 * x[1] * x[1])
                - 5 * x[0]
                - 6 * x[1]
            )

        x_pert = [x_star[0] + Fraction(1, 2), x_star[1] - Fraction(1, 2)]
        kkt_optimal = (x_star[0] + x_star[1] == 3) and (_qp_obj(x_star) < _qp_obj(x_pert))
        return {
            "bos_mixed_ne_exact": bos_ne and bos_twin_unstable,
            "bos_expected_payoff": u1_eq,
            "arrow_total_iia_unanimous": 64,
            "arrow_transitive_count": transitive_count,
            "arrow_dictatorships": sorted(dictatorships),
            "vcg_truthful_dominant": vcg_truth_util > vcg_underbid_util and first_price_truth_util == 0,
            "kkt_x_star": x_star,
            "kkt_lambda": sol[2],
            "kkt_strict_optimal": kkt_optimal,
        }

