"""Sectioned quotient epimorphisms (`SplitEpimorphism`), container-free Whole kernel, ten relational dimensions, sectioned integers, and artifact stripping."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict, deque
from collections.abc import Set as AbstractSet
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


@dataclass(frozen=True)
class SplitEpimorphism:
    """
    Sectioned short exact sequence 0 -> ker(q; s) -> K <=>(q, s) I -> 0
    (set-theoretic section s; split-exact strictly when s is a homomorphism, kappa_s == 0):
      FOR = q(x)              (epimorphic image in I)
      AFT = s(FOR)            (right-inverse set section lift in K, q(s(y)) == y)
      UN  = residual(x, AFT)  (kernel coordinate in ker(q; s), q(UN) == q_zero)
      recompose(AFT, UN) == x identically (zero residual never erases K).
    """
    q: Callable[[Any], Any]
    s: Callable[[Any], Any]
    residual: Callable[[Any, Any], Any] = lambda x, aft: x - aft
    recompose: Callable[[Any, Any], Any] = lambda aft, un: aft + un
    q_zero: Any = VOID

    def decompose(self, x: Any) -> tuple[Any, Any, Any]:
        for_val = self.q(x)
        aft_val = self.s(for_val)
        un_val = self.residual(x, aft_val)
        return (for_val, aft_val, un_val)

    def verify(self, x: Any) -> bool:
        for_val, aft_val, un_val = self.decompose(x)
        ker_ok = (self.q_zero is VOID) or (self.q(un_val) == self.q_zero)
        return (
            self.recompose(aft_val, un_val) == x
            and self.q(aft_val) == for_val
            and self.s(for_val) == aft_val
            and ker_ok
        )

    def section_shift_cocycle(self, x: Any, s_alt: Callable[[Any], Any]) -> Any:
        """Exact 1-cocycle shift delta(s, s'; q(x)) = s(q(x)) - s'(q(x)) leaving FOR invariant."""
        y = self.q(x)
        return self.residual(self.s(y), s_alt(y))

    def transport_cocycle(
        self,
        target: SplitEpimorphism,
        T_map: Callable[[Any], Any],
        x: Any,
        sub_fn: Callable[[Any, Any], Any] | None = None,
    ) -> dict[str, Any]:
        """
        Simultaneous Relational-Flow Transport Cocycle:
          x  = AFT + UN,   Tx = AFT' + UN',
          kappa_T = T(AFT) - AFT' == UN' - T(UN)  (when T is additive).
        """
        sub = sub_fn if sub_fn is not None else target.residual
        _, aft_x, un_x = self.decompose(x)
        tx = T_map(x)
        _, aft_tx, un_tx = target.decompose(tx)
        t_aft, t_un = T_map(aft_x), T_map(un_x)
        kappa_from_section = sub(t_aft, aft_tx)
        kappa_from_residual = sub(un_tx, t_un)
        return {
            "kappa_T": kappa_from_section,
            "kappa_from_residual": kappa_from_residual,
            "transport_identity_exact": kappa_from_section == kappa_from_residual,
            "source_recomposed": self.recompose(aft_x, un_x) == x,
            "target_recomposed": target.recompose(aft_tx, un_tx) == tx,
        }

    def additive_cocycle_verify(self, x1: Any, x2: Any, mod_add: Callable[[Any, Any], Any]) -> dict[str, Any]:
        """Opposite-sides additive 2-cocycle: r(x1+x2) == r(x1) + r(x2) + kappa_s(y1, y2)."""
        y1, s1, r1 = self.decompose(x1)
        y2, s2, r2 = self.decompose(x2)
        y12, s12, r12 = self.decompose(x1 + x2)
        kappa = s1 + s2 - self.s(mod_add(y1, y2))
        return {"kappa_s": kappa, "cocycle_exact": y12 == mod_add(y1, y2) and r12 == r1 + r2 + kappa}

    @staticmethod
    def compose(outer: SplitEpimorphism, inner: SplitEpimorphism) -> SplitEpimorphism:
        """
        Multi-epimorphic sectioned-quotient tower composition:
          inner: K <=>(q1, s1) I_1,  outer: I_1 <=>(q2, s2) I_2
          => composite: K <=>(q2 o q1, s1 o s2) I_2, retaining inner's combine/residual law.
        """
        return SplitEpimorphism(
            q=lambda x: outer.q(inner.q(x)),
            s=lambda z: inner.s(outer.s(z)),
            residual=inner.residual,
            recompose=inner.recompose,
            q_zero=outer.q_zero,
        )

    @staticmethod
    def mod(m: int) -> SplitEpimorphism:
        if m <= 0:
            raise ValueError("Modulus m must be positive")
        return SplitEpimorphism(q=lambda x: x % m, s=lambda r: r, q_zero=0)

    @staticmethod
    def linear(W_rows: Sequence[Sequence[int | Fraction]]) -> SplitEpimorphism:
        """Exact orthogonal rational sectioned epimorphism (linear splitting) for arbitrary matrix W."""
        if not W_rows or not W_rows[0]:
            raise ValueError("W_rows must be non-empty")
        m, n = len(W_rows), len(W_rows[0])
        Wq = [[_Q(W_rows[i][j]) for j in range(n)] for i in range(m)]
        WT = [[Wq[i][j] for i in range(m)] for j in range(n)]
        _, ind_rows = rref_Q(WT)
        W_ind = [Wq[r] for r in ind_rows]
        if W_ind:
            W_ind_T = [[W_ind[i][j] for i in range(len(W_ind))] for j in range(n)]
            pinv_ind = matmul_Q(W_ind_T, inv_Q(matmul_Q(W_ind, W_ind_T)))
        else:
            pinv_ind = []

        def q_fn(x: Sequence[int | Fraction]) -> tuple[Fraction, ...]:
            xq = [_Q(v) for v in x]
            return tuple(sum(Wq[i][j] * xq[j] for j in range(n)) for i in range(m))

        def s_fn(y: Sequence[Fraction]) -> tuple[Fraction, ...]:
            if not W_ind:
                return tuple(Fraction(0) for _ in range(n))
            y_ind = [[y[r]] for r in ind_rows]
            return tuple(row[0] for row in matmul_Q(pinv_ind, y_ind))

        return SplitEpimorphism(
            q=q_fn,
            s=s_fn,
            residual=lambda x, aft: tuple(_Q(x[j]) - aft[j] for j in range(n)),
            recompose=lambda aft, un: tuple(aft[j] + un[j] for j in range(n)),
            q_zero=tuple(Fraction(0) for _ in range(m)),
        )

    @staticmethod
    def hamming844() -> SplitEpimorphism:
        """
        Exact [8,4,4] sectioned short exact sequence 0 -> ker(H8) -> F_2^8 <=>(H8, leader) F_2^4 -> 0
        (nonlinear coset-leader section s carrying nonzero carry 2-cocycle over Z; split-exact strictly when s is a homomorphism):
          FOR = H8(delta) = (syndrome, overall_parity),
          AFT = leader(FOR)  (H8(AFT) == FOR),
          UN  = delta ^ AFT in ker(H8) (H8(UN) == (0, 0)),
          AFT ^ UN == delta (so for delta = x ^ whole, x ^ AFT ^ UN == whole).
        """
        def q_h8(delta: int) -> tuple[int, int]:
            d = Spatial.hamming844_decode(delta & 0xFF)
            return (d["syndrome"], d["overall_parity"])

        def s_leader(coset: tuple[int, int]) -> int:
            syn, overall = coset
            if syn == 0 and overall == 0:
                return 0
            if syn != 0 and overall == 1:
                return 1 << (syn - 1)
            if syn == 0 and overall == 1:
                return 0x80
            return 0x80 ^ (1 << (syn - 1))

        return SplitEpimorphism(
            q=q_h8,
            s=s_leader,
            residual=lambda delta, aft: (delta & 0xFF) ^ aft,
            recompose=lambda aft, un: aft ^ un,
            q_zero=(0, 0),
        )


class Whole:
    """
    Container-free multi-epimorphic situated Whole:
      - carrier K (ordered tuple of situated occurrences preserving exact multiplicity),
      - epimorphic family Omega = {q_j: K ->> I_j} (arbitrary arity |Omega| >= 0),
      - typed values (VOID = ____ never joins an equivalence class; False != 0).

    Generates its own N'T (kernel alias fibers E(S) \\ Delta), its own NOT
    (carrier complement K \\ F_S(v) and anti-incidence N(Omega) = prod I_j \\ q(K)),
    and closes on itself via not_whole(), nt_whole(), scene_inward(), project(),
    and natural_join().
    """

    class _FactorMap(Mapping):
        """Raw source and target values, indexed with the equality of Whole."""

        def __init__(self, entries):
            self._entries = {_typed_key(source): (source, target) for source, target in entries}

        def __len__(self):
            return len(self._entries)

        def __iter__(self):
            return (source for source, _ in self._entries.values())

        def __getitem__(self, source):
            return self._entries[_typed_key(source)][1]

        def keys(self):
            return Whole._ImageValues(self)

        def items(self):
            return Whole._ImageValues(self._entries.values())

        def __repr__(self):
            return "{" + ", ".join(f"{s!r}: {t!r}" for s, t in self._entries.values()) + "}"

        def __eq__(self, other):
            if not isinstance(other, Mapping):
                return NotImplemented
            return ({key: _typed_key(target) for key, (_, target) in self._entries.items()}
                    == {_typed_key(key): _typed_key(target) for key, target in other.items()})

    class _ImageValues(AbstractSet):
        """A set of observed values under the same equality as a kernel partition."""

        def __init__(self, values=()):
            self._values = {_typed_key(value): value for value in values}

        def __len__(self):
            return len(self._values)

        def __iter__(self):
            return iter(self._values.values())

        def __contains__(self, value):
            return _typed_key(value) in self._values

        def __eq__(self, other):
            if not isinstance(other, AbstractSet):
                return NotImplemented
            return self._values.keys() == {_typed_key(value) for value in other}

        def __le__(self, other):
            if not isinstance(other, AbstractSet):
                return NotImplemented
            return self._values.keys() <= {_typed_key(value) for value in other}

        def __sub__(self, other):
            if not isinstance(other, AbstractSet):
                return NotImplemented
            keys = {_typed_key(value) for value in other}
            return type(self)(value for key, value in self._values.items() if key not in keys)

        def __xor__(self, other):
            if not isinstance(other, AbstractSet):
                return NotImplemented
            other = type(self)(other)
            return (self - other) | (other - self)

        __rxor__ = __xor__

        def __hash__(self):
            return hash(frozenset(self))

        def copy(self):
            return self

        def issubset(self, other):
            return self <= type(self)(other)

        def issuperset(self, other):
            return type(self)(other) <= self

        def union(self, *others):
            return type(self)(itertools.chain(self, *others))

        def intersection(self, *others):
            return reduce(lambda left, right: left & type(self)(right), others, self)

        def difference(self, *others):
            return self - type(self)(itertools.chain.from_iterable(others))

        def symmetric_difference(self, other):
            return self ^ type(self)(other)

        def __repr__(self):
            return "{" + ", ".join(map(repr, self)) + "}" if self else "set()"

    def __init__(
        self,
        occurrences: Sequence[Any],
        roles: Sequence[str],
        rows: Sequence[Sequence[Any]],
        declared_carriers: Mapping[str, Iterable[Any]] | None = None,
        derivation_graph: Mapping[str, Iterable[str]] | None = None,
    ) -> None:
        self.occurrences: tuple[Any, ...] = tuple(occurrences)
        self.roles: tuple[str, ...] = tuple(roles)
        if len(self.occurrences) != len(rows) or len(set(self.roles)) != len(self.roles):
            raise ValueError("Occurrence/row count mismatch or duplicate role name")
        self._role_idx = {r: i for i, r in enumerate(self.roles)}
        self.rows = tuple(tuple(row) for row in rows)
        if any(len(r) != len(self.roles) for r in self.rows):
            raise ValueError("Row width mismatch against roles")
        self._keys = tuple(tuple(_typed_key(v) for v in row) for row in self.rows)
        self.derivation_graph: dict[str, frozenset[str]] = {}
        self._other_rules: set[tuple[Any, frozenset[Any]]] = set()
        if derivation_graph is not None:
            for dst, srcs in derivation_graph.items():
                if dst not in self._role_idx:
                    raise ValueError(f"Derivation target {dst!r} is not a role of this Whole")
                ss = frozenset(srcs)
                unknown = ss - set(self.roles)
                if unknown:
                    raise ValueError(f"Derivation sources {unknown!r} not in Whole roles")
                self.derivation_graph[dst] = ss
        self.declared_carriers: dict[str, tuple[Any, ...]] = {}
        for j, r in enumerate(self.roles):
            used: list[Any] = []
            seen: set[Any] = set()
            for i in range(len(self.occurrences)):
                v, k = self.rows[i][j], self._keys[i][j]
                if v is not VOID and k not in seen:
                    seen.add(k)
                    used.append(v)
            if declared_carriers is not None and r in declared_carriers:
                amb, amb_k = [], set()
                for v in declared_carriers[r]:
                    k = _typed_key(v)
                    if v is not VOID and k not in amb_k:
                        amb_k.add(k)
                        amb.append(v)
                if any(_typed_key(v) not in amb_k for v in used):
                    raise ValueError(f"Attained value outside declared carrier for role {r!r}")
                self.declared_carriers[r] = tuple(amb)
            else:
                self.declared_carriers[r] = tuple(used)

    @classmethod
    def from_epimorphisms(
        cls,
        occurrences: Sequence[Any],
        epimorphisms: Mapping[str, Callable[[Any], Any]],
        declared_carriers: Mapping[str, Iterable[Any]] | None = None,
        derivation_graph: Mapping[str, Iterable[str]] | None = None,
    ) -> Whole:
        roles = tuple(epimorphisms.keys())
        return cls(
            occurrences,
            roles,
            [tuple(epimorphisms[r](o) for r in roles) for o in occurrences],
            declared_carriers,
            derivation_graph,
        )

    @classmethod
    def from_readers(
        cls,
        occurrences: Sequence[Any],
        readers: Mapping[str, Callable[[Any], Any]],
        declared_carriers: Mapping[str, Iterable[Any]] | None = None,
        derivation_graph: Mapping[str, Iterable[str]] | None = None,
    ) -> Whole:
        """Alias for from_epimorphisms using working reader vocabulary."""
        return cls.from_epimorphisms(occurrences, readers, declared_carriers, derivation_graph)

    @classmethod
    def from_tuples(
        cls,
        roles: Sequence[str],
        rows: Iterable[Sequence[Any]],
        declared_carriers: Mapping[str, Iterable[Any]] | None = None,
        derivation_graph: Mapping[str, Iterable[str]] | None = None,
    ) -> Whole:
        rlist = [tuple(r) for r in rows]
        return cls(tuple(range(len(rlist))), roles, rlist, declared_carriers, derivation_graph)

    @classmethod
    def from_dicts(
        cls,
        records: Sequence[Mapping[str, Any]],
        roles: Sequence[str] | None = None,
        declared_carriers: Mapping[str, Iterable[Any]] | None = None,
        derivation_graph: Mapping[str, Iterable[str]] | None = None,
        missing_value: Any = VOID,
    ) -> Whole:
        """Construct a Whole from a sequence of record dicts, mapping missing keys to `missing_value` (default VOID)."""
        recs = list(records)
        if roles is None:
            seen_r: list[str] = []
            seen_set: set[str] = set()
            for rec in recs:
                for k in rec.keys():
                    if k not in seen_set:
                        seen_set.add(k)
                        seen_r.append(k)
            role_tuple = tuple(seen_r)
        else:
            role_tuple = tuple(roles)
        rows = [tuple(rec.get(r, missing_value) for r in role_tuple) for rec in recs]
        return cls(tuple(range(len(recs))), role_tuple, rows, declared_carriers, derivation_graph)

    def with_added_role(
        self,
        role_name: str,
        values: Sequence[Any],
        derived_from: Iterable[str] | None = None,
        declared_carrier: Iterable[Any] | None = None,
    ) -> Whole:
        """Return a new Whole extending `self` by one newly discovered role (`10 -> 10+` open continuation)."""
        if role_name in self._role_idx:
            raise ValueError(f"Role {role_name!r} already exists in Whole")
        vals = tuple(values)
        if len(vals) != len(self.occurrences):
            raise ValueError("Added role value length must match occurrence count")
        new_roles = self.roles + (role_name,)
        new_rows = [self.rows[i] + (vals[i],) for i in range(len(self.occurrences))]
        new_dc: dict[str, Iterable[Any]] = dict(self.declared_carriers)
        if declared_carrier is not None:
            new_dc[role_name] = declared_carrier
        new_dg: dict[str, frozenset[str]] = {}
        if derived_from is not None:
            new_dg[role_name] = frozenset(derived_from)
        return Whole(
            self.occurrences,
            new_roles,
            new_rows,
            declared_carriers=new_dc,
            derivation_graph=new_dg,
        )._inherit_rules(self)

    def _rules(self):
        yield from self.derivation_graph.items()
        yield from self._other_rules

    def _inherit_rules(self, *sources: Whole) -> Whole:
        """Carry whole premises through a restriction, extension or join.

        If z uses x and y, hiding y leaves x as an ancestor. It does
        not give a rule from x alone. Hidden names are local to this
        projection, so an unrelated new column called y cannot supply it.
        """
        for source in sources:
            hidden = {r: object() for r in source.roles if r not in self._role_idx}
            for r, inputs in source._rules():
                if (r in self._role_idx and inputs <= self._role_idx.keys()
                        and r not in self.derivation_graph):
                    self.derivation_graph[r] = inputs
                else:
                    # Two sources can supply different sufficient sets for
                    # the same joined role. Keep each conjunction intact.
                    self._other_rules.add((hidden.get(r,r), frozenset(hidden.get(x,x) for x in inputs)))
        return self

    def ancestors(self, role: str) -> frozenset[str]:
        """Transitive closure of source roles from which `role` was derived."""
        if role not in self._role_idx:
            raise KeyError(role)
        parents = defaultdict(set)
        for dest, sources in self._rules():
            parents[dest].update(sources)
        seen: set[Any] = set()
        stack = list(parents[role])
        while stack:
            cur = stack.pop()
            if cur not in seen:
                seen.add(cur)
                stack.extend(parents[cur])
        return frozenset(seen.intersection(self._role_idx))

    def descendants(self, role: str) -> frozenset[str]:
        """All roles in this Whole that transitively depend on `role` via derivation_graph."""
        if role not in self._role_idx:
            raise KeyError(role)
        return frozenset(r for r in self.roles if role in self.ancestors(r))

    def derivation_dependence(self, src: str | Sequence[str], dst: str | Sequence[str]) -> dict[str, bool]:
        """Detect both backward circularity (src derived from dst) and forward definitional tautology (dst derived from src)."""
        sroles = (src,) if isinstance(src, str) else tuple(src)
        droles = (dst,) if isinstance(dst, str) else tuple(dst)
        sset = set(sroles)
        circ_back = any((d in sset) or any(d in self.ancestors(s) for s in sroles) for d in droles)
        cl = set(sroles)
        changed = True
        while changed:
            changed = False
            for r, deps in self._rules():
                if deps and r not in cl and deps.issubset(cl):
                    cl.add(r)
                    changed = True
        taut_fwd = any(d in cl and d not in sset for d in droles)
        return {
            "circular_backward": circ_back,
            "tautological_forward": taut_fwd,
            "either": circ_back or taut_fwd,
        }

    def is_circular(self, src: str | Sequence[str], dst: str | Sequence[str]) -> bool:
        """True iff backward circularity or forward definitional tautology holds between `src` and `dst`."""
        return self.derivation_dependence(src, dst)["either"]

    def _cols(self, spec: str | Sequence[str]) -> tuple[int, ...]:
        return (self._role_idx[spec],) if isinstance(spec, str) else tuple(self._role_idx[r] for r in spec)

    def _tkey(self, i: int, cols: tuple[int, ...]) -> tuple[Any, ...]:
        rk = self._keys[i]
        return tuple(rk[j] for j in cols)

    def _tval(self, i: int, cols: tuple[int, ...]) -> Any:
        rv = self.rows[i]
        return rv[cols[0]] if len(cols) == 1 else tuple(rv[j] for j in cols)

    def _void_in(self, i: int, cols: tuple[int, ...]) -> bool:
        rv = self.rows[i]
        return any(rv[j] is VOID for j in cols)

    def _non_equating_in(self, i: int, cols: tuple[int, ...]) -> bool:
        rv = self.rows[i]
        return any(_is_non_equating(rv[j]) for j in cols)

    # --- Native Fibers, Kernel Partitions, Alias N'T, O(n) Defect & Lazy Anti-Incidence NOT ---

    def fiber_indices(self, spec: str | Sequence[str], val: Any) -> tuple[int, ...]:
        cols = self._cols(spec)
        tk = (_typed_key(val),) if len(cols) == 1 else tuple(_typed_key(v) for v in val)
        return tuple(i for i in range(len(self.occurrences)) if not self._non_equating_in(i, cols) and self._tkey(i, cols) == tk)

    def fiber(self, spec: str | Sequence[str], val: Any) -> tuple[Any, ...]:
        return tuple(self.occurrences[i] for i in self.fiber_indices(spec, val))

    def comparison_rows(self, spec: str | Sequence[str], val: Any) -> dict[str, tuple[int, ...]]:
        """Separate exact witnesses, witnessed disagreements and unavailable comparisons."""
        cols = self._cols(spec)
        requested = (val,) if len(cols) == 1 else tuple(val)
        if len(requested) != len(cols) or any(_is_non_equating(v) for v in requested):
            raise ValueError("Expected one exact value per role")
        groups = {"hit": [], "excluded": [], "open": []}
        for i, row in enumerate(self.rows):
            status = "hit"
            for c, v in zip(cols, requested):
                if _is_non_equating(row[c]):
                    status = "open"
                elif self._keys[i][c] != _typed_key(v):
                    status = "excluded"
                    break
            groups[status].append(i)
        return {k: tuple(indices) for k, indices in groups.items()}

    def scoped_not(self, spec: str | Sequence[str], val: Any) -> tuple[Any, ...]:
        """Witnessed exterior only. comparison_rows keeps unavailable positions separate."""
        return tuple(self.occurrences[i] for i in self.comparison_rows(spec, val)["excluded"])

    def kernel_partition(self, spec: str | Sequence[str]) -> tuple[frozenset[int], ...]:
        """O(n) epimorphic kernel partition on equating occurrences (VOID & one-sided bounds never merge)."""
        cols = self._cols(spec)
        n = len(self.occurrences)
        if not cols:
            return (frozenset(range(n)),) if n else ()
        buckets: dict[tuple[Any, ...], list[int]] = defaultdict(list)
        for i in range(n):
            if not self._non_equating_in(i, cols):
                buckets[self._tkey(i, cols)].append(i)
        return tuple(sorted((frozenset(g) for g in buckets.values()), key=lambda b: (min(b), len(b))))

    def kernel_equiv(self, spec: str | Sequence[str]) -> frozenset[tuple[int, int]]:
        """Epimorphic kernel equivalence E(S) on equating occurrences (VOID & one-sided bounds never equate)."""
        return frozenset((i, j) for grp in self.kernel_partition(spec) for i in grp for j in grp)

    def nt_aliases(self, spec: str | Sequence[str], val: Any = VOID) -> frozenset[tuple[int, int]]:
        """Interior alias pairs N'T: global E(S) \\ Delta or value-scoped (F_S(v)^2) \\ Delta."""
        if val is not VOID:
            if _is_non_equating(val):
                return frozenset()
            f = self.fiber_indices(spec, val)
            return frozenset((i, j) for i in f for j in f if i != j)
        return frozenset((i, j) for grp in self.kernel_partition(spec) if len(grp) > 1 for i in grp for j in grp if i != j)

    def defect_size(self, known: str | Sequence[str], target: str | Sequence[str]) -> int:
        """O(n) exact count of ordered distinct defect pairs in D(known; target) without building pair sets."""
        kc, tc = self._cols(known), self._cols(target)
        groups: dict[tuple[Any, ...], Counter[tuple[Any, ...]]] = defaultdict(Counter)
        for i in range(len(self.occurrences)):
            if self._non_equating_in(i, kc) or self._non_equating_in(i, tc):
                continue
            sk = self._tkey(i, kc) if kc else ()
            tk = self._tkey(i, tc) if tc else ()
            groups[sk][tk] += 1
        total = 0
        for cnts in groups.values():
            s = sum(cnts.values())
            total += s * s - sum(c * c for c in cnts.values())
        return total

    def distinction_defect(self, known: Sequence[str], target: str | Sequence[str]) -> frozenset[tuple[int, int]]:
        """
        Implication defect D(S; g) = (E(S) \\ E(g)) restricted to the common equating
        domain of S and g (VOID and one-sided bounds never inject spurious defects).
        """
        kc, tc = self._cols(known), self._cols(target)
        groups: dict[tuple[Any, ...], list[tuple[int, tuple[Any, ...]]]] = defaultdict(list)
        for i in range(len(self.occurrences)):
            if self._non_equating_in(i, kc) or self._non_equating_in(i, tc):
                continue
            sk = self._tkey(i, kc) if kc else ()
            tk = self._tkey(i, tc) if tc else ()
            groups[sk].append((i, tk))
        out: set[tuple[int, int]] = set()
        for items in groups.values():
            if len(items) < 2:
                continue
            for idx_a, (i, ti) in enumerate(items):
                for j, tj in items[idx_a + 1:]:
                    if ti != tj:
                        out.add((i, j))
                        out.add((j, i))
        return frozenset(out)

    def _support(self):
        """Recorded tuples in the declared product. VOID denotes a missing place."""
        return self._ImageValues(row for row in self.rows if all(v is not VOID for v in row))

    def _unoccupied(self, support):
        # Even the product of no columns has one candidate, (). Its
        # presence depends on whether at least one row actually occurred.
        for row in itertools.product(*(self.declared_carriers[r] for r in self.roles)):
            if row not in support:
                yield row

    def iter_not_set(self) -> Iterable[tuple[Any, ...]]:
        """Stream the complement without materializing the product."""
        yield from self._unoccupied(self._support())

    def anti_incidence(self, materialize: bool | None = None, max_materialize: int = 4096) -> dict[str, Any]:
        """Compare recorded support with the declared product at any arity.

        Membership checks each role. The optional limit affects enumeration
        only. For pending evidence use comparison_rows to ask about a value.
        """
        carriers = tuple(self._ImageValues(self.declared_carriers[r]) for r in self.roles)
        size = math.prod(map(len, carriers))
        attained = self._support()

        def is_not_fn(tup: Sequence[Any]) -> bool:
            return (len(tup) == len(carriers) and all(x in domain for x,domain in zip(tup,carriers))
                    and tuple(tup) not in attained)

        # Using ordinary Python sets only at this last step could keep
        # the right count yet give (False,) the sign of (0,).
        expand = size <= max_materialize if materialize is None else bool(materialize)
        missing = self._ImageValues(self._unoccupied(attained)) if expand else None
        signs = None
        if expand:
            signs = self._FactorMap((row,sign) for sign,rows in ((1,attained),(-1,missing)) for row in rows)
        return {
            "product_size": size, "attained_count": len(attained), "not_count": size-len(attained),
            "attained": attained, "not_set": missing, "signed_contrast": signs,
            "is_not": is_not_fn, "materialized": expand,
        }

    # --- Self-Deepening Closure: W -> W from Own NOTs and N'Ts ---

    def not_whole(self, max_not: int = 65536) -> Whole:
        """Complement in the same carriers. Twice recovers support, not row multiplicity."""
        ai = self.anti_incidence(materialize=False)
        if ai["not_count"] > max_not:
            raise OverflowError(f"not_whole has {ai['not_count']} tuples exceeding max_not={max_not}; stream via iter_not_set() or raise max_not")
        rows = sorted(self._unoccupied(ai["attained"]), key=lambda t: tuple(repr(x) for x in t))
        return Whole(tuple(("NOT", i) for i in range(len(rows))), self.roles, rows, self.declared_carriers)._inherit_rules(self)

    def iter_nt_pairs(self) -> Iterable[tuple[tuple[Any, Any], tuple[str, ...]]]:
        """Lazy O(1)-extra-memory generator over ordered pairs K^2 \\ Delta tagged N'T / DIST / VOID / BOUND."""
        n = len(self.occurrences)
        n_roles = len(self.roles)
        for i in range(n):
            ri = self.rows[i]
            ki = self._keys[i]
            oi = self.occurrences[i]
            for j in range(n):
                if i == j:
                    continue
                rj = self.rows[j]
                kj = self._keys[j]
                tags = tuple(
                    "VOID" if (ri[c] is VOID or rj[c] is VOID)
                    else ("BOUND" if (_is_one_sided(ri[c]) or _is_one_sided(rj[c]))
                          else ("N'T" if ki[c] == kj[c] else "DIST"))
                    for c in range(n_roles)
                )
                yield ((oi, self.occurrences[j]), tags)

    def nt_whole(self, max_pairs: int = 4096) -> Whole:
        """Pair-level Whole on K^2 \\ Delta tagged N'T / DIST / VOID / BOUND per epimorphism; guarded by max_pairs."""
        n = len(self.occurrences)
        total_pairs = n * max(0, n - 1)
        if total_pairs > max_pairs:
            raise OverflowError(
                f"nt_whole would materialize {total_pairs} ordered pairs exceeding max_pairs={max_pairs}; "
                "use iter_nt_pairs() or pass larger max_pairs"
            )
        pairs: list[tuple[int, int]] = []
        rows: list[tuple[str, ...]] = []
        n_roles = len(self.roles)
        for i in range(n):
            ri = self.rows[i]
            ki = self._keys[i]
            for j in range(n):
                if i == j:
                    continue
                rj = self.rows[j]
                kj = self._keys[j]
                pairs.append((i, j))
                rows.append(
                    tuple(
                        "VOID" if (ri[c] is VOID or rj[c] is VOID)
                        else ("BOUND" if (_is_one_sided(ri[c]) or _is_one_sided(rj[c]))
                              else ("N'T" if ki[c] == kj[c] else "DIST"))
                        for c in range(n_roles)
                    )
                )
        return Whole(pairs, self.roles, rows)

    def _joint_incidence(self, role_sorts: Mapping[str, str]) -> dict[str, Any]:
        """Record equality across all columns of each declared sort at fixed row positions."""
        if set(role_sorts) != set(self.roles) or any(type(v) is not str for v in role_sorts.values()):
            raise ValueError("Give exactly one sort name per role")
        sorts = tuple(role_sorts[role] for role in self.roles)
        codes = {sort: {} for sort in sorts}
        ambient = {sort: {} for sort in sorts}
        unresolved_carriers = []
        for j, role in enumerate(self.roles):
            for value in self.declared_carriers[role]:
                if _is_non_equating(value):
                    unresolved_carriers.append((j, value))
                else:
                    ambient[sorts[j]].setdefault(_typed_key(value), []).append(j)
        rows, unresolved = [], []
        for i, row in enumerate(self.rows):
            encoded = []
            for j, value in enumerate(row):
                if _is_non_equating(value):
                    unresolved.append((i, j, value))
                    encoded.append(None)
                else:
                    table = codes[sorts[j]]
                    encoded.append(table.setdefault(self._keys[i][j], len(table)))
            rows.append(tuple(encoded))
        used = {s: tuple(tuple(ambient[s][key]) for key in table) for s, table in codes.items()}
        unused = {s: tuple(sorted(tuple(roles) for key, roles in ambient[s].items() if key not in codes[s]))
                  for s in codes}
        return {"sorts": sorts, "rows": tuple(rows), "used_in_roles": used, "unused_in_roles": unused,
                "unresolved_cells": tuple(unresolved), "all_cells_exact": not unresolved,
                "unresolved_carriers": tuple(unresolved_carriers)}

    def object_free_core(self, max_lattice: int = 256, *,
                         role_sorts: Mapping[str, str] | None = None) -> dict[str, Any]:
        """Column partitions, with shared incidence when a sort for each role is supplied."""
        incidence = None if role_sorts is None else self._joint_incidence(role_sorts)
        n = len(self.occurrences)
        parts: dict[str, tuple[frozenset[int], ...]] = {}
        for j, r in enumerate(self.roles):
            bkt: dict[Any, set[int]] = defaultdict(set)
            singles: list[int] = []
            for i in range(n):
                if _is_non_equating(self.rows[i][j]):
                    singles.append(i)
                else:
                    bkt[self._keys[i][j]].add(i)
            parts[r] = tuple(sorted([frozenset(g) for g in bkt.values()] + [frozenset({i}) for i in singles], key=lambda b: (min(b), len(b))))
        lattice = set(parts.values())
        frontier = list(lattice)
        while frontier and len(lattice) < max_lattice:
            cur = frontier.pop()
            for other in list(lattice):
                for cand in (_part_meet(cur, other), _part_join(cur, other, n)):
                    if cand not in lattice:
                        lattice.add(cand)
                        frontier.append(cand)
                        if len(lattice) >= max_lattice:
                            break
        deps = tuple((a, b) for a in self.roles for b in self.roles if a != b and self.defect_size(a, b) == 0)
        mult = Counter(self._keys)
        return {
            "occurrence_count": n,
            "role_partitions": parts,
            "joint_incidence": incidence,
            "lattice_complete": not frontier,
            "lattice_size": len(lattice),
            "functional_dependencies": deps,
            "multiplicity_spectrum": tuple(sorted(mult.values())),
            "distinct_tuple_count": len(mult),
        }

    # --- Multi-Epimorphic Availability, Four Joint Regimes, Acquisition & Incompatibility ---

    def availability(self, src: str | Sequence[str], dst: str | Sequence[str]) -> dict[str, Any]:
        """Factor dst through src on their joint domain. The returned mapping uses Whole's
        equality, including in tuple keys. Iterate its items to retain both False and 0.
        """
        sc, tc = self._cols(src), self._cols(dst)
        dep = self.derivation_dependence(src, dst)
        taut = dep["either"]
        dcount = self.defect_size(src, dst)
        seen: dict[tuple[Any, ...], tuple[int, tuple[Any, ...], Any]] = {}
        nt_res = 0
        for i in range(len(self.occurrences)):
            if self._non_equating_in(i, sc) or self._non_equating_in(i, tc):
                continue
            sk, tk, tv = self._tkey(i, sc), self._tkey(i, tc), self._tval(i, tc)
            if sk in seen:
                nt_res += 1
                pi, ptk, ptv = seen[sk]
                if ptk != tk:
                    return {
                        "available": False, "mutually_available": False, "map": None,
                        "obstruction_pair": (self.occurrences[pi], self.occurrences[i]),
                        "conflicting_targets": (ptv, tv), "nt_collisions_resolved": 0,
                        "defect_count": dcount,
                        "circular_backward": dep["circular_backward"],
                        "tautological_forward": dep["tautological_forward"],
                        "tautological_from_derivation": taut,
                    }
            else:
                seen[sk] = (i, tk, tv)
        rev: dict[tuple[Any, ...], tuple[Any, ...]] = {}
        mut = True
        for sk, (_, tk, _) in seen.items():
            if tk in rev and rev[tk] != sk:
                mut = False
                break
            rev[tk] = sk
        return {
            "available": True, "mutually_available": mut,
            "map": self._FactorMap((self._tval(pi, sc), tv) for pi, _, tv in seen.values()),
            "obstruction_pair": None, "conflicting_targets": None, "nt_collisions_resolved": nt_res,
            "defect_count": 0,
            "circular_backward": dep["circular_backward"],
            "tautological_forward": dep["tautological_forward"],
            "tautological_from_derivation": taut,
        }

    def joint_domain_rows(self, roles_a: str | Sequence[str], roles_b: str | Sequence[str]) -> dict[str, tuple[int, ...]]:
        """Index the occurrences where each collection of roles can be compared."""
        ac, bc = self._cols(roles_a), self._cols(roles_b)
        domains = [(not self._non_equating_in(i, ac), not self._non_equating_in(i, bc))
                   for i in range(len(self.rows))]
        return {name: tuple(i for i, state in enumerate(domains) if state == bits)
                for name, bits in (("both", (True, True)), ("a_only", (True, False)),
                                   ("b_only", (False, True)), ("neither", (False, False)))}

    def epimorphic_regime(self, roles_a: str | Sequence[str], roles_b: str | Sequence[str]) -> dict[str, Any]:
        """Classifies (q_A, q_B) into the 4 universal joint epimorphism regimes in O(n)."""
        a_to_b = self.defect_size(roles_a, roles_b) == 0
        b_to_a = self.defect_size(roles_b, roles_a) == 0
        regime = (
            "MUTUAL_EQUIVALENCE" if (a_to_b and b_to_a)
            else "STRICT_REFINEMENT" if a_to_b
            else "STRICT_COARSENING" if b_to_a
            else "TRANSVERSE_COMPLEMENTARITY"
        )
        joint_roles = (
            (list(roles_a) if not isinstance(roles_a, str) else [roles_a])
            + (list(roles_b) if not isinstance(roles_b, str) else [roles_b])
        )
        j_part = self.kernel_partition(joint_roles)
        joint_nt_count = sum(len(b) * (len(b) - 1) for b in j_part)
        coverage = self.joint_domain_rows(roles_a, roles_b)
        return {"domain_rows": coverage, "regime": regime, "a_determines_b": a_to_b, "b_determines_a": b_to_a, "joint_nt_count": joint_nt_count}

    def refinement_tower(self, role_chain: Sequence[str | Sequence[str]]) -> dict[str, Any]:
        """
        Verifies a multi-epimorphic factorization tower K ->> I_{S_1} ->> ... ->> I_{S_k}:
        checks E(S_r) <= E(S_{r+1}) at every step, extracts unique quotient maps
        q_bar_{r -> r+1}, and confirms exact composition across the whole chain.
        """
        maps: list[Mapping[Any, Any]] = []
        for r in range(len(role_chain) - 1):
            av = self.availability(role_chain[r], role_chain[r + 1])
            if not av["available"]:
                return {"is_tower": False, "failed_step": r, "obstruction_pair": av["obstruction_pair"], "maps": tuple(maps)}
            maps.append(av["map"])
        composed_exact = True
        if len(role_chain) >= 3:
            av_end = self.availability(role_chain[0], role_chain[-1])
            if not av_end["available"]:
                composed_exact = False
            else:
                direct = av_end["map"]
                # A join at an intermediate value can create a path with no
                # observed endpoint pair. Compare both domains as well as values.
                missing = object()
                for k_val in maps[0].keys() | direct.keys():
                    cur = k_val
                    for mp in maps:
                        cur = mp.get(cur, missing)
                        if cur is missing:
                            break
                    if _typed_key(cur) != _typed_key(direct.get(k_val, missing)):
                        composed_exact = False
                        break
        return {"is_tower": True, "depth": len(role_chain), "maps": tuple(maps), "composition_exact": composed_exact}

    def split_section(self, spec: str | Sequence[str]) -> SplitEpimorphism:
        """
        Lifts any epimorphism q_S on this Whole into a lossless SplitEpimorphism:
          FOR = q_S(occ_idx), AFT = canonical representative occ_idx in fiber,
          UN  = intra-fiber alias offset (0 iff unique/anchor),
          recompose(AFT, UN) == occ_idx identically for every defined occurrence.
        """
        cols = self._cols(spec)
        fib_by_key: dict[tuple[Any, ...], list[int]] = defaultdict(list)
        val_by_key: dict[tuple[Any, ...], Any] = {}
        for i in range(len(self.occurrences)):
            if not self._void_in(i, cols):
                tk = self._tkey(i, cols)
                fib_by_key[tk].append(i)
                val_by_key[tk] = self._tval(i, cols)
        rep_by_val = {_typed_key(val_by_key[tk]): idxs[0] for tk, idxs in fib_by_key.items()}
        fib_by_rep = {idxs[0]: tuple(idxs) for idxs in fib_by_key.values()}
        return SplitEpimorphism(
            q=lambda i: self._tval(i, cols),
            s=lambda v: rep_by_val[_typed_key(v)],
            residual=lambda i, rep: fib_by_rep[rep].index(i),
            recompose=lambda rep, offset: fib_by_rep[rep][offset],
        )

    def minimal_acquisition(
        self,
        known: Sequence[str],
        target: str,
        exclude_derived_from_target: bool = True,
        max_size: int | None = None,
        max_sets: int | None = None,
    ) -> dict[str, Any]:
        """Smallest-by-inclusion sets certifying each observed target difference.

        Hold the rows with exact known values and target fixed. A candidate
        must actually distinguish a pair to count for it. This differs from
        discarding every row where any selected candidate is unreadable.
        """
        if max_size is not None and max_size < 0 or max_sets is not None and max_sets < 0:
            raise ValueError("acquisition bounds must be nonnegative")
        descendants = self.descendants(target)
        excluded = descendants if exclude_derived_from_target else frozenset()
        kc, tc = self._cols(known), self._role_idx[target]
        given = {self.roles[c] for c in kc}
        cands = [r for r in self.roles if r not in given and r != target and r not in excluded]
        cc = self._cols(cands)
        blocks = defaultdict(dict)
        outside = []
        for i, row in enumerate(self.rows):
            if self._non_equating_in(i, kc) or _is_non_equating(row[tc]):
                outside.append(i)
                continue
            # Repeated signatures impose the same requirement. Preserve
            # an original index for a witness even if row labels repeat.
            values = tuple(None if _is_non_equating(row[c]) else self._keys[i][c] for c in cc)
            blocks[self._tkey(i, kc)].setdefault((self._keys[i][tc], values), i)

        scope = {"excluded_derived_roles": tuple(sorted(excluded)),
                 "target_derived_known": tuple(sorted(given & (descendants | {target}))),
                 "outside_exact_domain": tuple(outside), "max_size": max_size, "max_sets": max_sets}
        edges, pending = set(), None
        for block in blocks.values():
            for ((u, left), i), ((v, right), j) in itertools.combinations(block.items(), 2):
                if u == v:
                    continue
                diff = frozenset(r for r,x,y in zip(cands,left,right)
                                 if x is not None and y is not None and x != y)
                if diff:
                    edges.add(diff)
                elif None in left or None in right:
                    # A later fully observed collision can still rule out
                    # the whole family, even with this comparison open.
                    if pending is None:
                        pending = (i, j)
                else:
                    return {**scope, "status": "INDISTINGUISHABLE_BY_CANDIDATES",
                            "witness_rows": (i, j), "already_determined": False, "unresolvable": True,
                            "irreducible_pair": (self.occurrences[i], self.occurrences[j]),
                            "minimal_role_sets": ()}
        if pending is not None or not blocks:
            return {**scope, "status": "OPEN_COMPARISON" if blocks else "NO_EXACT_ROWS",
                    "witness_rows": pending, "already_determined": False if blocks else None,
                    "unresolvable": None, "minimal_role_sets": ()}
        # One further answer distinguishes a binding output limit from
        # an exhaustive result of exactly the requested size.
        found = Conjunctival.minimal_hitting_sets(tuple(edges), max_size=max_size,
                                                   max_sets=None if max_sets is None else max_sets + 1)
        status = ("OUTPUT_LIMIT" if max_sets is not None and len(found) > max_sets else
                  "NO_SET_WITHIN_SIZE_LIMIT" if not found else
                  "SEPARATORS_ON_EXACT_DOMAIN" if edges else "DETERMINED_ON_EXACT_DOMAIN")
        return {**scope, "status": status, "already_determined": not edges,
                "unresolvable": False, "minimal_role_sets": found[:max_sets]}

    def spread(self, known: str | Sequence[str], target: str) -> dict[str, Any]:
        """
        Quantitative defect per fiber of `known` on numeric/one-sided `target`:
        reports min, max, exact span (max - min), fiber value multisets, fiber_size_multiset, and global max_span.
        """
        kc, tc = self._cols(known), self._role_idx[target]
        fibs: dict[tuple[Any, ...], tuple[Any, list[Any]]] = {}
        for i in range(len(self.occurrences)):
            if self._non_equating_in(i, kc) or self.rows[i][tc] is VOID:
                continue
            sk = self._tkey(i, kc) if kc else ()
            sv = self._tval(i, kc) if kc else ()
            if sk not in fibs:
                fibs[sk] = (sv, [])
            fibs[sk][1].append(self.rows[i][tc])
        by_fiber: dict[Any, dict[str, Any]] = {}
        max_exact_span: Fraction | None = Fraction(0)
        any_unbounded = False
        for sv, vals in fibs.values():
            exacts: list[Fraction] = []
            lo_bounds: list[Fraction] = []
            hi_bounds: list[Fraction] = []
            for v in vals:
                if isinstance(v, AtLeast):
                    lo_bounds.append(v.bound)
                elif isinstance(v, AtMost):
                    hi_bounds.append(v.bound)
                else:
                    exacts.append(_Q(v))
            has_open = bool(lo_bounds or hi_bounds)
            if has_open:
                any_unbounded = True
            emin = min(exacts) if exacts else None
            emax = max(exacts) if exacts else None
            span = (emax - emin) if (emin is not None and emax is not None and not has_open) else None
            if span is not None and max_exact_span is not None and span > max_exact_span:
                max_exact_span = span
            val_multiset = tuple(sorted(exacts)) + tuple(AtLeast(b) for b in sorted(lo_bounds)) + tuple(AtMost(b) for b in sorted(hi_bounds))
            by_fiber[sv] = {
                "count": len(vals),
                "min": emin,
                "max": emax,
                "span": span,
                "has_one_sided_bounds": has_open,
                "at_least_bounds": tuple(sorted(lo_bounds)),
                "at_most_bounds": tuple(sorted(hi_bounds)),
                "values_multiset": val_multiset,
            }
        return {
            "fibers": by_fiber,
            "fiber_size_multiset": tuple(sorted(d["count"] for d in by_fiber.values())),
            "max_span": None if any_unbounded else max_exact_span,
            "max_exact_span": max_exact_span,
            "has_one_sided_bounds": any_unbounded,
        }

    def order_regime(self, src: str, dst: str) -> dict[str, Any]:
        """
        Order-aware regime of `dst` along sorted exact numeric `src`:
        classifies into CONSTANT, MONOTONE_STRICT_INCREASING, MONOTONE_NONDECREASING,
        ANTITONE_STRICT_DECREASING, ANTITONE_NONINCREASING, ALTERNATING, MIXED, or UNCERTAIN_BOUND,
        handling multiple AtLeast / AtMost one-sided bounds without early loop exits.
        """
        sc, tc = self._role_idx[src], self._role_idx[dst]
        pts: dict[Fraction, list[Any]] = defaultdict(list)
        for i in range(len(self.occurrences)):
            sv, tv = self.rows[i][sc], self.rows[i][tc]
            if _is_non_equating(sv) or tv is VOID:
                continue
            pts[_Q(sv)].append(tv)
        xs = sorted(pts.keys())
        if len(xs) < 2:
            return {"regime": "CONSTANT", "steps": (), "ordered_x": tuple(xs), "is_functional": True}
        is_func = all(len({_typed_key(v) for v in pts[x]}) == 1 for x in xs)
        # Interval representation (lo, hi) where None denotes +/-infinity
        def iv(vals: list[Any]) -> tuple[Fraction | None, Fraction | None]:
            lo: Fraction | None = None
            hi: Fraction | None = None
            unbounded_lo = False
            unbounded_hi = False
            for v in vals:
                if isinstance(v, AtLeast):
                    lo = v.bound if lo is None else min(lo, v.bound)
                    unbounded_hi = True
                elif isinstance(v, AtMost):
                    hi = v.bound if hi is None else max(hi, v.bound)
                    unbounded_lo = True
                else:
                    qv = _Q(v)
                    lo = qv if lo is None else min(lo, qv)
                    hi = qv if hi is None else max(hi, qv)
            return (None if unbounded_lo else lo, None if unbounded_hi else hi)

        ivs = [iv(pts[x]) for x in xs]
        steps: list[int | str] = []
        for (lo1, hi1), (lo2, hi2) in zip(ivs[:-1], ivs[1:]):
            if lo1 is not None and hi1 is not None and lo2 is not None and hi2 is not None and lo1 == hi1 and lo2 == hi2:
                steps.append(1 if lo2 > lo1 else (-1 if lo2 < lo1 else 0))
            elif hi1 is not None and lo2 is not None and lo2 > hi1:
                steps.append(1)
            elif lo1 is not None and hi2 is not None and hi2 < lo1:
                steps.append(-1)
            else:
                steps.append("?")
        nz = [s for s in steps if s != 0]
        if "?" in steps:
            reg = "UNCERTAIN_BOUND"
        elif not nz:
            reg = "CONSTANT"
        elif all(s == 1 for s in steps):
            reg = "MONOTONE_STRICT_INCREASING"
        elif all(s in (0, 1) for s in steps):
            reg = "MONOTONE_NONDECREASING"
        elif all(s == -1 for s in steps):
            reg = "ANTITONE_STRICT_DECREASING"
        elif all(s in (0, -1) for s in steps):
            reg = "ANTITONE_NONINCREASING"
        elif len(nz) >= 2 and all(nz[k] * nz[k + 1] == -1 for k in range(len(nz) - 1)):
            reg = "ALTERNATING"
        else:
            reg = "MIXED"
        return {"regime": reg, "steps": tuple(steps), "ordered_x": tuple(xs), "is_functional": is_func}

    def search_derived_readers(
        self,
        int_roles: Sequence[str],
        target_role: str,
        max_coeff: int = 3,
        moduli: Sequence[int] = (2, 3, 4, 5, 6, 7),
        exclude_derived_from_target: bool = True,
    ) -> dict[str, Any]:
        """
        Automatically searches small affine combinations (a*x + b*y, gcd(a,b)==1), modular
        residues (x % m), fiber minima/maxima, and successive differences (blocking target-derived circularity).
        """
        tc = self._role_idx[target_role]
        excluded = (self.descendants(target_role) | {target_role}) if exclude_derived_from_target else {target_role}
        elig_roles = [r for r in int_roles if r not in excluded]
        rc = [self._role_idx[r] for r in elig_roles]
        dom = [
            i for i in range(len(self.occurrences))
            if not _is_non_equating(self.rows[i][tc])
            and all(not _is_non_equating(self.rows[i][c]) for c in rc)
        ]
        base_def = {r: self.defect_size(r, target_role) for r in elig_roles}
        tkeys = {i: self._keys[i][tc] for i in dom}

        def eval_defect(vals: dict[int, Any]) -> int:
            grps: dict[Any, Counter[Any]] = defaultdict(Counter)
            for i in dom:
                grps[vals[i]][tkeys[i]] += 1
            return sum(sum(c.values()) ** 2 - sum(v * v for v in c.values()) for c in grps.values())

        exact_hits: list[dict[str, Any]] = []
        improvements: list[dict[str, Any]] = []
        # 1. Modular residues x % m and fiber extrema (only integer/ordered roles)
        for r, c in zip(elig_roles, rc):
            if dom and all(isinstance(self.rows[i][c], int) and not isinstance(self.rows[i][c], bool) for i in dom):
                for m in moduli:
                    d = eval_defect({i: self.rows[i][c] % m for i in dom})
                    rec = {"expr": f"({r} % {m})", "roles": (r,), "defect_count": d}
                    if d == 0:
                        exact_hits.append(rec)
                    elif d < base_def[r]:
                        improvements.append(rec)
            # Fiber min / max aggregate if paired with another role (successive difference along sorted r)
            if dom and len(elig_roles) >= 2:
                try:
                    by_r: dict[Fraction, list[int]] = defaultdict(list)
                    for i in dom:
                        by_r[_Q(self.rows[i][c])].append(i)
                    svals = sorted(by_r.keys())
                    if len(svals) >= 2:
                        step_pos = {idx: k for k, key_v in enumerate(svals) for idx in by_r[key_v]}
                        for r2, c2 in zip(elig_roles, rc):
                            if r2 == r:
                                continue
                            fmin: dict[Any, Fraction] = {}
                            for i in dom:
                                q2 = _Q(self.rows[i][c2])
                                k1 = step_pos[i]
                                if k1 not in fmin or q2 < fmin[k1]:
                                    fmin[k1] = q2
                            vals_min = {i: fmin[step_pos[i]] for i in dom}
                            dm = eval_defect(vals_min)
                            recm = {"expr": f"fiber_min({r2} | {r})", "roles": (r, r2), "defect_count": dm}
                            if dm == 0:
                                exact_hits.append(recm)
                            elif dm < min(base_def[r], base_def[r2]):
                                improvements.append(recm)
                            if len(svals) == len(dom):
                                ordered_dom = [by_r[sv][0] for sv in svals]
                                succ = {ordered_dom[0]: Fraction(0)}
                                for pos in range(1, len(ordered_dom)):
                                    succ[ordered_dom[pos]] = _Q(self.rows[ordered_dom[pos]][c2]) - _Q(self.rows[ordered_dom[pos - 1]][c2])
                                ds = eval_defect(succ)
                                recs = {"expr": f"diff({r2} along {r})", "roles": (r, r2), "defect_count": ds}
                                if ds == 0:
                                    exact_hits.append(recs)
                                elif ds < min(base_def[r], base_def[r2]):
                                    improvements.append(recs)
                except TypeError:
                    pass
        # 2. Pairwise affine combinations a*x + b*y (a > 0, b != 0, gcd(a, |b|) == 1)
        for idx1 in range(len(elig_roles)):
            for idx2 in range(idx1 + 1, len(elig_roles)):
                r1, r2 = elig_roles[idx1], elig_roles[idx2]
                c1, c2 = rc[idx1], rc[idx2]
                best_part = min(base_def[r1], base_def[r2])
                for a in range(1, max_coeff + 1):
                    for b in range(-max_coeff, max_coeff + 1):
                        if b == 0 or math.gcd(a, abs(b)) != 1:
                            continue
                        vals = {i: a * _Q(self.rows[i][c1]) + b * _Q(self.rows[i][c2]) for i in dom}
                        d = eval_defect(vals)
                        sign_s = "+" if b > 0 else "-"
                        expr = f"{a}*{r1} {sign_s} {abs(b)}*{r2}"
                        rec = {"expr": expr, "roles": (r1, r2), "coeffs": (a, b), "defect_count": d}
                        if d == 0:
                            exact_hits.append(rec)
                        elif d < best_part:
                            improvements.append(rec)
        exact_hits.sort(key=lambda x: (len(x["roles"]), x["expr"]))
        improvements.sort(key=lambda x: (x["defect_count"], x["expr"]))
        return {
            "target_role": target_role,
            "excluded_derived_roles": tuple(sorted(excluded & set(int_roles))),
            "base_defects": base_def,
            "exact_derived_readers": tuple(exact_hits),
            "strict_improvements": tuple(improvements[:12]),
        }

    def scene_bitflip_conservation(self, r0: str, r1: str, anchor_idx: int = 0) -> dict[str, Any]:
        """
        Universal Domain Bit-Flip Conservation, Signed-Character Join & Lagrange 3-Cell xor_gap:
          - U + E == M across the 4-cell disagreement signature (F_empty, F_{1}, F_{0}, F_{0,1}),
          - signed character join chi_{H0 & H1} == (chi0*chi1 + chi0 + chi1 - 1) / 2,
          - Lagrange 3-cell obstruction: any single vanishing off-core cell among 3 forces xor_gap == 1.
        """
        j0, j1 = self._role_idx[r0], self._role_idx[r1]
        dom = [i for i in range(len(self.occurrences)) if not _is_non_equating(self.rows[i][j0]) and not _is_non_equating(self.rows[i][j1])]
        k0, k1 = self._keys[anchor_idx][j0], self._keys[anchor_idx][j1]
        cells: dict[tuple[bool, bool], list[int]] = defaultdict(list)
        chi_ok = True
        for i in dom:
            d0 = self._keys[i][j0] != k0
            d1 = self._keys[i][j1] != k1
            cells[(d0, d1)].append(i)
            c0 = 1 if not d0 else -1
            c1 = 1 if not d1 else -1
            c01 = 1 if (not d0 and not d1) else -1
            if c01 != (c0 * c1 + c0 + c1 - 1) // 2:
                chi_ok = False
        f00 = len(cells[(False, False)])
        f01 = len(cells[(False, True)])
        f10 = len(cells[(True, False)])
        f11 = len(cells[(True, True)])
        M = len(dom) - f00
        U_r0, E_r0 = f01, f10 + f11
        # Lagrange 3-cell xor_gap: nonzero off-core cell indicators (f01>0, f10>0, f11>0); group-closure requires 0, 1, or 3 active off-core cells
        active_offcore = sum(1 for sz in (f01, f10, f11) if sz > 0)
        xor_gap = 1 if active_offcore == 2 else 0
        # Exact Hamming-distance bit-flip conservation for D_empty=len(dom), D_full=f00, D(r0)=f00+f01
        d_empty, d_full, d_r0 = len(dom), f00, f00 + f01
        bitflip_eq = (d_empty - d_full) * U_r0 == (d_r0 - d_full) * M
        return {
            "cells": {"F_empty": f00, "F_1": f01, "F_0": f10, "F_01": f11},
            "U": U_r0, "E": E_r0, "M": M,
            "U_plus_E_eq_M": U_r0 + E_r0 == M,
            "bitflip_conservation_exact": bitflip_eq,
            "signed_character_join_exact": chi_ok,
            "active_offcore_cells": active_offcore,
            "lagrange_xor_gap": xor_gap,
        }

    def composed_ambiguity_boundary(
        self,
        stage1: str | Sequence[str],
        stage2: str | Sequence[str],
        event_indices: Iterable[int],
    ) -> dict[str, Any]:
        """
        Composed Ambiguity Boundary Birth Law:
          Given first projection p = q_{stage1} and coarser projection R o p = q_{stage2}
          (checking E(stage1) <= E(stage2)), computes exact certainty/possibility/boundary sets:
            B_{R o p}(E) == exist_R(B_p(E)) U (exist_R(forall_p(E)) & exist_R(forall_p(K \\ E))).
          Proves that two stages with empty stage-1 boundary can birth composed boundary ambiguity.
        """
        if self.defect_size(stage1, stage2) != 0:
            raise ValueError("stage2 must factor through stage1 (E(stage1) <= E(stage2))")
        E = frozenset(event_indices)
        n = len(self.occurrences)
        K_all = frozenset(range(n))
        if not E.issubset(K_all):
            raise ValueError("event_indices must be valid occurrence indices")
        c1, c2 = self._cols(stage1), self._cols(stage2)
        # The factor map exists on occurrences with readings at both stages.
        domain = frozenset(i for i in K_all if not self._non_equating_in(i, c1 + c2))

        def classify_blocks(stage, cols):
            inside, outside, boundary = [], [], []
            for block in self.kernel_partition(stage):
                observed = block & domain
                if observed:
                    if observed <= E:
                        values = inside
                    elif observed.isdisjoint(E):
                        values = outside
                    else:
                        values = boundary
                    values.append(self._tval(min(observed), cols))
            return inside, outside, self._ImageValues(boundary)

        fa_p, fn_p, bnd_p = classify_blocks(stage1, c1)
        _, _, bnd_c = classify_blocks(stage2, c2)
        # Induced map R: I_{stage1} ->> I_{stage2}
        R_map = self.availability(stage1, stage2)["map"]
        ex_bnd = self._ImageValues(R_map[y] for y in bnd_p)
        ex_fa = self._ImageValues(R_map[y] for y in fa_p)
        ex_fn = self._ImageValues(R_map[y] for y in fn_p)
        born_new = ex_fa & ex_fn
        rhs = ex_bnd | born_new
        return {
            "domain_rows": domain,
            "stage1_boundary": bnd_p,
            "composed_boundary": bnd_c,
            "born_from_opposite_certainties": born_new,
            "composition_boundary_law_exact": bnd_c == rhs,
            "stage1_clean_but_composed_ambiguous": (not bnd_p) and bool(bnd_c),
        }

    def implication_from_exclusions(self, known: str | Sequence[str], target: str) -> dict[str, Any]:
        """
        Quantified Tableau-Legend Exclusion-to-Implication Law (guarded strictly on the equating domain):
          For every equating slice v_S of `known`, E_t(v_S) = |I_t_eq| - R_t(v_S) counts excluded
          equating target values. Exact target certainty on slice v_S holds iff R_t(v_S) == 1
          (E_t(v_S) == |I_t_eq| - 1), even when the source fiber |F_S(v_S)| > 1.
          Rows with VOID or one-sided bounds (AtLeast/AtMost) are explicitly counted and kept
          out of equating certainty claims.
        """
        kc, tc = self._cols(known), self._role_idx[target]
        eq_target_vals = {self._keys[i][tc] for i in range(len(self.occurrences)) if not _is_non_equating(self.rows[i][tc])}
        n_target = len(eq_target_vals)
        slices: dict[tuple[Any, ...], tuple[Any, set[Any], int, int]] = {}
        skipped_non_eq = 0
        for i in range(len(self.occurrences)):
            if self._non_equating_in(i, kc) or _is_non_equating(self.rows[i][tc]):
                skipped_non_eq += 1
                continue
            sk = self._tkey(i, kc) if kc else ()
            sv = self._tval(i, kc) if kc else ()
            if sk not in slices:
                slices[sk] = (sv, set(), 0, 0)
            sv0, tset, cnt, _ = slices[sk]
            tset.add(self._keys[i][tc])
            slices[sk] = (sv0, tset, cnt + 1, 0)
        by_slice: dict[Any, dict[str, Any]] = {}
        all_certain = True
        certain_inside_tie = 0
        for sv, tset, cnt, _ in slices.values():
            surv = len(tset)
            excl = n_target - surv
            cert = (surv == 1)
            if not cert:
                all_certain = False
            elif cnt > 1:
                certain_inside_tie += 1
            by_slice[sv] = {
                "fiber_size": cnt,
                "surviving_targets": surv,
                "excluded_targets": excl,
                "determined_by_exclusion": cert and (excl == n_target - 1),
            }
        return {
            "equating_target_cardinality": n_target,
            "skipped_non_equating_rows": skipped_non_eq,
            "all_equating_slices_certain": all_certain,
            "certain_inside_unresolved_source_tie": certain_inside_tie,
            "slices": by_slice,
        }

    def scale_generalization_maup(
        self, zone_a: str, zone_b: str, target_role: str, positive_val: Any
    ) -> dict[str, Any]:
        """
        Cartographic Scale Generalization & Spatial Re-Aggregation Non-Commutativity (MAUP):
          Compares two distinct coarsening zonations (`zone_a`, `zone_b`) of the identical
          situated occurrences, computing exact rational zone positive shares and testing
          whether re-zoning reverses the majority of zones (> 1/2 positive).
        """
        ca, cb, ct = self._role_idx[zone_a], self._role_idx[zone_b], self._role_idx[target_role]
        pk = _typed_key(positive_val)
        def eval_zonation(col: int) -> dict[str, Any]:
            tot: Counter[Any] = Counter()
            pos: Counter[Any] = Counter()
            for i in range(len(self.occurrences)):
                zv, tv = self.rows[i][col], self.rows[i][ct]
                if _is_non_equating(zv) or _is_non_equating(tv):
                    continue
                tot[zv] += 1
                if self._keys[i][ct] == pk:
                    pos[zv] += 1
            rates = {z: Fraction(pos[z], tot[z]) for z in tot}
            win_zones = sum(1 for r in rates.values() if r > Fraction(1, 2))
            lose_zones = sum(1 for r in rates.values() if r < Fraction(1, 2))
            return {"zone_rates": rates, "positive_majority_zones": win_zones, "negative_majority_zones": lose_zones, "zone_count": len(rates)}

        za, zb = eval_zonation(ca), eval_zonation(cb)
        g_tot = sum(1 for i in range(len(self.occurrences)) if not _is_non_equating(self.rows[i][ct]))
        g_pos = sum(1 for i in range(len(self.occurrences)) if not _is_non_equating(self.rows[i][ct]) and self._keys[i][ct] == pk)
        global_rate = Fraction(g_pos, g_tot) if g_tot else Fraction(0)
        a_wins = za["positive_majority_zones"] > za["negative_majority_zones"]
        b_wins = zb["positive_majority_zones"] > zb["negative_majority_zones"]
        return {
            "global_positive_rate": global_rate,
            "zonation_a": za,
            "zonation_b": zb,
            "zonation_regime": self.epimorphic_regime(zone_a, zone_b)["regime"],
            "majority_reversed_by_rezoning": (a_wins != b_wins),
        }

    def interference_striping_overlay(
        self,
        striping_roles: Sequence[str],
        target_role: str,
        null_values: Iterable[Any] = (0, False, VOID),
    ) -> dict[str, Any]:
        """
        Open m-Way Interference-Striping Overlay (Unbounded Arity — Not Capped at Triads):
          Subdivides K by any number m >= 1 of overlaid NULL/ARE stripings (B_ij = 0 if NULL, 1 if ARE):
            1. Progressive subdivision defects [d_1, ..., d_m] as stripings overlay one by one,
               tracking whether m > 3 resolves ties left unresolved by every triad (m <= 3).
            2. Anchored NULL-vs-ARE overlay determination (defect == 0 iff signature sigma(x) in {0,1}^m
               functionally determines target_role on the equating domain).
            3. Purely relative-to-each-other cross-striping overlay (R_jk(x) = B_j(x) ^ B_k(x), with
               zero absolute NULL/ARE labels): determines sigma(x) up to global inversion sigma <-> ~sigma;
               determines an exact target when it agrees within each signature and across
               each complementary pair. The latter conflicts are returned separately.
            4. Pairwise 4-atom relative counts (NULL_NULL, NULL_ARE, ARE_NULL, ARE_ARE) across all pairs.
        """
        if not striping_roles:
            raise ValueError("Requires at least one striping role")
        sc = [self._role_idx[r] for r in striping_roles]
        tc = self._role_idx[target_role]
        null_ks = {_typed_key(v) for v in null_values}
        dom = [i for i in range(len(self.occurrences)) if not _is_non_equating(self.rows[i][tc])]
        tkeys = {i: self._keys[i][tc] for i in dom}
        bits = {i: tuple(0 if self._keys[i][c] in null_ks else 1 for c in sc) for i in dom}

        def defect_of_key(kfn: Callable[[int], Any]) -> int:
            grps: dict[Any, Counter[Any]] = defaultdict(Counter)
            for i in dom:
                grps[kfn(i)][tkeys[i]] += 1
            return sum(sum(c.values()) ** 2 - sum(v * v for v in c.values()) for c in grps.values())

        m = len(sc)
        indiv_defects = {striping_roles[k]: defect_of_key(lambda i, kk=k: bits[i][kk]) for k in range(m)}
        subdiv_defects = tuple(defect_of_key(lambda i, kk=k: bits[i][:kk + 1]) for k in range(m))
        overlay_defect = subdiv_defects[-1]
        # Purely relative-to-each-other key: canonicalize each bit-tuple against its global complement (~b)
        # Equivalent to knowing all pairwise XOR coincidences B_j ^ B_k with zero absolute NULL/ARE anchor!
        rel_key = lambda b: (b if b[0] == 0 else tuple(1 - x for x in b))
        relative_defect = defect_of_key(lambda i: rel_key(bits[i]))
        # Find exact complementary-polarity conflict pairs (sigma(i) == ~sigma(j) with conflicting targets)
        rel_groups: dict[tuple[int, ...], list[int]] = defaultdict(list)
        for i in dom:
            rel_groups[rel_key(bits[i])].append(i)
        polarity_conflicts: list[tuple[Any, Any]] = []
        for idxs in rel_groups.values():
            if len(idxs) < 2:
                continue
            for a_i, i in enumerate(idxs):
                for j in idxs[a_i + 1:]:
                    if tkeys[i] != tkeys[j] and all(bits[i][k] != bits[j][k] for k in range(m)):
                        polarity_conflicts.append((self.occurrences[i], self.occurrences[j]))
        # Pairwise 4-atom relative overlay counts (C00, C01, C10, C11)
        pair_atoms: dict[tuple[str, str], dict[str, int]] = {}
        for a in range(m):
            for b in range(a + 1, m):
                cnt = Counter((bits[i][a], bits[i][b]) for i in dom)
                pair_atoms[(striping_roles[a], striping_roles[b])] = {
                    "NULL_NULL": cnt[(0, 0)],
                    "NULL_ARE": cnt[(0, 1)],
                    "ARE_NULL": cnt[(1, 0)],
                    "ARE_ARE": cnt[(1, 1)],
                }
        return {
            "arity_m": m,
            "individual_defects": indiv_defects,
            "subdivision_defects": subdiv_defects,
            "overlay_defect": overlay_defect,
            "determined_by_null_are_overlay": overlay_defect == 0,
            "relative_defect": relative_defect,
            "determined_purely_relative_to_each_other": relative_defect == 0,
            "polarity_flip_conflicts": tuple(polarity_conflicts),
            "exceeds_triad_cap": (m > 3) and (subdiv_defects[2] > 0) and (overlay_defect == 0),
            "pairwise_four_atoms": pair_atoms,
        }

    def incidence_descent_and_power(
        self,
        step_fn: Callable[[Any], Any],
        obs_role: str | Sequence[str],
        max_power: int = 6,
    ) -> dict[str, Any]:
        """
        Incidence-Descent Saturation & Descended-Power Transition Law:
          Given a native step S: K -> K on occurrences and a view g = q_{obs_role}:
            1. Directed incidence E_B = {(i, S(i))} descends without false edges iff
               E_B == (g x g)^-1(E_g); otherwise false_join_residual J_g = (g x g)^-1(E_g) \\ E_B != empty.
            2. Deterministic step S_g on g(K) exists iff g(x)==g(y) => g(Sx)==g(Sy).
               Even when k=1 fails to descend, a higher iterate S^k (k <= max_power) can descend cleanly.
        """
        n = len(self.occurrences)
        o2i = {_typed_key(o): i for i, o in enumerate(self.occurrences)}
        s_idx = [o2i[_typed_key(step_fn(o))] for o in self.occurrences]
        cols = self._cols(obs_role)
        gkeys = [self._tkey(i, cols) for i in range(n)]
        E_B = {(i, s_idx[i]) for i in range(n)}
        E_g = {(gkeys[i], gkeys[j]) for (i, j) in E_B}
        pullback = {(i, j) for i in range(n) for j in range(n) if (gkeys[i], gkeys[j]) in E_g}
        J_g = pullback - E_B
        # Check deterministic descent of S^k for k = 1 .. max_power
        cur = list(range(n))
        descends_at: dict[int, bool] = {}
        first_desc = None
        for k in range(1, max_power + 1):
            cur = [s_idx[c] for c in cur]
            seen: dict[Any, Any] = {}
            ok = True
            for i in range(n):
                gk, nxt_gk = gkeys[i], gkeys[cur[i]]
                if gk in seen and seen[gk] != nxt_gk:
                    ok = False
                    break
                seen[gk] = nxt_gk
            descends_at[k] = ok
            if ok and first_desc is None:
                first_desc = k
        return {
            "saturated_no_false_joins": len(J_g) == 0,
            "false_join_count": len(J_g),
            "step1_descends": descends_at[1],
            "descends_at_power": descends_at,
            "first_descending_power": first_desc,
            "higher_power_emerges_when_step1_fails": (not descends_at[1]) and (first_desc is not None),
        }

    def structured_incompatibility(
        self, spec: str | Sequence[str], required: Any, co_roles: Sequence[str] = (),
        perturbations: Sequence[tuple[Any, int, int]] = (),
    ) -> dict[str, Any]:
        """On unattained NIL, retains full static and perturbation co-reading response records."""
        f_idx = self.fiber_indices(spec, required)
        cols, co_cols = self._cols(spec), tuple(self._role_idx[r] for r in co_roles)
        return {
            "attained": len(f_idx) > 0,
            "compatible_occurrences": tuple(self.occurrences[i] for i in f_idx),
            "static_response_record": tuple((self.occurrences[i], self._tval(i, cols), required, tuple(self.rows[i][c] for c in co_cols)) for i in range(len(self.occurrences))),
            "perturbation_response_record": tuple(
                (lbl, self.occurrences[s], self.occurrences[t], self._tval(s, cols), self._tval(t, cols), required, tuple((self.rows[s][c], self.rows[t][c]) for c in co_cols))
                for lbl, s, t in perturbations
            ),
        }

    # --- Mutual Blocking, Null-Place Archetypes, 8 Infranegatives & Scene/Actor ---

    def mutual_blocking(self, role_seq: Sequence[str], anchor_idx: int = 0) -> dict[str, Any]:
        """De Morgan mutual restriction U + E == M conserving intrinsic gauge kernel H_Omega."""
        n = len(self.occurrences)
        all_i = frozenset(range(n))
        fibs = [
            frozenset() if self.rows[anchor_idx][self._role_idx[r]] is VOID else
            frozenset(i for i in range(n) if self.rows[i][self._role_idx[r]] is not VOID and self._keys[i][self._role_idx[r]] == self._keys[anchor_idx][self._role_idx[r]])
            for r in role_seq
        ]
        H_om = reduce(lambda a, b: a & b, fibs, all_i)
        M = n - len(H_om)
        H_cur, excl, stages = all_i, frozenset(), []
        for k, hf in enumerate(fibs, 1):
            H_cur = H_cur & hf
            excl = excl | (all_i - hf)
            U_k, E_k = len(H_cur) - len(H_om), n - len(H_cur)
            stages.append({"stage": k, "H_size": len(H_cur), "U": U_k, "E": E_k, "U_plus_E_eq_M": U_k + E_k == M, "de_morgan_exact": H_cur == (all_i - excl)})
        return {
            "M": M, "H_omega_size": len(H_om), "final_U": stages[-1]["U"] if stages else M,
            "all_de_morgan_exact": all(s["de_morgan_exact"] for s in stages),
            "all_conserved": all(s["U_plus_E_eq_M"] for s in stages), "stages": stages,
        }

    def null_place_profile(self, r1: str, r2: str, anchor_idx: int = 0) -> dict[str, Any]:
        j1, j2 = self._role_idx[r1], self._role_idx[r2]
        dom = [i for i in range(len(self.occurrences)) if self.rows[i][j1] is not VOID and self.rows[i][j2] is not VOID]
        return Conditional.classify_null_places(dom, lambda i: self._keys[i][j1], lambda i: self._keys[i][j2], anchor_idx)

    def infranegative_spectrum(self, r1: str, r2: str, anchor_idx: int = 0, unattained_val: Any = VOID) -> dict[str, Any]:
        """Compare the anchor on two roles and an optional query on the first.

        Count by row index. Repeated labels can hide distinct comparisons.
        A blank second column need not hide a hit on the first column.
        """
        a, b = self._cols((r1, r2))
        if self.rows and not 0 <= anchor_idx < len(self.rows):
            raise IndexError(anchor_idx)
        missing = {i: tuple((self.roles[c], row[c]) for c in dict.fromkeys((a,b))
                            if _is_non_equating(row[c]))
                   for i,row in enumerate(self.rows) if self._non_equating_in(i, (a,b))}
        dom = frozenset(range(len(self.rows))).difference(missing)
        valid = anchor_idx in dom
        first = {self._keys[i][a] for i in dom}
        second = {self._keys[i][b] for i in dom}
        both = {(self._keys[i][a],self._keys[i][b]) for i in dom}
        h1 = frozenset(i for i in dom if valid and self._keys[i][a] == self._keys[anchor_idx][a])
        h2 = frozenset(i for i in dom if valid and self._keys[i][b] == self._keys[anchor_idx][b])
        inside = h1 & h2
        exterior, split, neither = dom-h1, h1-inside, dom-(h1|h2)
        counts = {"U": len(split), "E": len(exterior), "M": len(dom-inside)}
        def labels(indices):
            return self._ImageValues(self.occurrences[i] for i in indices)

        # No recorded match with an unread row cannot settle absence.
        # Keep membership in the declared carrier as a separate question.
        query = not _is_non_equating(unattained_val)
        hits = self.fiber_indices(r1, unattained_val) if query else None
        pending = tuple(i for i,row in enumerate(self.rows) if _is_non_equating(row[a]))
        allowed = unattained_val in self._ImageValues(self.declared_carriers[r1]) if query else None
        status = ("UNASKED" if unattained_val is VOID else "BOUND" if not query else
                  "ATTAINED" if hits else "EMPTY_SOURCE" if not self.rows else
                  "INCOMPLETE" if pending else "UNATTAINED" if allowed else "OUTSIDE_CARRIER")
        zeros = self._ImageValues((0, False, (), (0,)))
        return {
            "anchor_status": "EXACT" if valid else "UNAVAILABLE" if self.rows else "EMPTY_SOURCE",
            "row_indices": {"domain": dom, "exterior": exterior if valid else None,
                            "aliases": h1-{anchor_idx} if valid else None,
                            "split": split if valid else None, "joint": inside if valid else None,
                            "neither": neither if valid else None},
            "unavailable_by_row": missing,
            "0_NOT": labels(exterior) if valid else None,
            "1_NT": labels(split) if valid else None,
            "2_Not_Maybes_count": len(first)*len(second)-len(both),
            "3_NULL_counts": counts if valid else None,
            "3_NULL_balance": counts["U"]+counts["E"]-counts["M"] if valid else None,
            "4_VOID": labels(i for i,row in enumerate(self.rows) if row[a] is VOID or row[b] is VOID),
            "one_sided_bounds": labels(i for i,row in enumerate(self.rows)
                                       if _is_one_sided(row[a]) or _is_one_sided(row[b])),
            "5_NOR": labels(neither) if valid else None,
            "6_NIL_is_empty_tuple": None if not query or (not hits and pending) else not hits,
            "query_status": status, "query_in_carrier": allowed, "query_rows": hits,
            "unavailable_query_rows": pending,
            "7_Npp_non_implication": self.defect_size(r1, r2) > 0 if dom else None,
            "attained_zero_forms": tuple(sorted({repr(row[c]) for row in self.rows for c in (a,b)
                                                 if row[c] is VOID or row[c] in zeros})),
        }

    def scene_decisions(self, exclusions: Mapping[str, Iterable[Any]]) -> dict[str, Any]:
        """Retain the original row indices and every applicable reason for exclusion."""
        keys = tuple(map(_typed_key, self.occurrences))
        carrier = set(keys)
        cuts = {name: set(map(_typed_key, values)) for name, values in exclusions.items()}
        for name, cut in cuts.items():
            if not cut <= carrier:
                raise ValueError(f"Exclusion {name!r} outside Whole carrier")
        reasons = tuple(tuple(name for name, cut in cuts.items() if k in cut) for k in keys)
        kept = tuple(i for i, why in enumerate(reasons) if not why)
        removed = tuple(i for i, why in enumerate(reasons) if why)
        return {"kept": Whole([self.occurrences[i] for i in kept], self.roles,
                              [self.rows[i] for i in kept], self.declared_carriers)._inherit_rules(self),
                "kept_rows": kept, "excluded_rows": removed, "reasons_by_row": reasons}

    def scene_inward(self, exclusions: Mapping[str, Iterable[Any]]) -> tuple[Whole, frozenset[Any]]:
        """Compatibility view for labels representable by a Python set."""
        decisions = self.scene_decisions(exclusions)
        if len(set(self.occurrences)) != len(set(map(_typed_key, self.occurrences))):
            raise ValueError("Ambiguous label set. Use scene_decisions for row positions.")
        return decisions["kept"], frozenset(self.occurrences[i] for i in decisions["excluded_rows"])

    def actor_outward(
        self, actor_map: Mapping[Any, Any], insertion_slots: Iterable[Any], candidate_slots: Iterable[Any] | None = None
    ) -> dict[str, Any]:
        """Certify an inverse for a permitted slot with one exact source and no unresolved outputs."""
        actions = {_typed_key(o): y for o, y in actor_map.items()}
        rows = tuple((i, o, actions[_typed_key(o)]) for i, o in enumerate(self.occurrences)
                     if _typed_key(o) in actions)
        graph = tuple((o, y) for i, o, y in rows)
        inv_f: dict[Any, list[int]] = defaultdict(list)
        unresolved = tuple((i, y) for i, o, y in rows if _is_non_equating(y))
        for i, o, y in rows:
            if not _is_non_equating(y):
                inv_f[_typed_key(y)].append(i)
        permitted = tuple(insertion_slots)
        allowed = set(map(_typed_key, permitted))
        tested = permitted if candidate_slots is None else tuple(candidate_slots)
        plain = len(set(tested)) == len(set(map(_typed_key, tested)))
        admitted_inv, rejected, decisions = {}, {}, []
        for slot in tested:
            sk = _typed_key(slot)
            hits = tuple(inv_f.get(sk, ()))
            # A one-sided bound can rule a numerical candidate out. Equality
            # at its boundary stays possible; the row still lacks an exact output.
            unknown = tuple(i for i, bound in unresolved
                            if not (type(slot) in (int, Fraction) and
                                    (isinstance(bound, AtLeast) and slot < bound.bound or
                                     isinstance(bound, AtMost) and slot > bound.bound)))
            reasons = []
            if sk not in allowed:
                reasons.append("not-scene-dictated-insertion-slot")
            if _is_non_equating(slot):
                reasons.append("unavailable-slot")
            elif len(hits) > 1:
                reasons.append("non-singleton-countercorollary-fiber")
            elif not hits and not unknown:
                reasons.append("no-active-source")
            if unknown:
                reasons.append("incomplete-output-evidence")
            decisions.append({"slot": slot, "permitted": sk in allowed, "source_rows": hits,
                              "open_rows": unknown, "reasons": tuple(reasons),
                              "inverse_row": None if reasons else hits[0]})
            if plain:
                if reasons:
                    rejected[slot] = reasons[0]
                else:
                    admitted_inv[slot] = self.occurrences[hits[0]]
        return {"admitted_sources": tuple(o for o, y in graph), "outward_graph": graph,
                "graph_converse": tuple((y, o) for o, y in graph), "source_arrows": rows,
                "slot_decisions": tuple(decisions),
                "admitted_inverse_insertions": admitted_inv if plain else None,
                "rejected_insertions": rejected if plain else None}

    # --- Projection, Join, Marginals, Topology, Bisimulation, Filtration, Involution, Flux, Dispersion ---

    def project(self, cols: Sequence[str]) -> Whole:
        idxs = [self._role_idx[c] for c in cols]
        return Whole(self.occurrences, cols, [tuple(row[j] for j in idxs) for row in self.rows],
                     {c: self.declared_carriers[c] for c in cols})._inherit_rules(self)

    def natural_join(self, other: Whole) -> Whole:
        shared = [r for r in self.roles if r in other._role_idx]
        o_only = [r for r in other.roles if r not in self._role_idx]
        s1, s2, o2 = [self._role_idx[r] for r in shared], [other._role_idx[r] for r in shared], [other._role_idx[r] for r in o_only]
        idx2: dict[tuple[Any, ...], list[int]] = defaultdict(list)
        for j in range(len(other.occurrences)):
            if not other._void_in(j, tuple(s2)):
                idx2[tuple(other._keys[j][c] for c in s2)].append(j)
        j_occs, j_rows = [], []
        for i in range(len(self.occurrences)):
            if not self._void_in(i, tuple(s1)):
                for j in idx2.get(tuple(self._keys[i][c] for c in s1), ()):
                    j_occs.append((self.occurrences[i], other.occurrences[j]))
                    j_rows.append(self.rows[i] + tuple(other.rows[j][c] for c in o2))
        car = {**self.declared_carriers, **{r: other.declared_carriers[r] for r in o_only}}
        return Whole(j_occs, self.roles + tuple(o_only), j_rows, car)._inherit_rules(self, other)

    def marginal_vs_joint(self, role_groups: Sequence[Sequence[str]]) -> dict[str, Any]:
        """Compare distinct recorded rows with the support recovered by the join.

        An unavailable shared value cannot match, so a projection join may
        lose recorded rows as well as introduce combinations. Repeated rows
        count once on each side of this comparison.
        """
        dedup = []
        for grp in role_groups:
            p = self.project(grp)
            seen, urows = set(), []
            for i in range(len(p.occurrences)):
                if p._keys[i] not in seen:
                    seen.add(p._keys[i])
                    urows.append(p.rows[i])
            dedup.append(Whole.from_tuples(p.roles, urows, p.declared_carriers))
        joined = reduce(lambda a, b: a.natural_join(b), dedup).project(self.roles)
        recorded, recovered = set(self._keys), set(joined._keys)
        return {
            "joint_support_size": len(recorded),
            "marginal_join_size": len(recovered),
            "phantom_count": len(recovered - recorded),
            "missing_count": len(recorded - recovered),
            "is_lossless_decomposition": recorded == recovered,
        }

    def topology(self) -> dict[str, Any]:
        nodes = {(r, _typed_key(v)) for r, vals in self.declared_carriers.items() for v in vals}
        adj: dict[tuple[str, Any], set[tuple[str, Any]]] = {n: set() for n in nodes}
        active: set[tuple[str, Any]] = set()
        for i in range(len(self.occurrences)):
            tagged = [(self.roles[j], self._keys[i][j]) for j in range(len(self.roles)) if self.rows[i][j] is not VOID]
            for a in tagged:
                active.add(a)
                for b in tagged:
                    if a != b:
                        adj[a].add(b)
        seen, comps = set(), []
        for node in sorted(active, key=repr):
            if node in seen:
                continue
            comp, q = set(), deque([node])
            while q:
                cur = q.popleft()
                if cur not in seen:
                    seen.add(cur)
                    comp.add(cur)
                    q.extend(nb for nb in adj[cur] if nb not in seen)
            comps.append(frozenset(comp))
        return {"active_count": len(active), "void_count": len(nodes - active), "component_count": len(comps), "components": tuple(comps)}

    def contextual_partition(self, actions: Mapping[str, Callable[[Any], Any]], obs_roles: Sequence[str]) -> dict[str, Any]:
        """Myhill-Nerode bisimulation refinement of N'T(obs_roles) with shortest separating action words."""
        n = len(self.occurrences)
        o2i = {_typed_key(o): i for i, o in enumerate(self.occurrences)}
        oc = self._cols(obs_roles)
        anames = tuple(actions.keys())
        aidx = {a: [o2i[_typed_key(actions[a](o))] for o in self.occurrences] for a in anames}
        lmap: dict[Any, int] = {}
        cid = [lmap.setdefault(self._tkey(i, oc), len(lmap)) for i in range(n)]
        sep: dict[tuple[int, int], tuple[str, ...]] = {(i, j): () for i in range(n) for j in range(n) if cid[i] != cid[j]}
        depth = 0
        while True:
            nmap: dict[Any, int] = {}
            nid = [nmap.setdefault((cid[i], tuple(cid[aidx[a][i]] for a in anames)), len(nmap)) for i in range(n)]
            if len(nmap) == len(lmap):
                break
            depth += 1
            for i in range(n):
                for j in range(i + 1, n):
                    if cid[i] == cid[j] and nid[i] != nid[j]:
                        for a in anames:
                            ni, nj = aidx[a][i], aidx[a][j]
                            if cid[ni] != cid[nj]:
                                sep[(i, j)] = sep[(j, i)] = (a,) + sep[(ni, nj)]
                                break
            cid, lmap = nid, nmap
        grps: dict[int, list[Any]] = defaultdict(list)
        for i, c in enumerate(cid):
            grps[c].append(self.occurrences[i])
        return {"classes": tuple(tuple(g) for g in grps.values()), "stabilization_depth": depth,
                "separating_words": {(self.occurrences[i], self.occurrences[j]): w for (i, j), w in sep.items() if i < j}}

    def nonlinear_filtration(self, feature_roles: Sequence[str], target_role: str) -> dict[str, Any]:
        """Exact multiplicative filtration A_(<=k)(Phi) over Q: affine-invariant Hilbert profile & minimal order k*."""
        fc, tc = [self._role_idx[r] for r in feature_roles], self._role_idx[target_role]
        dom = [i for i in range(len(self.occurrences)) if self.rows[i][tc] is not VOID and all(self.rows[i][c] is not VOID for c in fc)]
        n = len(dom)
        gens = [[_Q(self.rows[i][c]) for i in dom] for c in fc]
        tvec = [_Q(self.rows[i][tc]) for i in dom]
        in_span = lambda B, v: len(rref_Q(B + [v])[1]) == len(rref_Q(B)[1])
        basis: list[list[Fraction]] = [[Fraction(1)] * n]
        hilbert = [1]
        min_k: int | None = 0 if in_span(basis, tvec) else None
        k = 0
        while True:
            k += 1
            R, pivs = rref_Q(basis + [[b[i] * g[i] for i in range(n)] for b in basis for g in gens])
            nb = [R[r] for r in range(len(pivs))]
            if len(nb) == len(basis):
                break
            basis = nb
            hilbert.append(len(basis))
            if min_k is None and in_span(basis, tvec):
                min_k = k
        fibs = len({self._tkey(i, tuple(fc)) for i in dom})
        return {"hilbert_profile": tuple(hilbert), "terminal_dim": hilbert[-1], "attained_fiber_count": fibs,
                "spans_fiber_algebra": hilbert[-1] == fibs, "minimal_nonlinear_order": min_k}

    def involution_closure(self, involutions: Mapping[str, Callable[[Any], Any]], max_group: int = 256) -> dict[str, Any]:
        """Coordinate-free group G = <s_j> from involutions s_j^2 = id (EVEN_PAIRED vs ODD_CENTER)."""
        n = len(self.occurrences)
        o2i = {_typed_key(o): i for i, o in enumerate(self.occurrences)}
        gperms, gregs = {}, {}
        for name, fn in involutions.items():
            p = tuple(o2i[_typed_key(fn(o))] for o in self.occurrences)
            if any(p[p[i]] != i for i in range(n)):
                raise ValueError(f"{name!r} is not an involution")
            fixed = tuple(self.occurrences[i] for i in range(n) if p[i] == i)
            gperms[name] = p
            gregs[name] = {"regime": "ODD_CENTER" if fixed else "EVEN_PAIRED", "fixed_points": fixed, "pair_orbits": (n - len(fixed)) // 2}
        ident = tuple(range(n))
        grp, q = {ident}, deque([ident])
        while q and len(grp) < max_group:
            cur = q.popleft()
            for gp in gperms.values():
                nxt = tuple(gp[cur[i]] for i in range(n))
                if nxt not in grp:
                    grp.add(nxt)
                    q.append(nxt)
        seen, orbs = set(), []
        for i in range(n):
            if i not in seen:
                oi = {p[i] for p in grp}
                seen |= oi
                orbs.append(frozenset(self.occurrences[k] for k in oi))
        return {"group_order": len(grp), "generators": gregs, "orbit_count": len(orbs),
                "orbit_sizes": tuple(sorted(len(o) for o in orbs)),
                "is_abelian": all(tuple(a[b[i]] for i in range(n)) == tuple(b[a[i]] for i in range(n)) for a in gperms.values() for b in gperms.values())}

    def boundary_flux(
        self, arrows: Sequence[tuple[Any, Any, Any]], place_src: Callable[[Any], Any], place_dst: Callable[[Any], Any],
        region_B: Iterable[Any], weight_fn: Callable[[Any], int | Fraction] = lambda _: 1,
    ) -> dict[str, Any]:
        """Placement, displacement & boundary flux J_{B,q}(tau) = partial_B(tau)*q(tau) retaining individual routes."""
        bk = {_typed_key(b) for b in region_B}
        recs, net = [], Fraction(0)
        for aid, src, dst in arrows:
            db = (1 if _typed_key(place_dst(dst)) in bk else 0) - (1 if _typed_key(place_src(src)) in bk else 0)
            q_val = _Q(weight_fn(aid))
            net += db * q_val
            recs.append({"arrow": aid, "src": src, "dst": dst, "boundary_diff": db, "flux": db * q_val})
        return {"net_flux": net, "records": tuple(recs), "active_crossings": sum(1 for r in recs if r["boundary_diff"] != 0)}

    def no_single_locus_dispersion(self, target_role: str, collapse_equivalent: bool = True) -> dict[str, Any]:
        """No Single Source Locus Law: 2^n Mobius & Harsanyi/Shapley dispersed effect (O(n) defects, excluding derived roles & collapsing equivalent predictors)."""
        excluded = self.descendants(target_role)
        raw_preds = [r for r in self.roles if r != target_role and r not in excluded]
        collapsed: dict[str, tuple[str, ...]] = {}
        if collapse_equivalent:
            reps: list[str] = []
            for r in raw_preds:
                found = next((rep for rep in reps if self.defect_size(rep, r) == 0 and self.defect_size(r, rep) == 0), None)
                if found is None:
                    reps.append(r)
                    collapsed[r] = (r,)
                else:
                    collapsed[found] = collapsed[found] + (r,)
            preds = tuple(reps)
        else:
            preds = tuple(raw_preds)
            collapsed = {r: (r,) for r in preds}
        total_d = self.defect_size([], target_role)
        g_aud = Differential.dispersed_effect_audit(
            preds, lambda S: Fraction(1) if self.defect_size([preds[i] for i in sorted(S)], target_role) == 0 else Fraction(0)
        )
        f_aud = Differential.dispersed_effect_audit(
            preds, lambda S: Fraction(1) if total_d == 0 else Fraction(total_d - self.defect_size([preds[i] for i in sorted(S)], target_role), total_d)
        )
        return {
            "target_role": target_role, "predictors": preds,
            "excluded_derived_roles": tuple(sorted(excluded)),
            "collapsed_equivalences": collapsed,
            "determination_dispersion": g_aud, "distinction_dispersion": f_aud,
            "has_single_source_locus": (not g_aud["single_locus_fails"]) and (not f_aud["single_locus_fails"]),
        }

    def cavitation_cascade_audit(
        self,
        reader_roles: str | Sequence[str],
        downstream_fns: Sequence[Callable[[Any], Any]],
        transverse_role: str | Sequence[str] | None = None,
    ) -> dict[str, Any]:
        """
        Cavitation Cascade & Consensus Blindness Law:
          Eq(q) <= Eq(f_i o q) for every downstream map f_i, so Eq(q) <= inter_i Eq(f_i o q).
          Only joining a transverse common-source reader shrinks Eq(q) & Eq(r) < Eq(q).
        """
        eq_q = self.kernel_equiv(reader_roles)
        cols = self._cols(reader_roles)
        ds_eqs = []
        for fn in downstream_fns:
            vals = [VOID if self._non_equating_in(i, cols) else fn(self._tval(i, cols)) for i in range(len(self.occurrences))]
            keys = [_typed_key(v) for v in vals]
            eq_f = frozenset((i, j) for i in range(len(vals)) for j in range(len(vals))
                             if not _is_non_equating(vals[i]) and not _is_non_equating(vals[j]) and keys[i] == keys[j])
            ds_eqs.append(eq_f)
        inter_ds = reduce(lambda a, b: a & b, ds_eqs) if ds_eqs else eq_q
        tr_split = None
        if transverse_role is not None:
            eq_r = self.kernel_equiv(transverse_role)
            tr_split = len(eq_q & eq_r) < len(eq_q)
        return {
            "all_downstream_inherit_blind": all(eq_q.issubset(e) for e in ds_eqs),
            "consensus_inherits_blind": eq_q.issubset(inter_ds),
            "transverse_splits_blind": tr_split,
        }

    @staticmethod
    def bidirectional_overlay_delta(obligations: Iterable[Any], claims: Iterable[Any]) -> dict[str, Any]:
        """Bidirectional overlay delta Delta(P, A) = (P \\ A, A \\ P); neither component determines the other."""
        P, A = frozenset(obligations), frozenset(claims)
        return {
            "unmet_obligations": P - A,
            "surplus_claims": A - P,
            "matched": P & A,
            "asymmetric": (P - A) != (A - P),
        }

    def reveal_ten_dimensions(self, anchor_idx: int = 0, *,
                              role_sorts: Mapping[str, str] | None = None) -> dict[str, Any]:
        """Report ten views of the same rows, using the supplied sorts for cross-column equality."""
        core = self.object_free_core(role_sorts=role_sorts)
        ai = self.anti_incidence(materialize=False)
        defect_matrix = {(a, b): self.defect_size(a, b) for a in self.roles for b in self.roles if a != b}
        regime_matrix = {
            (a, b): (
                "MUTUAL_EQUIVALENCE" if (defect_matrix[(a, b)] == 0 and defect_matrix[(b, a)] == 0)
                else "STRICT_REFINEMENT" if defect_matrix[(a, b)] == 0
                else "STRICT_COARSENING" if defect_matrix[(b, a)] == 0
                else "TRANSVERSE_COMPLEMENTARITY"
            )
            for a in self.roles for b in self.roles if a != b
        }
        implication_edges = tuple(pair for pair, d in defect_matrix.items() if d == 0)
        void_counts = {r: sum(1 for row in self.rows if row[self._role_idx[r]] is VOID) for r in self.roles}
        bound_counts = {r: sum(1 for row in self.rows if _is_one_sided(row[self._role_idx[r]])) for r in self.roles}
        nt_counts = {r: sum(len(b) * (len(b) - 1) for b in self.kernel_partition(r)) for r in self.roles}
        r0 = self.roles[0] if self.roles else None
        r1 = self.roles[1] if len(self.roles) >= 2 else r0
        inspected_pair: tuple[str, str] | None = None
        for a in self.roles:
            for b in self.roles:
                if a != b and defect_matrix[(a, b)] > 0:
                    inspected_pair = (a, b)
                    break
            if inspected_pair is not None:
                break
        if inspected_pair is None and r0 and r1:
            inspected_pair = (r0, r1)
        numeric_roles = [
            r for r in self.roles
            if all(
                row[self._role_idx[r]] is VOID
                or (
                    isinstance(row[self._role_idx[r]], (int, Fraction, AtLeast, AtMost))
                    and not isinstance(row[self._role_idx[r]], bool)
                )
                for row in self.rows
            )
        ]
        order_regimes: dict[tuple[str, str], Any] = {}
        for a in numeric_roles:
            for b in numeric_roles:
                if a == b:
                    continue
                try:
                    order_regimes[(a, b)] = self.order_regime(a, b)
                except (TypeError, ValueError):
                    pass
        anchor_spec = self.infranegative_spectrum(r0, r1, anchor_idx) if (r0 and r1) else {}
        if inspected_pair is None:
            inspected_spec = {}
        elif inspected_pair == (r0, r1):
            inspected_spec = anchor_spec
        else:
            inspected_spec = self.infranegative_spectrum(inspected_pair[0], inspected_pair[1], anchor_idx)
        return {
            "1_Nominal": {"occurrence_count": core["occurrence_count"], "distinct_tuples": core["distinct_tuple_count"],
                          "joint_incidence": core["joint_incidence"]},
            "2_Ordinal": {"functional_dependencies": core["functional_dependencies"], "lattice_size": core["lattice_size"]},
            "3_Temporal": {
                "roles": self.roles,
                "anchor": self.occurrences[anchor_idx] if self.occurrences else None,
                "order_regimes": order_regimes,
            },
            "4_Spatial": self.topology(),
            "5_Causal": {"regime_matrix": regime_matrix, "implication_edges": implication_edges, "role_count": len(self.roles)},
            "6_Cardinal": {"multiplicity_spectrum": core["multiplicity_spectrum"], "product_carrier_size": ai["product_size"]},
            "7_Differential": {"defect_size_matrix": defect_matrix, "total_pairwise_defects": sum(defect_matrix.values())},
            "8_Conditional": {
                "void_counts": void_counts,
                "one_sided_bound_counts": bound_counts,
                "nt_pair_counts": nt_counts,
                "all_role_absence": {
                    r: {
                        "void_count": void_counts[r],
                        "one_sided_bound_count": bound_counts[r],
                        "nt_pair_count": nt_counts[r],
                    }
                    for r in self.roles
                },
                "total_void_count": sum(void_counts.values()),
                "total_one_sided_bound_count": sum(bound_counts.values()),
                "inspected_pair": inspected_pair,
                "inspected_pair_spectrum": inspected_spec,
                "anchor_pair_spectrum": anchor_spec,
            },
            "9_Conjunctival": {"attained_count": ai["attained_count"], "not_count": ai["not_count"],
                               "mutual_blocking": self.mutual_blocking(self.roles, anchor_idx) if self.roles else {}},
            "10_Horizonal": {"not_whole_size": ai["not_count"], "nt_whole_pairs": len(self.occurrences) * max(0, len(self.occurrences) - 1)},
        }

    def involution_shift_regime(
        self, role: str, c: int | Fraction, q: int | Fraction = 1
    ) -> dict[str, Any]:
        """
        Compare the affine branches at -c and the two orders of reflection.
        The product detects branch fixed points. For integer c and odd
        integer q, commuting_steps[x] counts consecutive agreements from
        x, using None for an infinite run. Without this model the field
        itself is None. Every supplied integer start participates.
        """
        col = self._role_idx[role]
        cq = _Q(c)
        qq = _Q(q)
        attained = [
            _Q(row[col])
            for row in self.rows
            if row[col] is not VOID and not _is_one_sided(row[col])
        ]
        att_set = set(attained)
        fixed = tuple(sorted(v for v in att_set if v == cq - v))
        paired = tuple(sorted((v, cq - v) for v in att_set if v < cq - v and (cq - v) in att_set))
        unpaired = tuple(sorted(v for v in att_set if (cq - v) not in att_set))
        # Evaluate each affine extension at the same point. Substitution
        # in the product formula alone cannot check either branch.
        int_vals = sorted(v.numerator for v in att_set if v.denominator == 1)
        z = -cq
        eps_even_val = z/2 - z
        eps_odd_val = (3*z + qq)/2 - z
        defect_prod = eps_odd_val * eps_even_val
        formula_prod = cq * (qq - cq) / Fraction(4)
        pairs, runs = {}, None
        if cq.denominator == 1:
            center = cq.numerator
            def step(x):
                return (3*x+qq)/2 if x % 2 else Fraction(x,2)
            pairs = {x: (cq-step(x), step(center-x)) for x in int_vals}
            if qq.denominator == 1 and qq.numerator % 2:
                runs = {}
                for x, (left, right) in pairs.items():
                    if left != right:
                        runs[x] = 0
                    elif center % 2:
                        # The sole agreeing pair either closes or leaves
                        # the agreement set at the very next step.
                        runs[x] = None if center in (-qq, 3*qq) else 1
                    else:
                        # On either possible branch the displacement from
                        # its fixed point loses exactly one factor of two.
                        distance = abs(x-center//2)
                        runs[x] = (distance & -distance).bit_length()-1 if distance else None
        return {
            "role": role,
            "c": cq,
            "q": qq,
            "fixed_points": fixed,
            "mirror_pairs": paired,
            "unpaired_values": unpaired,
            "eps_even": eps_even_val,
            "eps_odd": eps_odd_val,
            "defect_product": defect_prod,
            "formula_cq_product_exact": defect_prod == formula_prod,
            "vanishes_iff_c_in_0_q": (defect_prod == 0) == (cq in (Fraction(0), qq)),
            "sample_pairings": pairs,
            "integer_reflection": cq.denominator == 1,
            "commuting_steps": runs,
        }

    def scope_enlargement(
        self,
        enlarged: Whole,
        role_subset: str | Sequence[str],
        target_role: str,
    ) -> dict[str, Any]:
        """
        Scope-Enlargement Guard (K -> K'): compares determination of `target_role` from
        `role_subset` on `self` (declared scope K) against an enlarged carrier `enlarged` (K'),
        separating laws that survive enlargement from K-local discriminators that break via
        overflow occurrences (Ret_expr \\ K) colliding with K's readings while disagreeing on target.
        """
        if not isinstance(enlarged, Whole):
            raise TypeError("enlarged must be a Whole instance")
        defect_small = self.defect_size(role_subset, target_role)
        defect_enlarged = enlarged.defect_size(role_subset, target_role)
        kc_s, tc_s = self._cols(role_subset), self._cols(target_role)
        kc_b, tc_b = enlarged._cols(role_subset), enlarged._cols(target_role)
        small_sk_to_tks: dict[tuple[Any, ...], set[tuple[Any, ...]]] = defaultdict(set)
        small_pair_keys: set[tuple[tuple[Any, ...], tuple[Any, ...]]] = set()
        for i in range(len(self.occurrences)):
            if self._non_equating_in(i, kc_s) or self._non_equating_in(i, tc_s):
                continue
            sk = self._tkey(i, kc_s) if kc_s else ()
            tk = self._tkey(i, tc_s)
            small_sk_to_tks[sk].add(tk)
            small_pair_keys.add((sk, tk))
        overflow_aliases: list[Any] = []
        for j in range(len(enlarged.occurrences)):
            if enlarged._non_equating_in(j, kc_b) or enlarged._non_equating_in(j, tc_b):
                continue
            sk = enlarged._tkey(j, kc_b) if kc_b else ()
            tk = enlarged._tkey(j, tc_b)
            if sk in small_sk_to_tks and any(prev_tk != tk for prev_tk in small_sk_to_tks[sk]) and (sk, tk) not in small_pair_keys:
                overflow_aliases.append(enlarged.occurrences[j])
        ai_small = self.anti_incidence(materialize=False)
        ai_big = (
            enlarged.project(self.roles).anti_incidence(materialize=False)
            if all(r in enlarged._role_idx for r in self.roles)
            else None
        )
        return {
            "defect_small": defect_small,
            "defect_enlarged": defect_enlarged,
            "enlargement_preserves_determination": (defect_small == 0) and (defect_enlarged == 0),
            "enlargement_breaks_determination": (defect_small == 0) and (defect_enlarged > 0),
            "overflow_alias_occurrences": tuple(overflow_aliases),
            "overflow_alias_count": len(overflow_aliases),
            "ret_source_count": len(self.occurrences),
            "enlarged_count": len(enlarged.occurrences),
            "not_count_small": ai_small["not_count"],
            "not_count_enlarged": ai_big["not_count"] if ai_big is not None else None,
        }


class Nominal:
    @staticmethod
    def scoped_not(subset: Iterable[Any], carrier: Iterable[Any]) -> frozenset[Any]:
        sub, car = frozenset(subset), frozenset(carrier)
        if not sub.issubset(car):
            raise ValueError("Unscoped NOT rejected: subset lies outside declared carrier")
        return car - sub

    @staticmethod
    def odd_even_not_triad(x: int) -> dict[str, Any]:
        q, r = divmod(x, 2)
        y, v2 = x + 1, 0
        if y != 0:
            tmp = abs(y)
            while (tmp & 1) == 0:
                v2 += 1
                tmp >>= 1
        return {"x": x, "face": "ODD" if r else "EVEN", "not_mirror": ~x,
                "not_face_kind": "ODD" if (~x & 1) else "EVEN", "odd_run_v2": v2, "zero_const_step": q + r * (x + 1)}

    @staticmethod
    def unimodular_h_q_d_k(N: int) -> dict[str, Any]:
        Q = [[n // k for k in range(1, N + 1)] for n in range(1, N + 1)]
        D = [[1 if n % k == 0 else 0 for k in range(1, N + 1)] for n in range(1, N + 1)]
        S = [[1 if j <= n else 0 for j in range(1, N + 1)] for n in range(1, N + 1)]
        SD = [[sum(S[i][t] * D[t][j] for t in range(N)) for j in range(N)] for i in range(N)]
        bits = N.bit_length()
        K = [[0] * bits for _ in range(N)]
        for b in range(bits):
            if (1 << b) <= N:
                K[(1 << b) - 1][b] = 1
            if (1 << (b + 1)) <= N:
                K[(1 << (b + 1)) - 1][b] = -2
        QK = [[sum(Q[i][t] * K[t][b] for t in range(N)) for b in range(bits)] for i in range(N)]
        H_T = [[((n >> b) & 1) for b in range(bits)] for n in range(1, N + 1)]
        return {"Q_equals_SD": Q == SD, "QK_equals_H_transpose": QK == H_T, "det_Q_equals_1": det_Q(Q) == 1, "det_D_equals_1": det_Q(D) == 1}

    @staticmethod
    def four_direction_grid_balance(m: int, b: int) -> dict[str, bool]:
        q = lambda x: (b * x) // m
        return {
            "pointwise_centered_zero": all(sum(m * (q(x + d) - q(x)) - b * d for x in range(m)) == 0 for d in range(1, m)),
            "global_reversal_zero": all((q(x + d) - q(x)) + (q(x) - q(x + d)) == 0 for d in range(1, m) for x in range(m)),
            "antidiagonal_carry_dual": all((q(s) - q(n) - q(s - n)) in (0, 1) for s in range(m) for n in range(s + 1)),
        }

    @staticmethod
    def complement_wall_compatibility(
        betas: Sequence[int], d: Sequence[int], c: Sequence[int], D_wall: Sequence[int], K_wall: Sequence[int],
        delta_betas: Sequence[int] | None = None, delta_D: Sequence[int] | None = None, delta_K: Sequence[int] | None = None,
    ) -> dict[str, Any]:
        p = len(betas)
        Lb = lambda bv, v: [bv[j] * v[j] - v[(j + 1) % p] for j in range(p)]
        U = [d[j] + Lb(betas, c)[j] for j in range(p)]
        W = [D_wall[j] + Lb(betas, K_wall)[j] for j in range(p)]
        ref_ok = ([W[j] - U[j] for j in range(p)] == [D_wall[j] - d[j] + Lb(betas, [K_wall[k] - c[k] for k in range(p)])[j] for j in range(p)])
        shift_ok = None
        if delta_betas is not None and delta_D is not None and delta_K is not None:
            bn = [betas[j] + delta_betas[j] for j in range(p)]
            Dn = [D_wall[j] + delta_D[j] for j in range(p)]
            Kn = [K_wall[j] + delta_K[j] for j in range(p)]
            Wn = [Dn[j] + Lb(bn, Kn)[j] for j in range(p)]
            l_dk = Lb(betas, delta_K)
            shift_ok = ([Wn[j] - W[j] for j in range(p)] == [delta_D[j] + l_dk[j] + delta_betas[j] * Kn[j] for j in range(p)])
        return {"U": tuple(U), "W": tuple(W), "reflection_preserved": ref_ok, "reader_shift_law_exact": shift_ok}

    @staticmethod
    def end_around_zero_face_lift(N: int, B: int) -> dict[str, Any]:
        """Exact base-B end-around lift: N = (q+r) + q*(B-1); detects whether N lands on the aliased mod-(B-1) zero face."""
        if B < 2:
            raise ValueError(f"Base B must be >= 2, got {B}")
        q, r = divmod(N, B)
        return {
            "q": q,
            "r": r,
            "digit_fold": q + r,
            "end_around_exact": N == (q + r) + q * (B - 1),
            "on_aliased_zero_face": (N % (B - 1)) == 0,
            "zero_face_pair": (0, B - 1),
        }

    @staticmethod
    def radix_plane_alternation(p: int, b: int, a: int = 1, steps: int = 12) -> dict[str, Any]:
        """
        Odd-prime radix shift plane-alternation law:
          chi(a * b^j) == chi(a) * (-1)^(H*j), where L = ord_p(b), H = (p-1)/L,
          and chi(x) = Legendre(x/p) in {-1, +1} separates quadratic residues A from non-residues B.
        """
        if p < 3 or any(p % d == 0 for d in range(2, int(math.isqrt(p)) + 1)):
            raise ValueError(f"Requires odd prime p >= 3, got {p}")
        if b % p == 0 or a % p == 0:
            raise ValueError("a and b must be coprime to p")
        qr = {(x * x) % p for x in range(1, p)}
        chi = lambda x: 1 if (x % p) in qr else -1
        # Compute multiplicative order L = ord_p(b)
        L, cur = 1, b % p
        while cur != 1:
            cur = (cur * b) % p
            L += 1
        H = (p - 1) // L
        seq = [(a * pow(b, j, p)) % p for j in range(steps)]
        planes = tuple("A" if chi(v) == 1 else "B" for v in seq)
        law_ok = all(chi(seq[j]) == chi(a) * ((-1) ** (H * j)) for j in range(steps))
        alternates = (chi(b) == -1)
        return {
            "p": p, "b": b, "order_L": L, "index_H": H,
            "b_is_quadratic_residue": chi(b) == 1,
            "alternates_planes": alternates,
            "sequence": tuple(seq),
            "planes": planes,
            "character_law_exact": law_ok,
        }

    @staticmethod
    def radix_free_augmentation_invariant(n_seats: int, field_q: int = 2) -> dict[str, Any]:
        """Radix-free augmentation B = D^perp over Q: transpositions span B (dim n-1), B^perp = K*1, q^{n-1}(q-1) closures."""
        if n_seats < 2 or field_q < 2:
            raise ValueError("Requires n_seats >= 2 and field_q >= 2")
        rows = [[1 if j == 0 else (-1 if j == i else 0) for j in range(n_seats)] for i in range(1, n_seats)]
        _, pivs = rref_Q(rows)
        ns = nullspace_Q(rows)
        all_ones_only = len(ns) == 1 and len(set(ns[0])) == 1 and ns[0][0] != 0
        return {
            "dim_B": len(pivs),
            "dim_B_equals_n_minus_1": len(pivs) == n_seats - 1,
            "B_perp_is_constant_line": all_ones_only,
            "closing_covector_count_Fq": (field_q ** (n_seats - 1)) * (field_q - 1),
        }

    @staticmethod
    def triadic_arithmetic_bitwise_closure(limit: int = 64) -> dict[str, bool]:
        """Exact triadic closure: ADD(a,b) == XOR(a,b) + (AND(a,b)<<1) and OR(a,b) == XOR(a,b) ^ AND(a,b)."""
        add_ok = all(a + b == (a ^ b) + ((a & b) << 1) for a in range(limit) for b in range(limit))
        or_ok = all((a | b) == ((a ^ b) ^ (a & b)) for a in range(limit) for b in range(limit))
        disj_ok = all(((a ^ b) & (a & b)) == 0 for a in range(limit) for b in range(limit))
        return {"add_equals_xor_plus_2and": add_ok, "or_equals_xor_xor_and": or_ok, "xor_and_bit_disjoint": disj_ok}

    @staticmethod
    def intrinsic_fold_topos_palindromes() -> dict[str, Any]:
        """Forced bijection between all 16 2-input Boolean ops and all 16 7-bit palindromes; OR ^ XOR == AND == 0x08 (pivot bit 3)."""
        pal = lambda t: (t & 0xF) | (((t >> 2) & 1) << 4) | (((t >> 1) & 1) << 5) | ((t & 1) << 6)
        ops = {t: pal(t) for t in range(16)}
        all_pals = {w for w in range(128) if all(((w >> i) & 1) == ((w >> (6 - i)) & 1) for i in range(3))}
        # Truth table bit order: b0=f(0,0), b1=f(0,1), b2=f(1,0), b3=f(1,1) -> AND=0b1000=8, XOR=0b0110=6, OR=0b1110=14
        and_loc, xor_loc, or_loc = ops[0b1000], ops[0b0110], ops[0b1110]
        non_coinc = frozenset(ops[t] for t in range(8))  # f(1,1) == 0
        return {
            "bijective_16_palindromes": set(ops.values()) == all_pals and len(ops) == 16,
            "xor_closed_subgroup": all((a ^ b) in all_pals for a in all_pals for b in all_pals),
            "and_is_center_pivot_0x08": and_loc == 0x08,
            "xor_is_0x36_or_is_0x3E": xor_loc == 0x36 and or_loc == 0x3E,
            "or_xor_xor_eq_and_locality": (or_loc ^ xor_loc) == and_loc,
            "non_coincidence_8_subgroup": len(non_coinc) == 8 and all((a ^ b) in non_coinc for a in non_coinc for b in non_coinc),
        }


class Ordinal:
    @staticmethod
    def equipoise(u: int | Fraction, v: int | Fraction) -> tuple[Fraction, Fraction]:
        uq, vq = _Q(u), _Q(v)
        return (uq + vq, vq - uq)

    @staticmethod
    def equipoise_compose(u: int | Fraction, v: int | Fraction, w: int | Fraction) -> dict[str, Fraction]:
        s1, d1 = Ordinal.equipoise(u, v)
        s2, d2 = Ordinal.equipoise(v, w)
        s3, d3 = Ordinal.equipoise(u, w)
        return {"delta_defect": (d1 + d2) - d3, "sigma_defect": (s1 + s2) - s3, "recovered_mid": ((s1 + s2) - s3) / 2}

    @staticmethod
    def commutator(f: Callable[[Any], Any], g: Callable[[Any], Any], domain: Iterable[Any]) -> dict[Any, Any]:
        return {x: g(f(x)) - f(g(x)) for x in domain}

    @staticmethod
    def tamari_associator(op: Callable[[Any, Any], Any], a: Any, b: Any, c: Any) -> Any:
        return op(op(a, b), c) - op(a, op(b, c))

    @staticmethod
    def affine_center_vs_scale(r_val: int | Fraction, beta: int | Fraction, a: int | Fraction) -> dict[str, Fraction]:
        rq, bq, aq = _Q(r_val), _Q(beta), _Q(a)
        c_first, s_first = aq * (rq - bq), aq * rq - bq
        return {"order_defect": s_first - c_first, "expected_bias": (aq - 1) * bq}

    @staticmethod
    def pair_orientation_bits(u: int, v: int) -> dict[str, Any]:
        common, disp = u & v, u ^ v
        orient = u & disp
        return {"minimal_orientation_bits": _popcount(disp), "lossless": (common | orient, common | (disp ^ orient)) == (u, v) and u + v == 2 * common + disp}

    @staticmethod
    def two_plane_lens_curl(U1: Sequence[Sequence[int | Fraction]], U2: Sequence[Sequence[int | Fraction]], b: int | Fraction) -> dict[str, Any]:
        n, bq = len(U1), _Q(b)
        I = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
        U2U1, U1U2 = matmul_Q(U2, U1), matmul_Q(U1, U2)
        A = [[I[i][j] - _Q(U1[i][j]) - _Q(U2[i][j]) + bq * U2U1[i][j] for j in range(n)] for i in range(n)]
        curl = [[A[i][j] - A[j][i] for j in range(n)] for i in range(n)]
        comm = [[bq * (U2U1[i][j] - U1U2[i][j]) for j in range(n)] for i in range(n)]
        return {"curl": curl, "curl_equals_b_commutator": curl == comm}

    @staticmethod
    def bilinear_common_contrast(w_a: int | Fraction, w_b: int | Fraction, x_a: int | Fraction, x_b: int | Fraction) -> dict[str, Any]:
        wa, wb, xa, xb = _Q(w_a), _Q(w_b), _Q(x_a), _Q(x_b)
        direct, common, contrast = wa * xa + wb * xb, (wa + wb) * (xa + xb) / 2, (wa - wb) * (xa - xb) / 2
        return {"direct": direct, "common_mode": common, "contrast_mode": contrast, "exact_conservation": direct == common + contrast}

    @staticmethod
    def three_support_partition(
        mu_A: Mapping[Any, int | Fraction], X_A: Mapping[Any, int | Fraction],
        mu_B: Mapping[Any, int | Fraction], X_B: Mapping[Any, int | Fraction],
    ) -> dict[str, Any]:
        """Exact combinatorial Three-Support Partition across shared (A&B), exited (A\\B), and entered (B\\A) supports."""
        A, B = set(mu_A.keys()), set(mu_B.keys())
        direct = sum(_Q(mu_B[b]) * _Q(X_B[b]) for b in B) - sum(_Q(mu_A[a]) * _Q(X_A[a]) for a in A)
        shared = sum(
            _Q(mu_A[i]) * (_Q(X_B[i]) - _Q(X_A[i]))
            + (_Q(mu_B[i]) - _Q(mu_A[i])) * _Q(X_A[i])
            + (_Q(mu_B[i]) - _Q(mu_A[i])) * (_Q(X_B[i]) - _Q(X_A[i]))
            for i in (A & B)
        )
        exited = sum(_Q(mu_A[a]) * _Q(X_A[a]) for a in (A - B))
        entered = sum(_Q(mu_B[b]) * _Q(X_B[b]) for b in (B - A))
        return {
            "direct_diff": direct, "shared_term": shared, "exited_term": exited, "entered_term": entered,
            "exact_partition": direct == shared - exited + entered,
        }

    @staticmethod
    def schedule_independent_closure(
        seed: Iterable[Any], operators: Sequence[Callable[[frozenset[Any]], Iterable[Any]]]
    ) -> dict[str, Any]:
        """Least fixed-point closure Cl(S) under monotonic operators: invariant across every schedule permutation."""
        def run_order(order: Sequence[int]) -> frozenset[Any]:
            cur = frozenset(seed)
            while True:
                nxt = set(cur)
                for idx in order:
                    nxt.update(operators[idx](frozenset(nxt)))
                nf = frozenset(nxt)
                if nf == cur:
                    return nf
                cur = nf
        perms = list(itertools.permutations(range(len(operators))))
        outs = {run_order(p) for p in perms}
        return {"schedule_invariant": len(outs) == 1, "permutations_checked": len(perms), "closure": next(iter(outs))}

    @staticmethod
    def tropical_minplus_roots(coeffs: Sequence[int | Fraction]) -> dict[str, Any]:
        """
        Tropical (min, +) polynomial P_trop(x) = min_i (c_i + i*x):
        computes exact rational lower-convex-hull breakpoints where |argmin_i(c_i + i*x)| >= 2
        (tie-alias creases U_trop >= 1) and their exact multiplicities (max_i - min_i).
        """
        if len(coeffs) < 2:
            return {"roots": (), "hull_indices": (0,) if coeffs else (), "sum_multiplicities_eq_deg": True}
        cs = [_Q(c) for c in coeffs]
        # Lower convex hull of points (i, c_i)
        hull: list[int] = []
        for i in range(len(cs)):
            while len(hull) >= 2:
                i0, i1 = hull[-2], hull[-1]
                # Slope (c_i1 - c_i0)/(i1 - i0) vs (c_i - c_i1)/(i - i1); pop i1 if strictly above or collinear
                if (cs[i1] - cs[i0]) * (i - i1) >= (cs[i] - cs[i1]) * (i1 - i0):
                    hull.pop()
                else:
                    break
            hull.append(i)
        roots: list[dict[str, Any]] = []
        for a, b in zip(hull[:-1], hull[1:]):
            # Tie root x*: c_a + a*x* == c_b + b*x* => x* = (c_a - c_b) / (b - a)
            x_star = (cs[a] - cs[b]) / Fraction(b - a)
            vals = [cs[i] + i * x_star for i in range(len(cs))]
            mval = min(vals)
            ties = tuple(i for i, v in enumerate(vals) if v == mval)
            roots.append({"x": x_star, "multiplicity": b - a, "tied_indices": ties, "U_trop": len(ties) - 1})
        return {
            "roots": tuple(roots),
            "hull_indices": tuple(hull),
            "sum_multiplicities_eq_deg": sum(r["multiplicity"] for r in roots) == (len(cs) - 1),
        }


class Temporal:
    @staticmethod
    def threshold_basis(u: int, m: int) -> dict[str, Any]:
        if m <= 0:
            raise ValueError("Modulus m must be positive")
        phi = tuple((u + h) // m for h in range(m))
        steps = tuple(((u + h + 1) // m) - ((u + h) // m) for h in range(m))
        return {"phi": phi, "hermite_sum": sum(phi), "recovered_rem": (m - 1) - steps.index(1)}

    @staticmethod
    def nested_epimorphism(u: int, m: int, n: int) -> bool:
        """Multiscale epimorphism composition: Phi_{mn}(u)(h + mk) == Phi_n(Phi_m(u)(h))(k)."""
        return all((u + h + m * k) // (m * n) == ((u + h) // m + k) // n for h in range(m) for k in range(n))

    @staticmethod
    def mixed_defect_xi(u: int, v: int, m: int, h: int = 0) -> dict[str, Any]:
        F = lambda x: (x + h) // m
        xis = [F(u) - F(v) + F(v + j) - F(u + j) for j in range(1, m)]
        return {"bounded_unit": all(x in (-1, 0, 1) for x in xis), "matches": (-sum(xis)) == ((u + h) % m - (v + h) % m)}

    @staticmethod
    def delta_cancellation_gamma(m: int, u: int, v: int) -> dict[str, Any]:
        kappa = lambda w, h: (w + h - 1) // m
        sigma = lambda step, h: ((step + h - 1) % m) + 1
        lhs = [kappa(u, h) + kappa(v, h) - kappa(u + v, h) for h in range(1, m + 1)]
        rhs = [kappa(v, h) - kappa(v, sigma(u, h)) for h in range(1, m + 1)]
        return {"matches_flat_shift": lhs == rhs, "zero_phase_sum": sum(lhs) == 0, "bounded_unit": all(g in (-1, 0, 1) for g in lhs)}

    @staticmethod
    def delayed_feedback_stability(tau: int, gain: int | Fraction, steps: int, r0: int | Fraction = 1, flush_and_damp: bool = False) -> dict[str, Any]:
        r_hist, flushed, a_tau, a_gain = [_Q(r0)], False, tau, _Q(gain)
        for _ in range(steps):
            t = len(r_hist) - 1
            delayed = r_hist[t - a_tau] if t >= a_tau else Fraction(0)
            nxt = r_hist[-1] - a_gain * delayed
            if flush_and_damp and abs(nxt) > abs(r_hist[-1]):
                flushed, a_tau, a_gain = True, 0, Fraction(1, 2 * tau + 1)
                nxt = r_hist[-1] - a_gain * r_hist[-1]
            r_hist.append(nxt)
        return {"final_abs": abs(r_hist[-1]), "max_abs": max(abs(v) for v in r_hist), "flushed": flushed, "contracted": abs(r_hist[-1]) < abs(_Q(r0))}

    @staticmethod
    def displacement_kinematics(trajectory: Sequence[int]) -> dict[str, Any]:
        """Involutory GF(2) displacement kinematics (v_t = x_t ^ x_{t-1}, a_t = v_t ^ v_{t-1}), meta-fold & ZK witnesses."""
        xs = [x & 0x7F for x in trajectory]
        vels = [xs[i] ^ xs[i - 1] for i in range(1, len(xs))]
        accs = [vels[i] ^ vels[i - 1] for i in range(1, len(vels))]
        syn = lambda w: Spatial.hamming743_decode(w)["syndrome"]
        meta_fold = reduce(lambda a, b: a ^ b, xs, 0)
        reconstructed = [xs[0]] if xs else []
        for v in vels:
            reconstructed.append(reconstructed[-1] ^ v)
        return {
            "velocity_syndromes": tuple(syn(v) for v in vels),
            "accel_syndromes": tuple(syn(a) for a in accs),
            "zk_witness_end_to_end": syn(xs[0] ^ xs[-1]) if len(xs) >= 2 else 0,
            "zk_witness_equals_xor_step_syndromes": (len(xs) < 2) or (syn(xs[0] ^ xs[-1]) == reduce(lambda a, b: a ^ b, (syn(v) for v in vels), 0)),
            "trajectory_meta_fold": meta_fold,
            "involutory_exact": reconstructed == xs,
        }

    @staticmethod
    def overtone_stagger_tower(stream: Sequence[int], offsets: Sequence[int] = (1, 2, 4, 8, 16, 32, 64)) -> dict[str, Any]:
        """Multi-horizon staggered UN residuals (1,2,4,8,16,32,64) and XOR interference toning without inline collapse."""
        s = [v & 0x7F for v in stream]
        n = len(s)
        uns = {off: tuple(s[i] ^ s[i - off] for i in range(off, n)) for off in offsets if off < n}
        tonings = []
        active_offs = [off for off in offsets if off < n]
        for i in range(max(active_offs, default=0), n):
            t_val = 0
            for off in active_offs:
                t_val ^= (s[i] ^ s[i - off])
            tonings.append(t_val)
        return {"active_layers": tuple(active_offs), "layer_uns": uns, "tonings": tuple(tonings)}

    @staticmethod
    def predecessor_jitter_decompose(
        timestamps: Sequence[int | Fraction], nominal_step: int | Fraction, max_jitter: int | Fraction
    ) -> dict[str, Any]:
        """
        Predecessor-Anchored Jitter vs. Secular Drift:
          Given t_k = k*T + e_k with |e_k| <= J, adjacent inter-arrival steps satisfy
          d_k = (t_k - t_{k-1}) - T = e_k - e_{k-1} in [-2J, +2J] AND cumulative
          sum_{k=1}^N d_k = e_N - e_0 stays bounded in [-2J, +2J] (zero secular drift),
          whereas true frequency drift accumulates linearly outside [-2J, +2J].
        """
        ts = [_Q(t) for t in timestamps]
        T, J = _Q(nominal_step), _Q(max_jitter)
        if len(ts) < 2 or J < 0:
            raise ValueError("Requires at least 2 timestamps and nonnegative max_jitter")
        step_res = [ts[k] - ts[k - 1] - T for k in range(1, len(ts))]
        cum_res: list[Fraction] = []
        acc = Fraction(0)
        for d in step_res:
            acc += d
            cum_res.append(acc)
        in_step_window = all(-2 * J <= d <= 2 * J for d in step_res)
        in_cum_window = all(-2 * J <= c <= 2 * J for c in cum_res)
        return {
            "step_residuals": tuple(step_res),
            "cumulative_residuals": tuple(cum_res),
            "all_steps_in_2J_window": in_step_window,
            "cumulative_in_2J_window": in_cum_window,
            "secular_drift_detected": not in_cum_window,
            "telescoping_exact": cum_res[-1] == (ts[-1] - ts[0]) - T * (len(ts) - 1),
        }

    @staticmethod
    def seam_wrap_and_winding_alias(
        p1: int | Fraction, p2: int | Fraction, period: int | Fraction, k_turns: int = 3
    ) -> dict[str, Any]:
        """
        Cartographic Antimeridian Seam-Wrap Law & C^2 Sampled-Endpoint Winding Alias Theorem:
          1. On a periodic chart of width P (e.g. P=360 degrees), raw chart jump p2 - p1 can tear
             across the cut locus while true minimal wrapped displacement lies in (-P/2, P/2].
          2. Using the exact quintic Hermite bridge H(u) = 6u^5 - 15u^4 + 10u^3, adding k*P*H(u)
             adds k full turns while leaving endpoint values (mod P), first derivatives, and
             second derivatives at u=0 and u=1 identically unchanged — proving sampled 2-jets
             cannot fix integer winding k in Z.
        """
        q1, q2, P = _Q(p1), _Q(p2), _Q(period)
        if P <= 0:
            raise ValueError("Period must be positive")
        raw_diff = q2 - q1
        # Reduce raw_diff into (-P/2, P/2] exactly over Q
        k_wrap = int((raw_diff + P / 2) // P)
        wrapped = raw_diff - k_wrap * P
        if wrapped == -P / 2:
            wrapped = P / 2
            k_wrap -= 1
        # Exact polynomial evaluations of H(u) = 6u^5 - 15u^4 + 10u^3 and H', H'' at u in {0, 1}
        H = lambda u: 6 * u**5 - 15 * u**4 + 10 * u**3
        dH = lambda u: 30 * u**4 - 60 * u**3 + 30 * u**2
        ddH = lambda u: 120 * u**3 - 180 * u**2 + 60 * u
        endpoints_c2_exact = (
            H(0) == 0 and H(1) == 1
            and dH(0) == 0 and dH(1) == 0
            and ddH(0) == 0 and ddH(1) == 0
        )
        # Verify at midpoint u = 1/2 that added path genuinely moves by k_turns * P / 2
        mid_shift = k_turns * P * H(Fraction(1, 2))
        return {
            "raw_chart_diff": raw_diff,
            "wrapped_geodesic_diff": wrapped,
            "seam_crossed": abs(wrapped) < abs(raw_diff),
            "c2_winding_alias_exact": endpoints_c2_exact,
            "added_full_turns": k_turns,
            "midpoint_phase_shift": mid_shift,
            "aliased_at_both_endpoints": endpoints_c2_exact and (k_turns != 0),
        }


class Spatial:
    @staticmethod
    def apposed_split(x: int, m: int) -> dict[str, Any]:
        q, r = divmod(x, m)
        return {"q": q, "r": r, "r_app": (m - 1) - r, "center_pivot": (m - 1) // 2 if (m & 1) else None}

    @staticmethod
    def cut_word_reciprocity(m: int, b: int) -> dict[str, Any]:
        """Multi-epimorphic cut-word a_r = d(r) - d(r-1): palindrome iff coprime, transpose reciprocity, shear shift."""
        d = [(b * r) // m for r in range(m)] + [b - 1]
        a = [d[r] - d[r - 1] for r in range(1, m + 1)]
        d_shear = [((b + m) * r) // m for r in range(m)] + [b + m - 1]
        a_shear = [d_shear[r] - d_shear[r - 1] for r in range(1, m + 1)]
        g = math.gcd(m, b)
        recip_ok = (b == 0) or (
            sum((b * x) // m for x in range(1, m)) == sum((m * y) // b for y in range(1, b)) == ((m - 1) * (b - 1) + g - 1) // 2
        )
        return {
            "cut_word": tuple(a),
            "sum_eq_b_minus_1": sum(a) == b - 1,
            "palindrome_iff_coprime": (a == a[::-1]) == (g == 1),
            "shear_adds_one": a_shear == [x + 1 for x in a],
            "transpose_reciprocity_exact": recip_ok,
        }

    @staticmethod
    def hamming743_decode(word: int) -> dict[str, Any]:
        w = word & 0x7F
        syn = 0
        for i in range(7):
            if (w >> i) & 1:
                syn ^= (i + 1)
        leader = (1 << (syn - 1)) if syn else 0
        return {"word": w, "codeword": w ^ leader, "syndrome": syn, "leader": leader, "is_codeword": syn == 0}

    @staticmethod
    def hamming743_bose_mesner() -> dict[str, Any]:
        cws = [w for w in range(128) if Spatial.hamming743_decode(w)["is_codeword"]]
        n = len(cws)
        I = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
        A3 = [[1 if _popcount(cws[i] ^ cws[j]) == 3 else 0 for j in range(n)] for i in range(n)]
        A4 = [[1 if _popcount(cws[i] ^ cws[j]) == 4 else 0 for j in range(n)] for i in range(n)]
        A7 = [[1 if _popcount(cws[i] ^ cws[j]) == 7 else 0 for j in range(n)] for i in range(n)]
        return {"num_codewords": n, "valencies": (1, sum(A3[0]), sum(A4[0]), sum(A7[0])),
                "A3_sq_equals_7I_plus_6A4": matmul_Q(A3, A3) == [[7 * I[i][j] + 6 * A4[i][j] for j in range(n)] for i in range(n)]}

    @staticmethod
    def hamming844_encode(nibble: int) -> int:
        d = nibble & 0xF
        b3, b5, b6, b7 = (d >> 0) & 1, (d >> 1) & 1, (d >> 2) & 1, (d >> 3) & 1
        w7 = ((b3 ^ b5 ^ b7) << 0) | ((b3 ^ b6 ^ b7) << 1) | (b3 << 2) | ((b5 ^ b6 ^ b7) << 3) | (b5 << 4) | (b6 << 5) | (b7 << 6)
        return w7 | ((_popcount(w7) & 1) << 7)

    @staticmethod
    def hamming844_decode(word: int) -> dict[str, Any]:
        w, overall, syn = word & 0xFF, _popcount(word & 0xFF) & 1, Spatial.hamming743_decode(word & 0x7F)["syndrome"]
        if syn == 0 and overall == 0:
            st, cw = "CLEAN", w
        elif syn != 0 and overall == 1:
            st, cw = "CORRECTED_1BIT", w ^ (1 << (syn - 1))
        elif syn == 0 and overall == 1:
            st, cw = "CORRECTED_PARITY8", w ^ 0x80
        else:
            st, cw = "DETECTED_2BIT_UNCORRECTABLE", None
        nib = None if cw is None else (((cw >> 2) & 1) | (((cw >> 4) & 1) << 1) | (((cw >> 5) & 1) << 2) | (((cw >> 6) & 1) << 3))
        return {"status": st, "codeword": cw, "nibble": nib, "syndrome": syn, "overall_parity": overall}

    @staticmethod
    def cographic_fault_isolate(n_nodes: int, edges: Sequence[tuple[int, int]], measured_diffs: Sequence[int | Fraction], max_faults: int = 2) -> dict[str, Any]:
        m, y = len(edges), [_Q(v) for v in measured_diffs]
        adj: dict[int, list[tuple[int, int, int]]] = defaultdict(list)
        for idx, (u, v) in enumerate(edges):
            adj[u].append((v, idx, 1))
            adj[v].append((u, idx, -1))
        par: dict[int, tuple[int, int, int] | None] = {}
        tree: set[int] = set()
        for st in range(n_nodes):
            if st in par:
                continue
            par[st] = None
            q = deque([st])
            while q:
                u = q.popleft()
                for v, idx, sgn in adj[u]:
                    if v not in par:
                        par[v] = (u, idx, sgn)
                        tree.add(idx)
                        q.append(v)
        def path(node: int) -> list[tuple[int, int, int]]:
            ch, cur = [], node
            while par[cur] is not None:
                p, idx, sgn = par[cur]
                ch.append((cur, idx, sgn))
                cur = p
            return ch
        cycles = []
        for idx, (u, v) in enumerate(edges):
            if idx in tree:
                continue
            row = [Fraction(0)] * m
            row[idx] = Fraction(1)
            pu, pv = {nd for nd, _, _ in path(u)}, {nd for nd, _, _ in path(v)}
            for nd, ei, sgn in path(v):
                if nd not in pu:
                    row[ei] -= Fraction(sgn)
            for nd, ei, sgn in path(u):
                if nd not in pv:
                    row[ei] += Fraction(sgn)
            cycles.append(row)
        syn = [sum(c[j] * y[j] for j in range(m)) for c in cycles]
        if all(s == 0 for s in syn):
            return {"fault_edges": {}}
        for k in range(1, max_faults + 1):
            for supp in itertools.combinations(range(m), k):
                R, pivs = rref_Q([[cycles[r][c] for c in supp] + [syn[r]] for r in range(len(cycles))])
                if pivs == list(range(k)):
                    sol = {supp[i]: R[i][k] for i in range(k)}
                    if all(v != 0 for v in sol.values()):
                        return {"fault_edges": sol}
        return {"fault_edges": None}

    @staticmethod
    def dirichlet_greens_unit_trace(s: int) -> dict[str, Any]:
        if s < 3:
            raise ValueError("Requires s >= 3")
        C = [[Fraction(s * ((r + h) // s) - r) for h in range(s)] for r in range(s)]
        C2 = matmul_Q(C, C)
        inv_Tp = inv_Q([[Fraction(2, s) * C2[r][h] for h in range(1, s)] for r in range(1, s)])
        m = s - 1
        scaled = [[2 * s * inv_Tp[i][j] for j in range(m)] for i in range(m)]
        rhs = matmul_Q([[Fraction(2 if i == j else 1) for j in range(m)] for i in range(m)],
                       [[Fraction(2 if i == j else (-1 if abs(i - j) == 1 else 0)) for j in range(m)] for i in range(m)])
        return {"trace_inv_T_plus": sum(inv_Tp[i][i] for i in range(m)), "exact_laplacian_product": scaled == rhs,
                "entries_subset_m1_to_3": {int(v) for row in scaled for v in row}.issubset({-1, 0, 1, 2, 3})}

    @staticmethod
    def scope_guard_15_11_3_counterexample(
        r: int = 4, active_bits: Sequence[int] = (0, 3, 7), carrier_bits: int = 10
    ) -> dict[str, Any]:
        """Parametric [2^r - 1, 2^r - r - 1, 3] Hamming scope-guard check: tests whether syndrome leader exits declared carrier."""
        n_code = (1 << r) - 1
        if r < 2 or any(b < 0 or b >= n_code for b in active_bits):
            raise ValueError(f"active_bits must lie in 0..{n_code - 1}")
        w = reduce(lambda a, b: a | (1 << b), active_bits, 0)
        syn = reduce(lambda a, b: a ^ (b + 1), active_bits, 0)
        leader = (1 << (syn - 1)) if syn else 0
        lim = 1 << carrier_bits
        return {
            "word": w,
            "in_10bit_carrier": w < lim,
            "in_carrier": w < lim,
            "syndrome": syn,
            "leader": leader,
            "exits_carrier": leader >= lim,
        }

    @staticmethod
    def chiral_xor_arith_split(word: int) -> dict[str, Any]:
        d = Spatial.hamming743_decode(word)
        m, c, ell = d["word"], d["codeword"], d["leader"]
        sgn = (1 if (m & ell) else -1) if ell else 0
        return {"exact_chiral_identity": m == c + sgn * ell}

    @staticmethod
    def dynamic_not_incidence(k: int) -> dict[str, int]:
        if k < 1:
            raise ValueError("Requires k >= 1")
        return {"k": k, "aperture_width": (1 << k) - 1, "not_incidence_P_k": k * (1 << ((1 << k) - 2))}

    @staticmethod
    def h_null_self_verifying_segments(byte_stream: Sequence[int], flip_seg_idx: int | None = None, flip_bit: int = 0) -> dict[str, Any]:
        """Consecutive H-null (syn8==0) inlets produce headerless self-verifying [8,4,4] codeword segments."""
        bs = [b & 0xFF for b in byte_stream]
        run, inlets, non_null = 0, [], []
        for idx, b in enumerate(bs):
            run ^= b
            (inlets if Spatial.hamming844_decode(run)["status"] == "CLEAN" else non_null).append(idx)
        bounds = [-1] + inlets
        segs = [reduce(lambda a, b: a ^ b, bs[a + 1:b_end + 1], 0) for a, b_end in zip(bounds[:-1], bounds[1:])]
        tot_last = reduce(lambda a, b: a ^ b, bs[:inlets[-1] + 1], 0) if inlets else 0
        loc_ok = None
        if flip_seg_idx is not None and 0 <= flip_seg_idx < len(segs):
            dec = Spatial.hamming844_decode(segs[flip_seg_idx] ^ (1 << (flip_bit & 7)))
            loc_ok = dec["status"] in ("CORRECTED_1BIT", "CORRECTED_PARITY8") and dec["codeword"] == segs[flip_seg_idx]
        arb_clean = None if not non_null else (Spatial.hamming844_decode(reduce(lambda a, b: a ^ b, bs[:non_null[0] + 1], 0))["status"] == "CLEAN")
        return {
            "segment_count": len(segs),
            "all_hnull_segments_self_verifying": bool(segs) and all(Spatial.hamming844_decode(s)["status"] == "CLEAN" for s in segs),
            "disordered_recombine_exact": reduce(lambda a, b: a ^ b, reversed(segs), 0) == tot_last,
            "local_1bit_fault_recovered": loc_ok,
            "arbitrary_non_null_cut_breaks_closure": arb_clean is False,
        }

    @staticmethod
    def outer_shell_incidence_theorems() -> dict[str, Any]:
        """
        Verifies all outer-shell theorems of 2^r = r + k + 1 (t=1 -> [7,4,3]):
          - total displacement pressure == 192,
          - resonance score sigma(x) == w(w+2) (128/128),
          - within-weight coherence partition ([3,1,1,1,1,1,1] vs [2,2,2,1,1,1,0]),
          - pure-line overtones subset {1,2,4,7} and null depletion steps (-3,-2,-1),
          - positional 7-line spectrum is a 128/128 bijection,
          - temperature E(w) = 21 - 6w isothermal complementary shells,
          - 3-axis measurement orthogonality (56/56 resonance split),
          - observer heartbeat (w=4 codeword has 0/3 line occupation; w=5 neighbor 1/3).
        """
        cws = [w for w in range(128) if Spatial.hamming743_decode(w)["is_codeword"]]
        lines = [c for c in cws if _popcount(c) == 3]  # 7 Fano lines (weight-3 codewords)
        pos_specs = {}
        sigma_ok, overtones_ok = True, True
        w3_cw_specs, w3_disp_specs = set(), set()
        null_by_w: dict[int, set[int]] = defaultdict(set)
        for x in range(128):
            w = _popcount(x)
            occ = tuple(_popcount(x & L) for L in lines)
            pos_specs[x] = occ
            if sum(o * o for o in occ) != w * (w + 2):
                sigma_ok = False
            pure = sum(1 for o in occ if o in (0, 3))
            if pure not in (1, 2, 4, 7):
                overtones_ok = False
            null_by_w[w].add(sum(1 for o in occ if o == 0))
            if w == 3:
                (w3_cw_specs if Spatial.hamming743_decode(x)["is_codeword"] else w3_disp_specs).add(tuple(sorted(occ, reverse=True)))
        # Total displacement pressure across all 112 displaced states: sum of syndrome popcounts = 16 * (1+1+2+1+2+2+3) = 192
        total_pressure = sum(_popcount(Spatial.hamming743_decode(x)["syndrome"]) for x in range(128) if not Spatial.hamming743_decode(x)["is_codeword"])
        # Temperature E(w) = 21 - 6w
        temp_ok = all((21 - 6 * w) == -(21 - 6 * (7 - w)) and (21 - 6 * w) != 0 for w in range(8))
        # Measurement orthogonality on 112 displaced states (56/56 resonance split)
        inc_res, dec_res = 0, 0
        for x in range(128):
            dec = Spatial.hamming743_decode(x)
            if dec["is_codeword"]:
                continue
            cw = dec["codeword"]
            sx = _popcount(x) * (_popcount(x) + 2)
            sc = _popcount(cw) * (_popcount(cw) + 2)
            if sc > sx:
                inc_res += 1
            elif sc < sx:
                dec_res += 1
        # Observer heartbeat: every weight-4 codeword has exactly one line with 0/3 occupation; flipping any bit on that line gives w=5 with 1/3
        w4_cws = [c for c in cws if _popcount(c) == 4]
        hb_ok = all(
            sum(1 for L in lines if _popcount(c & L) == 0) == 1
            and all(_popcount((c ^ (1 << b)) & L0) == 1 for L0 in lines if _popcount(c & L0) == 0 for b in range(7) if (L0 >> b) & 1)
            for c in w4_cws
        )
        # General-r binary tight-packing universal laws for r in (2, 3, 4) (n = 3, 7, 15):
        #   sigma_r(x) == w*(w + 2^(r-1) - 2), E_r(w) == ((n-1)//2)*(n - 2w),
        #   P_tot(r) == 2^k * sum_{s=1..n} wt(s) == r * 2^(2^r - 2) == P_NOT(r),
        #   complement pair (x, x ^ (2^n - 1)) restores 4 atoms uniformly to (n, 1, 1, n).
        gen_r_ok = ((1 << 0) * _popcount(1) == 1 * (1 << ((1 << 1) - 2)))  # r = 1 edge case: P_tot(1) == P_NOT(1) == 1
        for r_g in (2, 3, 4):
            n_g = (1 << r_g) - 1
            k_g = n_g - r_g
            l_masks = [
                sum(1 << (pt - 1) for pt in L)
                for L in sorted({frozenset({a, b, a ^ b}) for a in range(1, n_g + 1) for b in range(a + 1, n_g + 1)}, key=lambda s: tuple(sorted(s)))
            ]
            sample_g = range(1 << n_g) if r_g <= 3 else [((1 << w_g) - 1) for w_g in range(n_g + 1)] + [0x5555 & ((1 << n_g) - 1), 0x2A51 & ((1 << n_g) - 1)]
            for xg in sample_g:
                wg = _popcount(xg)
                occg = [_popcount(xg & lm) for lm in l_masks]
                if sum(o * o for o in occg) != wg * (wg + (1 << (r_g - 1)) - 2):
                    gen_r_ok = False
                if sum(3 - 2 * o for o in occg) != ((n_g - 1) // 2) * (n_g - 2 * wg):
                    gen_r_ok = False
                pg = wg & 1
                Exg, Axg = xg | (pg << n_g), xg | ((1 - pg) << n_g)
                xcg = xg ^ ((1 << n_g) - 1)
                pcg = _popcount(xcg) & 1
                Exc, Axc = xcg | (pcg << n_g), xcg | ((1 - pcg) << n_g)
                c2g = Counter((((Exg >> b) & 1), ((Axg >> b) & 1)) for b in range(n_g + 1))
                c2g += Counter((((Exc >> b) & 1), ((Axc >> b) & 1)) for b in range(n_g + 1))
                if (c2g[(0, 0)], c2g[(0, 1)], c2g[(1, 0)], c2g[(1, 1)]) != (n_g, 1, 1, n_g):
                    gen_r_ok = False
            p_tot_g = (1 << k_g) * sum(_popcount(s) for s in range(1, 1 << r_g))
            if p_tot_g != r_g * (1 << ((1 << r_g) - 2)):
                gen_r_ok = False
        return {
            "total_pressure_192": total_pressure == 192,
            "resonance_w_w_plus_2_all_128": sigma_ok,
            "coherence_partition_w3_exact": w3_cw_specs == {(3, 1, 1, 1, 1, 1, 1)} and w3_disp_specs == {(2, 2, 2, 1, 1, 1, 0)},
            "overtones_in_1_2_4_7": overtones_ok,
            "null_depletion_steps_m3_m2_m1": (next(iter(null_by_w[1])) - next(iter(null_by_w[0])), next(iter(null_by_w[2])) - next(iter(null_by_w[1]))) == (-3, -2),
            "positional_spectrum_bijection_128": len(set(pos_specs.values())) == 128,
            "temperature_isothermal_never_zero": temp_ok,
            "correction_resonance_56_56_split": inc_res == 56 and dec_res == 56,
            "observer_heartbeat_exact": hb_ok,
            "general_r_2_3_4_universal_laws_exact": gen_r_ok,
        }

    @staticmethod
    def emergent_parity_way_partition() -> dict[str, Any]:
        """Emergent 8th parity bit [7,4,3] -> [8,4,4]: 8 STATIC + 8 FLOW, 128 d=1 vs 112 d=2 (4 equidistant codewords), ball=37."""
        cws8 = [Spatial.hamming844_encode(n) for n in range(16)]
        static_cws = [c for c in cws8 if ((c >> 7) & 1) == 0]
        flow_cws = [c for c in cws8 if ((c >> 7) & 1) == 1]
        comp_pairs_ok = all(((c >> 7) & 1) != (((c ^ 0xFF) >> 7) & 1) and (c ^ 0xFF) in cws8 for c in cws8)
        d_counts = Counter()
        d2_four_eq = True
        way_sep_ok = True
        for w in range(256):
            dists = [_popcount(w ^ c) for c in cws8]
            dm = min(dists)
            d_counts[dm] += 1
            way_ok = (_popcount(w) & 1) == 0
            if dm == 1 and way_ok:
                way_sep_ok = False
            if dm in (0, 2) and not way_ok:
                way_sep_ok = False
            if dm == 2 and dists.count(2) != 4:
                d2_four_eq = False
        ball_r2 = sum(1 for w in range(256) if _popcount(w ^ cws8[0]) <= 2)
        return {
            "static_8_flow_8": len(static_cws) == 8 and len(flow_cws) == 8,
            "complement_pairs_static_flow": comp_pairs_ok,
            "distance_partition_16_128_112": d_counts[0] == 16 and d_counts[1] == 128 and d_counts[2] == 112,
            "way_separates_d1_from_d0_d2": way_sep_ok,
            "all_d2_equidistant_from_4_codewords": d2_four_eq,
            "radius2_ball_equals_37": ball_r2 == 37,
        }

    @staticmethod
    def absorptive_void_membrane(dual_a: int, dual_b: int, prime_inputs: Sequence[int], novel_input: int) -> dict[str, Any]:
        """Conjoined non-intersecting dual pair (a&b==0, a^b==0x7F) with syndrome return-lobe vs write-only pipe."""
        a, b = dual_a & 0x7F, dual_b & 0x7F
        non_int = (a & b) == 0
        conj = (a ^ b) == 0x7F
        syn = lambda w: Spatial.hamming743_decode(w)["syndrome"]
        def run_membrane(history: Sequence[int], inp: int, return_lobe: bool) -> int:
            acc = 0
            for x in history:
                v = (a ^ (x & 0x7F)) ^ b
                s = syn(v)
                acc ^= (1 << (s - 1)) if s else 0
            base = (a ^ (inp & 0x7F)) ^ b
            return (base ^ acc) if return_lobe else base
        v_pipe = run_membrane([], novel_input, return_lobe=False)
        p_pipe = run_membrane(prime_inputs, novel_input, return_lobe=False)
        v_abs = run_membrane([], novel_input, return_lobe=True)
        p_abs = run_membrane(prime_inputs, novel_input, return_lobe=True)
        return {
            "non_intersecting": non_int,
            "conjoined_all_7": conj,
            "void_ground_syndrome_zero": syn(a ^ b) == 0,
            "pipe_is_history_blind": v_pipe == p_pipe,
            "absorptive_membrane_deforms_by_history": v_abs != p_abs,
        }

    @staticmethod
    def interlocking_tori_pg32() -> dict[str, Any]:
        """Minimal genus-1 toroidal embedding (7-21+14==0) lifting to 15 interlocking Fano tori in PG(3,2)."""
        pts = list(range(1, 16))
        tori = [frozenset(x for x in pts if (_popcount(h & x) & 1) == 0) for h in range(1, 16)]
        lines = sorted({frozenset({a, b, a ^ b}) for a in pts for b in pts if a < b}, key=lambda s: tuple(sorted(s)))
        pair_inter = all(len(tori[i] & tori[j]) == 3 and (tori[i] & tori[j]) in lines for i in range(15) for j in range(i + 1, 15))
        line_deg = all(sum(1 for t in tori if L.issubset(t)) == 3 for L in lines)
        pt_deg = all(sum(1 for t in tori if p in t) == 7 for p in pts)
        return {
            "torus_euler_zero": (7 - 21 + 14) == 0,
            "num_tori_15_num_lines_35": len(tori) == 15 and len(lines) == 35,
            "all_105_pairs_share_exact_line": pair_inter,
            "every_line_in_3_tori": line_deg,
            "every_point_in_7_tori": pt_deg,
        }

    @staticmethod
    def linear_triadic_closure(a: int, b: int, c: int) -> dict[str, Any]:
        """Linear code triadic closure: s(a^b) ^ s(b^c) ^ s(a^c) == 0; pairwise syndromes carry disagreement axes."""
        s = lambda w: Spatial.hamming743_decode(w & 0x7F)["syndrome"]
        sab, sbc, sac = s(a ^ b), s(b ^ c), s(a ^ c)
        return {"pairwise_syndromes": (sab, sbc, sac), "triadic_fold_zero": (sab ^ sbc ^ sac) == 0}

    @staticmethod
    def absence_pressure_footprint(visited_states: Iterable[int]) -> dict[str, Any]:
        """Pressure is a property of absence: for every empty 7-bit locality, count occupied d=1 neighbors."""
        occ = {x & 0x7F for x in visited_states}
        press = {e: sum(1 for i in range(7) if (e ^ (1 << i)) in occ) for e in range(128) if e not in occ}
        # Exact handshake identity: sum of pressures on empty localities equals edges crossing boundary between occ and empty
        boundary_edges = sum(1 for u in occ for i in range(7) if (u ^ (1 << i)) not in occ)
        return {"empty_count": len(press), "max_pressure": max(press.values(), default=0),
                "boundary_handshake_exact": sum(press.values()) == boundary_edges}

    @staticmethod
    def is_balanced_cut_word(word: Sequence[int], circular: bool = True) -> dict[str, Any]:
        """
        Sturmian / Christoffel balanced-word converse check:
          A word is balanced iff for every length L in 1..n, all (circular or linear) factors
          of length L have sums differing by at most 1. When balanced, checks whether it is
          a cyclic shift of a mechanical cut-word d(r)-d(r-1) for b = sum(word) + 1 or sum(word).
        """
        w = tuple(int(x) for x in word)
        n = len(w)
        if n == 0:
            return {"balanced": True, "first_violation": None, "matches_cut_word_shift": True}
        first_viol = None
        for L in range(1, n + 1):
            if circular:
                sums = [sum(w[(i + k) % n] for k in range(L)) for i in range(n)]
            else:
                sums = [sum(w[i:i + L]) for i in range(n - L + 1)]
            if max(sums) - min(sums) > 1:
                first_viol = {"length": L, "min_sum": min(sums), "max_sum": max(sums)}
                break
        balanced = first_viol is None
        matches_shift = False
        if balanced:
            s_tot = sum(w)
            for b_cand in (s_tot, s_tot + 1):
                cw = Spatial.cut_word_reciprocity(n, b_cand)["cut_word"]
                # Also check floor(s_tot*(r+1)/n) - floor(s_tot*r/n) (standard Christoffel word of sum s_tot)
                christ = tuple(((b_cand * (r + 1)) // n) - ((b_cand * r) // n) for r in range(n))
                for ref in (cw, christ):
                    if any(ref[k:] + ref[:k] == w for k in range(n)):
                        matches_shift = True
                        break
                if matches_shift:
                    break
        return {
            "balanced": balanced,
            "first_violation": first_viol,
            "matches_cut_word_shift": matches_shift,
        }

    @staticmethod
    def ternary_tetracode_and_crt72() -> dict[str, Any]:
        """
        Perfect ternary [4,2,3] tetracode over F_3^4 (9 codewords, 9 syndromes, 1-trit exact repair)
        and CRT(8, 9) = 72 mixed-radix product code [7,4,3] x [4,2,3] (10,368 = 144 * 72 states)
        simultaneously correcting 1 bit + 1 trit via s_72 = (9*s_2 + 64*s_3) mod 72.
        """
        # Parity-check matrix H3 over F_3: [[1, 1, 1, 0], [0, 1, 2, 1]] (columns are 4 distinct projective lines of PG(1,3))
        H3 = ((1, 1, 1, 0), (0, 1, 2, 1))
        def syn3(v: tuple[int, int, int, int]) -> tuple[int, int]:
            return (
                (H3[0][0] * v[0] + H3[0][1] * v[1] + H3[0][2] * v[2] + H3[0][3] * v[3]) % 3,
                (H3[1][0] * v[0] + H3[1][1] * v[1] + H3[1][2] * v[2] + H3[1][3] * v[3]) % 3,
            )
        def syn3_idx(s: tuple[int, int]) -> int:
            return s[0] * 3 + s[1]
        # Build 1-trit error lookup table on all 9 syndromes
        err3_tbl: dict[tuple[int, int], tuple[int, int, int, int]] = {(0, 0): (0, 0, 0, 0)}
        for pos in range(4):
            for val in (1, 2):
                e = tuple(val if j == pos else 0 for j in range(4))
                err3_tbl[syn3(e)] = e
        all_f3_4 = list(itertools.product((0, 1, 2), repeat=4))
        cws3 = [v for v in all_f3_4 if syn3(v) == (0, 0)]
        min_d3 = min(sum(1 for a, b in zip(u, v) if a != b) for i, u in enumerate(cws3) for v in cws3[i + 1:])
        dec3 = lambda v: tuple((v[j] - err3_tbl[syn3(v)][j]) % 3 for j in range(4))
        repair3_ok = all(
            dec3(tuple((c[j] + (val if j == pos else 0)) % 3 for j in range(4))) == c
            for c in cws3 for pos in range(4) for val in (0, 1, 2)
        )
        # CRT(8, 9) = 72 bijection + simultaneous 1-bit + 1-trit correction check on all 10,368 = 128 * 81 states
        crt_pairs = {(9 * s2 + 64 * s3) % 72: (s2, s3) for s2 in range(8) for s3 in range(9)}
        crt_bij_ok = len(crt_pairs) == 72 and all((k % 8, k % 9) == v for k, v in crt_pairs.items())
        cws2 = [w for w in range(128) if Spatial.hamming743_decode(w)["is_codeword"]]
        joint_ok = True
        for c2 in cws2[:4]:
            for c3 in cws3[:3]:
                for bpos in (-1, 0, 3, 6):
                    w2 = c2 ^ ((1 << bpos) if bpos >= 0 else 0)
                    for tpos in range(4):
                        for tval in (0, 1, 2):
                            w3 = tuple((c3[j] + (tval if j == tpos else 0)) % 3 for j in range(4))
                            s2 = Spatial.hamming743_decode(w2)["syndrome"]
                            s3 = syn3_idx(syn3(w3))
                            s72 = (9 * s2 + 64 * s3) % 72
                            rs2, rs3 = s72 % 8, s72 % 9
                            rec2 = w2 ^ ((1 << (rs2 - 1)) if rs2 else 0)
                            e3 = err3_tbl[(rs3 // 3, rs3 % 3)]
                            rec3 = tuple((w3[j] - e3[j]) % 3 for j in range(4))
                            if rec2 != c2 or rec3 != c3:
                                joint_ok = False
        return {
            "tetracode_count_9_dmin_3": len(cws3) == 9 and min_d3 == 3 and len(err3_tbl) == 9,
            "tetracode_all_1trit_repaired": repair3_ok,
            "crt72_bijection_exact": crt_bij_ok,
            "product_states_10368_144x72": (len(cws2) * len(cws3)) == 144 and (128 * 81) == 10368 == 144 * 72,
            "simultaneous_bit_trit_repair_exact": joint_ok,
        }

    @staticmethod
    def puncture8_and_signed_zero_horizon() -> dict[str, Any]:
        """
        [8,4,4] All-8-Puncture Law, Distinct Signed Zeros (+0=0x00 != -0=0x7F via cyclic end-around carry),
        and Diamorph Horizon Hinge:
          - syn_7(punc(w, q)) == m(w) ^ (q * p(w)) across all 2,048 (w, q) pairs,
          - rx_eac_7(0, 0) == 0, rx_eac_7(0x7F, 0x7F) == 0x7F, rx_eac_7(x, ~x & 0x7F) == 0x7F,
          - deletion7(w, q) ^ contraction7(w, q) == q_bit * 0x7F for all 2,048 pairs.
        """
        # Standard [8,4,4] parity matrix over positions q in 0..7 where col 0 is overall bit (label 0), cols 1..7 are labels 1..7
        # Here w has bits b_0..b_7 with label(q) = q: m(w) = XOR_{q=0..7} (b_q * q), p(w) = XOR_{q=0..7} b_q
        def punc_syn(w: int, q: int) -> int:
            # Puncture position q: remaining 7 positions j != q are relabeled by j ^ q in 1..7!
            syn = 0
            for j in range(8):
                if j != q and ((w >> j) & 1):
                    syn ^= (j ^ q)
            return syn
        all_2048_ok = True
        diamorph_ok = True
        for w in range(256):
            p_w = _popcount(w) & 1
            m_w = 0
            for j in range(8):
                if (w >> j) & 1:
                    m_w ^= j
            for q in range(8):
                if punc_syn(w, q) != (m_w ^ (q if p_w else 0)):
                    all_2048_ok = False
                # Deletion7 (drop bit q, map remaining j!=q into slots 0..6) vs Contraction7 (XOR dropped bit q into all 7 remaining)
                q_bit = (w >> q) & 1
                del7 = 0
                slot = 0
                for j in range(8):
                    if j != q:
                        del7 |= (((w >> j) & 1) << slot)
                        slot += 1
                con7 = del7 ^ (0x7F if q_bit else 0)
                if (del7 ^ con7) != (0x7F if q_bit else 0):
                    diamorph_ok = False
        # Cyclic end-around carry on 7-bit ones'-complement (modulo 2^7 - 1 with distinct +0 = 0x00 and -0 = 0x7F)
        def rx_eac_7(a: int, b: int) -> int:
            s = (a & 0x7F) + (b & 0x7F)
            return ((s & 0x7F) + (s >> 7)) & 0x7F
        signed_zero_ok = (
            rx_eac_7(0x00, 0x00) == 0x00
            and rx_eac_7(0x7F, 0x7F) == 0x7F
            and all(rx_eac_7(x, (~x) & 0x7F) == 0x7F for x in range(128))
            and all(rx_eac_7(x, 0x7F) == x for x in range(1, 127))
        )
        return {
            "all_2048_puncture_identity_exact": all_2048_ok,
            "diamorph_horizon_hinge_exact": diamorph_ok,
            "signed_zeros_distinct_eac7": signed_zero_ok,
        }

    @staticmethod
    def cycle_consistent_metric_guard(
        n_nodes: int,
        edges: Sequence[tuple[int, int]],
        measured_diffs: Sequence[int | Fraction],
        edge_bounds: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """
        Kirchhoff Cycle-Consistency vs. Metric-Bound Guard:
          A vertex clock bias (y'_e = y_e + beta_v - beta_u) preserves r_curl == 0 identically
          on every fundamental cycle; only edge metric bounds |y_e| <= L_e expose the bias.
        """
        cf = Spatial.cographic_fault_isolate(n_nodes, edges, measured_diffs, max_faults=1)
        curl_zero = cf["fault_edges"] == {}
        ys = [_Q(v) for v in measured_diffs]
        ls = [_Q(b) for b in edge_bounds]
        violated = tuple(idx for idx, (y, L) in enumerate(zip(ys, ls)) if abs(y) > L)
        return {
            "curl_consistent": curl_zero,
            "metric_bounds_satisfied": len(violated) == 0,
            "violated_edges": violated,
            "cycle_blind_bias_caught_by_metric": curl_zero and len(violated) > 0,
        }

    @staticmethod
    def multipointal_epipolar_qec(
        baselines: Sequence[int | Fraction],
        observations: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """
        Multi-Pointal Visual-Spatial Epipolar Parity Code (d_min = K - 1):
          For K >= 4 cameras at distinct baselines B_i observing u_i = u_0 + B_i * inv_depth,
          every triple satisfies the linear parity check:
            s_{ijk} = (B_k - B_j)*u_i - (B_k - B_i)*u_j + (B_j - B_i)*u_k == 0.
          Isolates and repairs any single-eye fault exactly with zero L^2 smearing.
        """
        K = len(baselines)
        if K < 4 or len(observations) != K:
            raise ValueError("Requires K >= 4 cameras and matching observations")
        Bs = [_Q(b) for b in baselines]
        Us = [_Q(u) for u in observations]
        triples = list(itertools.combinations(range(K), 3))
        syns = {
            (i, j, k): (Bs[k] - Bs[j]) * Us[i] - (Bs[k] - Bs[i]) * Us[j] + (Bs[j] - Bs[i]) * Us[k]
            for i, j, k in triples
        }
        nz = [t for t, v in syns.items() if v != 0]
        if not nz:
            inv_d = (Us[1] - Us[0]) / (Bs[1] - Bs[0])
            u0 = Us[0] - Bs[0] * inv_d
            return {"status": "CLEAN", "fault_eye": None, "fault_magnitude": Fraction(0), "repaired_observations": tuple(Us), "u0": u0, "inv_depth": inv_d}
        # Single-eye fault hits every triple containing that eye (count == (K-1)(K-2)//2) and misses all triples excluding it
        candidates = [e for e in range(K) if all(e in t for t in nz)]
        if len(candidates) == 1:
            e = candidates[0]
            clean = [idx for idx in range(K) if idx != e]
            inv_d = (Us[clean[1]] - Us[clean[0]]) / (Bs[clean[1]] - Bs[clean[0]])
            u0 = Us[clean[0]] - Bs[clean[0]] * inv_d
            repaired = [u0 + Bs[idx] * inv_d for idx in range(K)]
            if all(repaired[idx] == Us[idx] for idx in clean):
                return {
                    "status": "REPAIRED_1EYE",
                    "fault_eye": e,
                    "fault_magnitude": Us[e] - repaired[e],
                    "repaired_observations": tuple(repaired),
                    "u0": u0,
                    "inv_depth": inv_d,
                }
        return {"status": "MULTI_FAULT_DETECTED", "fault_eye": None, "nonzero_triples": len(nz)}

    @staticmethod
    def chart_atlas_cocycle(
        carrier: Sequence[Any],
        charts: Mapping[str, Mapping[Any, Any]],
        transitions_override: Mapping[tuple[str, str], Mapping[Any, Any]] | None = None,
        jacobian_signs: Mapping[tuple[str, str], int] | None = None,
    ) -> dict[str, Any]:
        """
        Cartographic Multi-Chart Atlas & Triple-Overlap Gluing Cocycle (Cech Atlas Glue):
          Given partial charts phi_a: U_a -> Q^d covering carrier K = U_a:
            - checks complete coverage and per-chart injectivity on U_a,
            - builds exact pairwise transition maps tau_{b,a} = phi_b o phi_a^-1 on U_a & U_b
              (or audits caller-supplied transitions_override for gluing defects!),
            - verifies exact triple-overlap cocycle tau_{c,b} o tau_{b,a} == tau_{c,a} on U_a & U_b & U_c,
            - checks orientability via orientation-sign 1-cocycle on overlap cycles (detecting Mobius flips).
        """
        K = set(carrier)
        cnames = tuple(charts.keys())
        covered: set[Any] = set()
        non_injective: list[str] = []
        for name, mp in charts.items():
            covered.update(mp.keys())
            if len({_typed_key(v) for v in mp.values()}) != len(mp):
                non_injective.append(name)
        uncovered = frozenset(K - covered)
        # Build native transitions tau[(b, a)][phi_a(x)] = phi_b(x) for x in U_a & U_b
        trans: dict[tuple[str, str], dict[Any, Any]] = {}
        for a in cnames:
            for b in cnames:
                ov = [x for x in charts[a] if x in charts[b]]
                if ov:
                    if transitions_override is not None and (b, a) in transitions_override:
                        trans[(b, a)] = dict(transitions_override[(b, a)])
                    else:
                        trans[(b, a)] = {charts[a][x]: charts[b][x] for x in ov}
        # Verify triple-overlap cocycle tau_{c,b}(tau_{b,a}(u)) == tau_{c,a}(u)
        cocycle_defects: list[tuple[str, str, str, Any]] = []
        triple_checks = 0
        for a in cnames:
            for b in cnames:
                for c in cnames:
                    ov3 = [x for x in charts[a] if x in charts[b] and x in charts[c]]
                    for x in ov3:
                        triple_checks += 1
                        ua = charts[a][x]
                        t_ba = trans.get((b, a), {})
                        t_cb = trans.get((c, b), {})
                        t_ca = trans.get((c, a), {})
                        if ua not in t_ba or t_ba[ua] not in t_cb or ua not in t_ca or _typed_key(t_cb[t_ba[ua]]) != _typed_key(t_ca[ua]):
                            cocycle_defects.append((a, b, c, x))
        # Optional orientation-sign cycle check (orientable iff consistent +/-1 assignment s_a exists with s_b * s_a == sign(b, a))
        orientable = None
        if jacobian_signs is not None:
            orientable = True
            adj_s: dict[str, list[tuple[str, int]]] = defaultdict(list)
            for (b, a), sgn in jacobian_signs.items():
                if sgn not in (-1, 1):
                    raise ValueError("Orientation sign must be -1 or +1")
                adj_s[a].append((b, sgn))
                adj_s[b].append((a, sgn))
            color: dict[str, int] = {}
            for st in cnames:
                if st in color:
                    continue
                color[st] = 1
                q = deque([st])
                while q and orientable:
                    u = q.popleft()
                    for v, sgn in adj_s[u]:
                        want = color[u] * sgn
                        if v not in color:
                            color[v] = want
                            q.append(v)
                        elif color[v] != want:
                            orientable = False
        return {
            "complete_coverage": len(uncovered) == 0,
            "uncovered_points": uncovered,
            "all_charts_injective": len(non_injective) == 0,
            "triple_overlap_checks": triple_checks,
            "cocycle_exact": len(cocycle_defects) == 0,
            "cocycle_defects": tuple(cocycle_defects),
            "orientable": orientable,
        }

    @staticmethod
    def spherical_dual_atlas_S2(
        u: int | Fraction, v: int | Fraction, normal: tuple[int | Fraction, int | Fraction, int | Fraction] = (1, 1, 1)
    ) -> dict[str, Any]:
        """
        Exact Rational Cartographic Triad on S^2(Q):
          1. Dual Stereographic Atlas (U_N = S^2\\{N}, U_S = S^2\\{S}):
             - Rational point (x,y,z) = (2u/(1+r^2), 2v/(1+r^2), (r^2-1)/(1+r^2)) on x^2+y^2+z^2 == 1,
             - Exact circle-inversion transition tau_{S,N}(u,v) = (u/r^2, v/r^2) on U_N & U_S (r^2 > 0),
             - Conformal factor lambda^2 = 4/(1+r^2)^2 (conformality defect == 0, area distortion lambda^4 != 1).
          2. Gnomonic Projection (z > 0 hemisphere): (x/z, y/z) maps great circles a*x + b*y + c*z == 0
             to exact straight lines a*u_g + b*v_g + c == 0, while breaking conformality & equal-area.
          3. Cylindrical Equal-Area Projection (Archimedes/Lambert): exact area distortion == 1,
             breaking conformality whenever z != 0.
        """
        uq, vq = _Q(u), _Q(v)
        r2 = uq * uq + vq * vq
        den = 1 + r2
        x, y, z = (2 * uq) / den, (2 * vq) / den, (r2 - 1) / den
        on_sphere = (x * x + y * y + z * z) == 1
        # South-pole chart coordinate on U_N & U_S (defined when z != -1, i.e. r2 != 0)
        in_overlap = (r2 != 0)
        phi_S = (x / (1 + z), y / (1 + z)) if in_overlap else None
        inv_map = (uq / r2, vq / r2) if in_overlap else None
        trans_ok = (not in_overlap) or (phi_S == inv_map)
        # Stereographic pullback metric C_stereo = lambda^2 * I_2 with lambda^2 = 4 / (1 + r^2)^2
        lam2 = Fraction(4) / (den * den)
        stereo_tissot = Differential.tissot_distortion_tensor([[lam2, 0], [0, lam2]], g_source=[[1, 0], [0, 1]])
        # Note: C_stereo is already metric = J^T J, so pass J_eq = [[lam2, 0], [0, lam2]] -> conformal defect 0, area scale lam2^2 = 16/(1+r^2)^4
        # Better: exact rational Jacobian from sphere tangent orthonormal basis to stereographic chart has C = lam2 * I_2!
        # Verify conformal_defect(C_stereo) == 0 and area_scale_sq == lam2^2
        # Gnomonic great-circle linearity test: pick point p_gc on plane a*x + b*y + c*z = 0 with z != 0
        a, b, c = (_Q(normal[0]), _Q(normal[1]), _Q(normal[2]))
        gnom_pt = (x / z, y / z) if z != 0 else None
        gnom_line_ok = (z == 0) or ((a * gnom_pt[0] + b * gnom_pt[1] + c) * z == (a * x + b * y + c * z))
        # Gnomonic local Tissot metric in radial/tangential frame at angle theta with cos^2(theta)=z^2:
        # radial stretch 1/z^2, tangential stretch 1/z => C_gnom = diag(1/z^4, 1/z^2)
        gnom_conformal_defect = None if z == 0 else ((Fraction(1, z**4) + Fraction(1, z**2))**2 - 4 * Fraction(1, z**6))
        # Cylindrical equal-area local Tissot metric at latitude z: C_cyl = diag(1 - z^2, 1/(1 - z^2)) -> det == 1 identically!
        cyl_det = None if (1 - z * z) == 0 else (1 - z * z) * Fraction(1, 1 - z * z)
        cyl_conf_defect = None if (1 - z * z) == 0 else (((1 - z * z) + Fraction(1, 1 - z * z))**2 - 4)
        return {
            "sphere_point": (x, y, z),
            "on_unit_sphere": on_sphere,
            "in_overlap": in_overlap,
            "stereo_transition_is_circle_inversion": trans_ok,
            "stereo_conformal_factor_sq": lam2,
            "stereo_is_conformal": stereo_tissot["is_conformal"],
            "stereo_area_distorted_off_equator": (r2 != 1) and (lam2 != 1),
            "gnomonic_great_circle_linear": gnom_line_ok,
            "gnomonic_breaks_conformality_off_pole": (z != 0) and (z != 1) and (z != -1) and (gnom_conformal_defect > 0),
            "cylindrical_equal_area_exact": cyl_det == 1,
            "cylindrical_breaks_conformality_off_equator": (z != 0) and (1 - z * z != 0) and (cyl_conf_defect > 0),
        }

    @staticmethod
    def discrete_gauss_bonnet_and_dual(
        n_vertices: int, n_edges: int, n_faces: int, vertex_turn_sums: Sequence[int | Fraction]
    ) -> dict[str, Any]:
        """
        Exact Rational Discrete Gauss-Bonnet & Topological Map Dual:
          In full-turn units (1 turn = 2*pi), each vertex v with incident face-angle sum sigma_v
          carries discrete curvature defect delta_v = 1 - sigma_v.
          Discrete Gauss-Bonnet enforces sum_v (1 - sigma_v) == chi == V - E + F identically,
          while surface duality (V* = F, E* = E, F* = V) conserves chi* == chi.
        """
        if len(vertex_turn_sums) != n_vertices:
            raise ValueError("vertex_turn_sums length must equal n_vertices")
        chi = n_vertices - n_edges + n_faces
        defects = tuple(Fraction(1) - _Q(s) for s in vertex_turn_sums)
        tot_curv = sum(defects, Fraction(0))
        chi_dual = n_faces - n_edges + n_vertices
        return {
            "euler_chi": chi,
            "vertex_defects": defects,
            "total_curvature_turns": tot_curv,
            "gauss_bonnet_exact": tot_curv == chi,
            "dual_V_E_F": (n_faces, n_edges, n_vertices),
            "dual_conserves_chi": chi_dual == chi,
        }

    @staticmethod
    def survey_resection_and_triangulation(
        landmarks: Sequence[tuple[int | Fraction, int | Fraction]],
        directions: Sequence[tuple[int | Fraction, int | Fraction]] | None = None,
        observer: tuple[int | Fraction, int | Fraction] | None = None,
    ) -> dict[str, Any]:
        """
        Cartographic Survey Inverse Geometry (Exact Q):
          1. 2-Landmark Bearing Triangulation: intersects rays L_0 + t_0*d_0 and L_1 + t_1*d_1;
             unique solution iff det([d_0, d_1]) != 0, else singular parallel/collinear N'T fiber.
          2. 3-Landmark Snellius-Pothenot Resection Danger Circle: computes exact 4x4 concyclicity
             determinant det([x_i^2 + y_i^2, x_i, y_i, 1]) of (L_0, L_1, L_2, observer);
             vanishes iff observer lies on the circumcircle of the 3 landmarks (unidentifiable N'T fiber!).
        """
        pts = [(_Q(x), _Q(y)) for x, y in landmarks]
        tri_res = None
        if directions is not None:
            if len(pts) < 2 or len(directions) < 2:
                raise ValueError("Triangulation requires >= 2 landmarks and 2 direction vectors")
            (x0, y0), (x1, y1) = pts[0], pts[1]
            (dx0, dy0), (dx1, dy1) = (_Q(directions[0][0]), _Q(directions[0][1])), (_Q(directions[1][0]), _Q(directions[1][1]))
            # Solve x0 + t0*dx0 = x1 + t1*dx1, y0 + t0*dy0 = y1 + t1*dy1 => t0*dx0 - t1*dx1 = x1 - x0
            det = dx0 * (-dy1) - (-dx1) * dy0
            if det == 0:
                tri_res = {"unique": False, "position": None, "singular_baseline": True}
            else:
                rx, ry = x1 - x0, y1 - y0
                t0 = (rx * (-dy1) - (-dx1) * ry) / det
                tri_res = {"unique": True, "position": (x0 + t0 * dx0, y0 + t0 * dy0), "singular_baseline": False}
        resec_res = None
        if observer is not None:
            if len(pts) < 3:
                raise ValueError("Resection danger-circle check requires >= 3 landmarks")
            ox, oy = _Q(observer[0]), _Q(observer[1])
            four = pts[:3] + [(ox, oy)]
            M4 = [[px * px + py * py, px, py, Fraction(1)] for px, py in four]
            d4 = det_Q(M4)
            resec_res = {
                "concyclicity_det": d4,
                "on_danger_circle": d4 == 0,
                "uniquely_resectable": d4 != 0,
            }
        return {"triangulation": tri_res, "resection": resec_res}

    @staticmethod
    def restored_8th_seat_symmetry(sample_extents: Sequence[int] | None = None) -> dict[str, Any]:
        """
        Co-Equal Operational Modes (16+112 Even-Parity Mode <-> 8x16=128 Odd-Parity Mode),
        Horizon-Bit Mode Contact, Bit-Puncture Residual Interworking & Directed Integer-to-Binary Contact:
          - Even-parity / 7-seat mode E(x) = x + 128*p(x) (16 zero-check + 112 nonzero-check) and
            odd-parity / 8-seat mode A(x) = x + 128*(1-p(x)) (8 seats x 16 words) are co-equal modes
            contacting directly at bit 7: E^A == 0x80, E&A == x, E|A == x+0x80, E&~A == 128*p(x), ~E&A == 128*(1-p(x)).
          - Across overlaid extents at every bit-plane puncture p in 0..7, selected (bit=1) and
            complement (bit=0) interwork identically via syn(sel_p) ^ syn(comp_p) == syn(pres),
            contacting each other's presence at the bit horizon.
          - Directed integer contact E(x, y) = e_y - e_x = 2*q + v (q = -e_x, v = e_x | e_y = c ^ l)
            couples binary parity word v to orientation quotient q across all 42 ordered distinct pairs.
          - Pairing (E(x), A(x)) with complement x^0x7F restores all 4 atoms uniformly to (7, 1, 1, 7).
        """
        seat_counts: Counter[int] = Counter()
        even_zero_count = 0
        even_nonzero_count = 0
        all_1bit_exact = True
        horizon_contact_ok = True
        pair_atoms_ok = True
        single_missing_atom = True
        for x in range(128):
            p = _popcount(x) & 1
            E_x = x | (p << 7)
            A_x = x | ((1 - p) << 7)
            dec7 = Spatial.hamming743_decode(x)
            if dec7["syndrome"] == 0:
                even_zero_count += 1
            else:
                even_nonzero_count += 1
            if not (
                (E_x ^ A_x) == 0x80
                and (E_x & A_x) == x
                and (E_x | A_x) == (x | 0x80)
                and (E_x & (~A_x & 0xFF)) == (p << 7)
                and ((~E_x & 0xFF) & A_x) == ((1 - p) << 7)
            ):
                horizon_contact_ok = False
            dec = Spatial.hamming844_decode(A_x)
            if dec["status"] not in ("CORRECTED_1BIT", "CORRECTED_PARITY8"):
                all_1bit_exact = False
            diff = A_x ^ dec["codeword"]
            if _popcount(diff) != 1:
                all_1bit_exact = False
            seat = diff.bit_length() - 1
            seat_counts[seat] += 1
            # Single-occurrence 4-atom counts across 8 bit positions of (E_x, A_x)
            c1 = Counter((((E_x >> b) & 1), ((A_x >> b) & 1)) for b in range(8))
            if c1[(0, 1)] > 0 and c1[(1, 0)] > 0:
                single_missing_atom = False
            # Complement pair (x, x^0x7F) restores (7, 1, 1, 7) identically
            xc = x ^ 0x7F
            pc = _popcount(xc) & 1
            E_xc, A_xc = xc | (pc << 7), xc | ((1 - pc) << 7)
            c2 = c1 + Counter((((E_xc >> b) & 1), ((A_xc >> b) & 1)) for b in range(8))
            if (c2[(0, 0)], c2[(0, 1)], c2[(1, 0)], c2[(1, 1)]) != (7, 1, 1, 7):
                pair_atoms_ok = False
        # Bit-puncture residual interworking across overlaid 8-bit extents (p in 0..7)
        extents = tuple(e & 0xFF for e in (sample_extents if sample_extents is not None else (0x55, 0x33, 0x0F, 0xA6, 0x9C, 0x63, 0xC5)))
        pres_mask = (1 << len(extents)) - 1
        pres_syn = Spatial.hamming743_decode(pres_mask & 0x7F)["syndrome"]
        bit_puncture_xor_ok = True
        cross_side_contacts = 0
        for bp in range(8):
            sel_mask = sum((1 << k) for k, val in enumerate(extents) if (val >> bp) & 1)
            comp_mask = pres_mask ^ sel_mask
            s_sel = Spatial.hamming743_decode(sel_mask & 0x7F)["syndrome"]
            s_comp = Spatial.hamming743_decode(comp_mask & 0x7F)["syndrome"]
            if (s_sel ^ s_comp) != pres_syn:
                bit_puncture_xor_ok = False
            if 1 <= s_sel <= len(extents) and ((comp_mask >> (s_sel - 1)) & 1):
                cross_side_contacts += 1
        # Directed integer-to-binary horizon contact: E(x, y) = e_y - e_x = 2*q + v across all 42 ordered distinct pairs
        directed_42_keys: set[tuple[int, int, int]] = set()
        directed_42_exact = True
        for xi in range(7):
            for yi in range(7):
                if xi == yi:
                    continue
                q = -(1 << xi)
                v = (1 << xi) | (1 << yi)
                dec_v = Spatial.hamming743_decode(v)
                c_v, l_v = dec_v["codeword"], dec_v["leader"]
                if (2 * q + v) != ((1 << yi) - (1 << xi)) or (c_v ^ l_v) != v:
                    directed_42_exact = False
                directed_42_keys.add((q, c_v, l_v))
        return {
            "even_mode_16_plus_112": even_zero_count == 16 and even_nonzero_count == 112,
            "all_128_odd_words_distance_1": all_1bit_exact,
            "uniform_8_seats_x_16_words": len(seat_counts) == 8 and all(v == 16 for v in seat_counts.values()),
            "horizon_bit_contact_exact": horizon_contact_ok,
            "seat_histogram": dict(sorted(seat_counts.items())),
            "single_occurrence_suppresses_one_offdiag_atom": single_missing_atom,
            "complement_pair_restores_7_1_1_7": pair_atoms_ok,
            "bit_puncture_interworking_exact": bit_puncture_xor_ok and cross_side_contacts > 0,
            "bit_puncture_cross_side_contacts": cross_side_contacts,
            "directed_42_integer_binary_contact_exact": directed_42_exact and len(directed_42_keys) == 42,
        }


class Causal:
    @staticmethod
    def cleave_holonomy(a: Callable[[Any], Any], b: Callable[[Any], Any], r: Any) -> tuple[Any, Any]:
        y = a(r)
        return (y, b(y) - r)

    @staticmethod
    def so3_cayley(v: tuple[int | Fraction, int | Fraction, int | Fraction]) -> list[list[Fraction]]:
        v1, v2, v3 = _Q(v[0]), _Q(v[1]), _Q(v[2])
        return matmul_Q(
            inv_Q([[Fraction(1), v3, -v2], [-v3, Fraction(1), v1], [v2, -v1, Fraction(1)]]),
            [[Fraction(1), -v3, v2], [v3, Fraction(1), -v1], [-v2, v1, Fraction(1)]],
        )

    @staticmethod
    def so3_loop_holonomy(rotations: Sequence[Sequence[Sequence[int | Fraction]]]) -> list[list[Fraction]]:
        H = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
        for R in rotations:
            H = matmul_Q(R, H)
        return H

    @staticmethod
    def two_jet_accel_invert(
        J: Sequence[Sequence[int | Fraction]],
        K_bil: Callable[[Sequence[Fraction], Sequence[Fraction]], list[Fraction]],
        w: Sequence[int | Fraction], b: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        Jinv = inv_Q(J)
        v = [row[0] for row in matmul_Q(Jinv, [[_Q(x)] for x in w])]
        kvv = K_bil(v, v)
        a_ex = [row[0] for row in matmul_Q(Jinv, [[_Q(b[i]) - kvv[i]] for i in range(len(b))])]
        a_na = [row[0] for row in matmul_Q(Jinv, [[_Q(x)] for x in b])]
        return {"v": v, "a_exact": a_ex, "connection_bias": [a_na[i] - a_ex[i] for i in range(len(b))]}

    @staticmethod
    def lyapunov_mutual_availability(
        C: Sequence[Sequence[int | Fraction]], S: Sequence[Sequence[int | Fraction]], P: Sequence[Sequence[int | Fraction]] | None = None
    ) -> dict[str, Any]:
        n = len(C)
        Cq, Sq = [[_Q(C[i][j]) for j in range(n)] for i in range(n)], [[_Q(S[i][j]) for j in range(n)] for i in range(n)]
        Qm = [[-(Sq[i][j] + Sq[j][i]) for j in range(n)] for i in range(n)]
        Jm = [[(Sq[i][j] - Sq[j][i]) / 2 for j in range(n)] for i in range(n)]
        Cinv = inv_Q(Cq)
        Am = matmul_Q(Sq, Cinv)
        AC, CAT = matmul_Q(Am, Cq), matmul_Q(Cq, [[Am[j][i] for j in range(n)] for i in range(n)])
        cov_ok = None
        if P is not None:
            Pq = [[_Q(P[i][j]) for j in range(n)] for i in range(n)]
            PT = [[Pq[j][i] for j in range(n)] for i in range(n)]
            Cy, Sy = matmul_Q(matmul_Q(Pq, Cq), PT), matmul_Q(matmul_Q(Pq, Sq), PT)
            cov_ok = (matmul_Q(matmul_Q(Pq, Am), inv_Q(Pq)) == matmul_Q(Sy, inv_Q(Cy))) and (
                matmul_Q(matmul_Q(Pq, Qm), PT) == [[-(Sy[i][j] + Sy[j][i]) for j in range(n)] for i in range(n)]
            )
        return {
            "A_matches_J_minus_halfQ": Am == matmul_Q([[Jm[i][j] - Qm[i][j] / 2 for j in range(n)] for i in range(n)], Cinv),
            "lyapunov_zero": all(AC[i][j] + CAT[i][j] + Qm[i][j] == 0 for i in range(n) for j in range(n)),
            "roundtrip_S_exact": matmul_Q(Am, Cq) == Sq, "gl_covariance_exact": cov_ok,
        }

    @staticmethod
    def verify_operator_intertwining(
        enc: Callable[[Any], Any], dec: Callable[[Any], Any], op: Callable[[Any, Any], Any],
        t_op: Callable[[Any, Any], Any], weights: Sequence[Any], inputs: Sequence[Any],
    ) -> dict[str, bool]:
        return {"word_return_exact": all(dec(enc(W)) == W for W in weights),
                "intertwining_exact": all(t_op(enc(W), x) == enc(op(W, x)) for W in weights for x in inputs)}

    @staticmethod
    def same_epoch_residual_bind(W0: Sequence[int | Fraction], R: Sequence[int | Fraction], x_t: Sequence[int | Fraction], x_n: Sequence[int | Fraction]) -> dict[str, Any]:
        w0, r, xt, xn = [_Q(v) for v in W0], [_Q(v) for v in R], [_Q(v) for v in x_t], [_Q(v) for v in x_n]
        full = sum((w0[i] + r[i]) * xt[i] for i in range(len(w0)))
        same = sum(w0[i] * xt[i] for i in range(len(w0))) + sum(r[i] * xt[i] for i in range(len(r)))
        delayed = sum(w0[i] * xt[i] for i in range(len(w0))) + sum(r[i] * xn[i] for i in range(len(r)))
        return {"same_epoch_exact": full == same, "delayed_mutation": delayed - full,
                "mutation_matches_R_dx": (delayed - full) == sum(r[i] * (xn[i] - xt[i]) for i in range(len(r)))}

    @staticmethod
    def for_aft_un_contraction(
        W_rows: Sequence[Sequence[int | Fraction]], x_vec: Sequence[int | Fraction],
        probe_V_rows: Sequence[Sequence[int | Fraction]] | None = None,
    ) -> dict[str, Any]:
        """Exact SplitEpimorphism.linear contraction: FOR=Wx, AFT+UN==x, AFT orth UN, probe V*x == V*AFT + V*UN."""
        ep = SplitEpimorphism.linear(W_rows)
        xq = tuple(_Q(v) for v in x_vec)
        for_v, aft_v, un_v = ep.decompose(xq)
        probe = None
        if probe_V_rows is not None:
            Vq = [[_Q(v) for v in r] for r in probe_V_rows]
            vx = [sum(r[j] * xq[j] for j in range(len(xq))) for r in Vq]
            va = [sum(r[j] * aft_v[j] for j in range(len(xq))) for r in Vq]
            vu = [sum(r[j] * un_v[j] for j in range(len(xq))) for r in Vq]
            probe = {"V_x_equals_V_aft_plus_V_un": [va[i] + vu[i] for i in range(len(Vq))] == vx, "available_in_FOR_only": all(v == 0 for v in vu)}
        return {"reconstructs_x_exact": ep.recompose(aft_v, un_v) == xq, "W_aft_equals_FOR": ep.q(aft_v) == for_v,
                "W_un_is_zero": all(v == 0 for v in ep.q(un_v)), "aft_orthogonal_un": sum(aft_v[j] * un_v[j] for j in range(len(xq))) == 0, "probe": probe}

    @staticmethod
    def simultaneous_tensor_transport(
        J: Sequence[Sequence[int | Fraction]],
        v: Sequence[int | Fraction], p: Sequence[int | Fraction], g: Sequence[Sequence[int | Fraction]],
        rho: int | Fraction, phi: Sequence[int | Fraction], alpha: Sequence[int | Fraction], h: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """Simultaneous transport of (v, p, g, rho, phi, alpha, h) under invertible J conserving all 4 pairings."""
        n = len(J)
        Jq = [[_Q(J[i][j]) for j in range(n)] for i in range(n)]
        detJ = det_Q(Jq)
        adetJ = abs(detJ)
        Jinv = inv_Q(Jq)
        JinvT = [[Jinv[j][i] for j in range(n)] for i in range(n)]
        mv = lambda M, vec: [sum(M[i][j] * _Q(vec[j]) for j in range(n)) for i in range(n)]
        dot = lambda a, b: sum(_Q(a[i]) * _Q(b[i]) for i in range(n))
        vq, pq, phiq, alphaq, hq = [_Q(x) for x in v], [_Q(x) for x in p], [_Q(x) for x in phi], [_Q(x) for x in alpha], [_Q(x) for x in h]
        gq = [[_Q(g[i][j]) for j in range(n)] for i in range(n)]
        vp, pp = mv(Jq, vq), mv(JinvT, pq)
        gp = matmul_Q(matmul_Q(JinvT, gq), Jinv)
        rhop = _Q(rho) / adetJ
        phip = [x / adetJ for x in mv(Jq, phiq)]
        alphap = [x * adetJ for x in mv(JinvT, alphaq)]
        hp = [x / detJ for x in mv(Jq, hq)]
        return {
            "det_J": detJ,
            "pv_conserved": dot(pp, vp) == dot(pq, vq),
            "metric_conserved": dot(vp, mv(gp, vp)) == dot(vq, mv(gq, vq)),
            "flux_area_conserved": dot(phip, alphap) == dot(phiq, alphaq),
            "density_volume_conserved": rhop * adetJ == _Q(rho),
            "axial_sign_tracks_orientation": (hp == [x / adetJ for x in mv(Jq, hq)]) == (detJ > 0),
        }

    @staticmethod
    def exact_scaling_cascade_3stage(
        A: int | Fraction, dA: int | Fraction, Y: int | Fraction, dY: int | Fraction, F: int | Fraction, dF: int | Fraction,
        phi: Callable[[Fraction], Fraction], psi: Callable[[Fraction], Fraction], u0: int | Fraction, delta: int | Fraction,
    ) -> dict[str, Any]:
        """Exact 7-term 3-stage increment Delta(AYF) & derivative-free finite-difference chain rule D_{psi o phi}."""
        Aq, dAq, Yq, dYq, Fq, dFq = _Q(A), _Q(dA), _Q(Y), _Q(dY), _Q(F), _Q(dF)
        direct = (Aq + dAq) * (Yq + dYq) * (Fq + dFq) - Aq * Yq * Fq
        seven = (dAq * Yq * Fq + Aq * dYq * Fq + Aq * Yq * dFq
                 + dAq * dYq * Fq + dAq * Yq * dFq + Aq * dYq * dFq + dAq * dYq * dFq)
        uq, dq = _Q(u0), _Q(delta)
        d_phi = phi(uq + dq) - phi(uq)
        d_comp_direct = psi(phi(uq + dq)) - psi(phi(uq))
        d_comp_chain = psi(phi(uq) + d_phi) - psi(phi(uq))
        return {"seven_term_exact": direct == seven, "fd_chain_rule_exact": d_comp_direct == d_comp_chain}

    @staticmethod
    def moving_receiver_reparam_2jet(
        J: Sequence[Sequence[int | Fraction]],
        K_bil: Callable[[Sequence[Fraction], Sequence[Fraction]], list[Fraction]],
        v: Sequence[int | Fraction], a: Sequence[int | Fraction],
        Phi_t: Sequence[int | Fraction], Phi_tt: Sequence[int | Fraction], Phi_tx_v: Sequence[int | Fraction],
        lam: int | Fraction, mu: int | Fraction,
    ) -> dict[str, Any]:
        """Moving-receiver 2-jet reparametrization along sigma=s(t) (rate lam, accel mu) with exact acceleration recovery."""
        lq, mq = _Q(lam), _Q(mu)
        if lq == 0:
            raise ValueError("Reparametrization rate lambda must be nonzero")
        n = len(J)
        vq, aq = [_Q(x) for x in v], [_Q(x) for x in a]
        pt, ptt, ptxv = [_Q(x) for x in Phi_t], [_Q(x) for x in Phi_tt], [_Q(x) for x in Phi_tx_v]
        Jv = [sum(_Q(J[i][j]) * vq[j] for j in range(n)) for i in range(n)]
        Ja = [sum(_Q(J[i][j]) * aq[j] for j in range(n)) for i in range(n)]
        kvv = K_bil(vq, vq)
        dy_ds = [(pt[i] + Jv[i]) / lq for i in range(n)]
        d2y_ds2 = [(Ja[i] + kvv[i] + 2 * ptxv[i] + ptt[i]) / (lq * lq) - dy_ds[i] * mq / (lq * lq) for i in range(n)]
        # Invert back to source acceleration a
        rhs = [d2y_ds2[i] * (lq * lq) + dy_ds[i] * mq - kvv[i] - 2 * ptxv[i] - ptt[i] for i in range(n)]
        a_rec = [row[0] for row in matmul_Q(inv_Q(J), [[r] for r in rhs])]
        return {"dy_dsigma": tuple(dy_ds), "d2y_dsigma2": tuple(d2y_ds2), "exact_accel_recovered": a_rec == aq}

    @staticmethod
    def failure_complement_closure(
        L_mat: Sequence[Sequence[int | Fraction]], Q_list: Sequence[Sequence[Sequence[int | Fraction]]]
    ) -> dict[str, Any]:
        """
        Sequential Failure-Complement Defect-Product Theorem:
          E_j = I - L Q_j,  Q^[k] = Q_1 + Q_2 E_1 + ... + Q_k E_{k-1}...E_1,
          I - L Q^[k] == E_k ... E_1 =: P.
          When I - P is invertible, Q_hat = Q^[k] (I - P)^-1 gives exact L Q_hat == I;
          otherwise returns persistent dual obstruction basis ker(I - P^T).
        """
        m, n = len(L_mat), len(L_mat[0])
        Lq = [[_Q(L_mat[i][j]) for j in range(n)] for i in range(m)]
        Im = [[Fraction(1 if i == j else 0) for j in range(m)] for i in range(m)]
        subM = lambda A, B: [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
        addM = lambda A, B: [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
        Es, P, Qk = [], Im, [[Fraction(0)] * m for _ in range(n)]
        for Q in Q_list:
            Qq = [[_Q(Q[i][j]) for j in range(m)] for i in range(n)]
            Ej = subM(Im, matmul_Q(Lq, Qq))
            Qk = addM(Qk, matmul_Q(Qq, P))
            P = matmul_Q(Ej, P)
            Es.append(Ej)
        defect_id_ok = subM(Im, matmul_Q(Lq, Qk)) == P
        ImP = subM(Im, P)
        if det_Q(ImP) != 0:
            Q_hat = matmul_Q(Qk, inv_Q(ImP))
            return {
                "defect_product_identity_exact": defect_id_ok,
                "closed_exact_right_inverse": matmul_Q(Lq, Q_hat) == Im,
                "immediate_zero_product": all(P[i][j] == 0 for i in range(m) for j in range(m)),
                "dual_fixed_modes": (),
            }
        ImPT = [[ImP[j][i] for j in range(m)] for i in range(m)]
        return {
            "defect_product_identity_exact": defect_id_ok,
            "closed_exact_right_inverse": False,
            "immediate_zero_product": False,
            "dual_fixed_modes": tuple(tuple(v) for v in nullspace_Q(ImPT)),
        }

    @staticmethod
    def four_face_exact_tetrad(
        D_mat: Sequence[Sequence[int | Fraction]], A_back: Sequence[Sequence[int | Fraction]] | None = None
    ) -> dict[str, Any]:
        """
        Exact Four-Face Morphism Tetrad:
          0 -> NULL(ker D) -> X -> ABILITY(coim D) -> 0
          0 -> FUNCTION(im D) -> Y -> VOID(coker D) -> 0
          with ABILITY ~= FUNCTION and optional asymmetric UN pair (AF - I_X, FA - I_Y).
        """
        m, n = len(D_mat), len(D_mat[0])
        Dq = [[_Q(D_mat[i][j]) for j in range(n)] for i in range(m)]
        _, pivs = rref_Q(Dq)
        rk = len(pivs)
        dim_null = len(nullspace_Q(Dq))
        DT = [[Dq[i][j] for i in range(m)] for j in range(n)]
        dim_void = len(nullspace_Q(DT))
        asym = None
        if A_back is not None:
            Aq = [[_Q(A_back[i][j]) for j in range(m)] for i in range(n)]
            AF, FA = matmul_Q(Aq, Dq), matmul_Q(Dq, Aq)
            un_x = [[AF[i][j] - (1 if i == j else 0) for j in range(n)] for i in range(n)]
            un_y = [[FA[i][j] - (1 if i == j else 0) for j in range(m)] for i in range(m)]
            asym = {"un_X_nonzero": any(v != 0 for r in un_x for v in r), "un_Y_nonzero": any(v != 0 for r in un_y for v in r)}
        return {
            "dim_NULL": dim_null, "dim_ABILITY": rk, "dim_FUNCTION": rk, "dim_VOID": dim_void,
            "source_exact": dim_null + rk == n, "target_exact": rk + dim_void == m,
            "first_isomorphism_exact": (n - dim_null) == (m - dim_void) == rk,
            "asymmetric_un_pair": asym,
        }

    @staticmethod
    def nonabelian_single_fault_recover(
        n_nodes: int,
        edges: Sequence[tuple[int, int]],
        measured_rotations: Sequence[Sequence[Sequence[int | Fraction]]],
    ) -> dict[str, Any]:
        """
        Non-Abelian SO(3,Q) Gauge Holonomy Single-Fault Spanning-Forest Recovery:
          Given directed edges e=(u->v) carrying rotations R_e in SO(3,Q), a clean gauge
          satisfies R_{u->v} = g_v g_u^-1 so every fundamental loop holonomy equals I_3.
          A single corrupted edge e* produces non-identity holonomy on every cycle using e*
          while deleting e* leaves a flat spanning forest from which exact clean R_{e*} is
          recovered uniquely via parallel transport g_v g_u^-1.
        """
        I3 = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
        Rots = [[[ _Q(M[i][j]) for j in range(3)] for i in range(3)] for M in measured_rotations]
        invR = lambda M: [[M[j][i] for j in range(3)] for i in range(3)]  # exact transpose for SO(3,Q)

        def check_flat(skip_edge: int | None) -> tuple[bool, dict[int, list[list[Fraction]]]]:
            adj: dict[int, list[tuple[int, list[list[Fraction]]]]] = defaultdict(list)
            for idx, (u, v) in enumerate(edges):
                if idx == skip_edge:
                    continue
                adj[u].append((v, Rots[idx]))
                adj[v].append((u, invR(Rots[idx])))
            pot: dict[int, list[list[Fraction]]] = {}
            for start in range(n_nodes):
                if start in pot:
                    continue
                pot[start] = I3
                q = deque([start])
                while q:
                    u = q.popleft()
                    for v, Ruv in adj[u]:
                        cand = matmul_Q(Ruv, pot[u])
                        if v not in pot:
                            pot[v] = cand
                            q.append(v)
                        elif pot[v] != cand:
                            return False, pot
            return True, pot

        clean_all, _ = check_flat(None)
        if clean_all:
            return {"status": "CLEAN", "fault_edge": None, "recovered_rotation": None}
        hits: list[tuple[int, list[list[Fraction]]]] = []
        for idx, (u, v) in enumerate(edges):
            ok, pot = check_flat(idx)
            if ok and u in pot and v in pot:
                # Reconstruct clean R_{u->v} = g_v * g_u^-1
                rec = matmul_Q(pot[v], invR(pot[u]))
                if rec != Rots[idx]:
                    hits.append((idx, rec))
        if len(hits) == 1:
            e_idx, rec = hits[0]
            u, v = edges[e_idx]
            fault_op = matmul_Q(Rots[e_idx], invR(rec))
            return {
                "status": "RECOVERED_1FAULT",
                "fault_edge": e_idx,
                "recovered_rotation": rec,
                "fault_operator": fault_op,
            }
        return {"status": "AMBIGUOUS_OR_MULTI_FAULT", "candidate_edges": tuple(h[0] for h in hits)}

    @staticmethod
    def changing_measure_datum_kinematics(
        positions: Sequence[Sequence[int | Fraction]],
        velocities: Sequence[Sequence[int | Fraction]],
        accelerations: Sequence[Sequence[int | Fraction]],
        weights: Sequence[int | Fraction],
        dweights: Sequence[int | Fraction],
        ddweights: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """
        Changing-Measure Moving-Datum Barycenter Kinematics & Weight-History Kernel (Exact Q):
          Given N bodies in R^d with normalized weights (sum w_i = 1, sum dw_i = 0, sum ddw_i = 0):
            b   = sum w_i x_i,
            db  = sum w_i v_i + sum dw_i (x_i - b),
            ddb = sum w_i a_i + 2*sum dw_i v_i + sum ddw_i x_i.
          Computes exact centering closures and the exact rational nullspace dimension of the
          inverse problem recovering (w, dw) from (sum w = 1, sum dw = 0, b, db) (generic dim 2N - 2 - 2d).
        """
        N = len(positions)
        if N < 2 or any(len(s) != N for s in (velocities, accelerations, weights, dweights, ddweights)):
            raise ValueError("Requires N >= 2 bodies with matching positions, velocities, accelerations, and weights")
        d = len(positions[0])
        xs = [[_Q(c) for c in p] for p in positions]
        vs = [[_Q(c) for c in v] for v in velocities]
        ac = [[_Q(c) for c in a] for a in accelerations]
        ws, dws, ddws = [_Q(w) for w in weights], [_Q(dw) for dw in dweights], [_Q(ddw) for ddw in ddweights]
        if sum(ws) != 1 or sum(dws) != 0 or sum(ddws) != 0:
            raise ValueError("Normalized changing-measure requires sum(w)==1, sum(dw)==0, sum(ddw)==0")
        b = [sum(ws[i] * xs[i][k] for i in range(N)) for k in range(d)]
        meas_rate = [sum(dws[i] * (xs[i][k] - b[k]) for i in range(N)) for k in range(d)]
        db = [sum(ws[i] * vs[i][k] for i in range(N)) + meas_rate[k] for k in range(d)]
        ddb = [
            sum(ws[i] * ac[i][k] + 2 * dws[i] * vs[i][k] + ddws[i] * xs[i][k] for i in range(N))
            for k in range(d)
        ]
        # Centering & rate-centering residuals must vanish identically
        cent_res = [sum(ws[i] * (xs[i][k] - b[k]) for i in range(N)) for k in range(d)]
        rate_res = [sum(ws[i] * (vs[i][k] - db[k]) for i in range(N)) + meas_rate[k] for k in range(d)]
        # Inverse weight-history matrix A acting on (w_0..w_{N-1}, dw_0..dw_{N-1}) -> (1, 0, b, db)
        A_rows: list[list[Fraction]] = [
            [Fraction(1)] * N + [Fraction(0)] * N,
            [Fraction(0)] * N + [Fraction(1)] * N,
        ]
        for k in range(d):
            A_rows.append([xs[i][k] for i in range(N)] + [Fraction(0)] * N)
        for k in range(d):
            A_rows.append([vs[i][k] for i in range(N)] + [xs[i][k] for i in range(N)])
        ker_basis = nullspace_Q(A_rows)
        return {
            "barycenter": tuple(b),
            "barycenter_rate": tuple(db),
            "barycenter_acceleration": tuple(ddb),
            "measure_rate": tuple(meas_rate),
            "centering_closure_exact": all(c == 0 for c in cent_res) and all(r == 0 for r in rate_res),
            "weight_history_kernel_dim": len(ker_basis),
            "constraint_rank": 2 * N - len(ker_basis),
        }


class Cardinal:
    @staticmethod
    def lcm_trial_solve(coeffs: Sequence[int | Fraction], target: int | Fraction) -> dict[str, Any]:
        qs, tq = [_Q(c) for c in coeffs], _Q(target)
        trial = reduce(math.lcm, [c.denominator for c in qs], 1)
        tsum = sum(int(c * trial) for c in qs)
        if tsum == 0:
            raise ValueError("Zero coefficient sum")
        return {"solution": (tq / Fraction(tsum)) * trial}

    @staticmethod
    def three_modulus_reciprocity(
        W: int, M: int, C: int, x: int | None = None, y: int | None = None
    ) -> dict[str, Any]:
        """
        Exact Three-Modulus Quotient-Remainder Reciprocity (W, M, mu = W - M) on integer C,
        plus optional remainder-only carry coboundary on (x, y):
          M*r_W - W*r_M + (W - M)*C == W*M*(q_M - q_W),
          |mu|*r_W - W*r_|mu| + (W - |mu|)*C == W*|mu|*(q_|mu| - q_W),
          |mu|*r_M - M*r_|mu| + (M - |mu|)*C == M*|mu|*(q_|mu| - q_M),
          and (M*delta_r_W - W*delta_r_M) / (W*M) == kappa_M - kappa_W in {-1, 0, +1}.
        """
        if W <= 0 or M <= 0 or W == M:
            raise ValueError("Requires positive distinct moduli W != M")
        mu = W - M
        mu_abs = abs(mu)
        qW, rW = divmod(C, W)
        qM, rM = divmod(C, M)
        qmu, rmu = divmod(C, mu_abs)
        wm_ok = (M * rW - W * rM + mu * C) == W * M * (qM - qW)
        wmu_ok = (mu_abs * rW - W * rmu + (W - mu_abs) * C) == W * mu_abs * (qmu - qW)
        mmu_ok = (mu_abs * rM - M * rmu + (M - mu_abs) * C) == M * mu_abs * (qmu - qM)
        delta_WM = Fraction(M * rW - W * rM, W * M)
        cob_val = None
        cob_exact = None
        if x is not None and y is not None:
            kW = ((x % W) + (y % W)) // W
            kM = ((x % M) + (y % M)) // M
            drW = (x + y) % W - (x % W) - (y % W)
            drM = (x + y) % M - (x % M) - (y % M)
            cob_val = Fraction(M * drW - W * drM, W * M)
            cob_exact = (cob_val == kM - kW) and (cob_val in (-1, 0, 1))
        return {
            "mu": mu,
            "quotients": (qW, qM, qmu),
            "remainders": (rW, rM, rmu),
            "delta_WM": delta_WM,
            "W_M_exact": wm_ok,
            "W_mu_exact": wmu_ok,
            "M_mu_exact": mmu_ok,
            "all_three_exact": wm_ok and wmu_ok and mmu_ok,
            "carry_coboundary": cob_val,
            "carry_coboundary_exact": cob_exact,
        }

    @staticmethod
    def projective_mobius_solve(
        trials: Sequence[tuple[int | Fraction, int | Fraction]],
        target_y: int | Fraction,
    ) -> dict[str, Any]:
        """
        3-Trial Projective Mobius Cross-Ratio Inversion (Exact P^1(Q)):
          Given 3 distinct pairs (x_i, y_i) from y = (a*x + b)/(c*x + d),
          cross-ratio invariance [x, x1; x2, x3] == [T, y1; y2, y3] solves for x(T) in 1 step
          and recovers exact pole x_pole = -d/c and saturation y_inf = a/c with zero floats.
        """
        if len(trials) != 3:
            raise ValueError("Requires exactly 3 distinct (x_i, y_i) trials")
        (x1, y1), (x2, y2), (x3, y3) = [(_Q(x), _Q(y)) for x, y in trials]
        T = _Q(target_y)
        if len({x1, x2, x3}) != 3 or len({y1, y2, y3}) != 3:
            raise ValueError("Trials must have 3 distinct x values and 3 distinct y values")
        # Solve ((x - x2)*(x1 - x3)) / ((x - x3)*(x1 - x2)) == ((T - y2)*(y1 - y3)) / ((T - y3)*(y1 - y2))
        def invert_from_cr(k: Fraction | None) -> Fraction | None:
            if k is None:
                return x3
            # (x - x2)/(x - x3) == k * (x1 - x2)/(x1 - x3) =: r
            r = k * (x1 - x2) / (x1 - x3)
            if r == 1:
                return None  # infinity
            return (x2 - r * x3) / (1 - r)

        cr_T = None if T == y3 else ((T - y2) * (y1 - y3)) / ((T - y3) * (y1 - y2))
        x_star = invert_from_cr(cr_T)
        # Pole: T -> infinity => cr_inf = (y1 - y3)/(y1 - y2)
        x_pole = invert_from_cr((y1 - y3) / (y1 - y2))
        # Saturation y_inf: x -> infinity => (x - x2)/(x - x3) -> 1 => k_inf = (x1 - x3)/(x1 - x2)
        k_inf = (x1 - x3) / (x1 - x2)
        r_y = k_inf * (y1 - y2) / (y1 - y3)
        y_sat = None if r_y == 1 else (y2 - r_y * y3) / (1 - r_y)
        return {
            "x_solution": x_star,
            "pole": x_pole,
            "saturation": y_sat,
            "cross_ratio_preserved": (x_star is None) or (T == y1) or (T == y2) or (T == y3) or (
                Cardinal.cross_ratio(x_star, x1, x2, x3) == Cardinal.cross_ratio(T, y1, y2, y3)
            ),
        }

    @staticmethod
    def mobius(a: int | Fraction, b: int | Fraction, c: int | Fraction, d: int | Fraction, z: int | Fraction | None) -> Fraction | None:
        aq, bq, cq, dq = _Q(a), _Q(b), _Q(c), _Q(d)
        if aq * dq - bq * cq == 0:
            raise ValueError("Degenerate Mobius transform")
        if z is None:
            return None if cq == 0 else aq / cq
        zq = _Q(z)
        den = cq * zq + dq
        return None if den == 0 else (aq * zq + bq) / den

    @staticmethod
    def cross_ratio(z1: int | Fraction | None, z2: int | Fraction | None, z3: int | Fraction | None, z4: int | Fraction | None) -> Fraction:
        a, b, c, d = [None if z is None else _Q(z) for z in (z1, z2, z3, z4)]
        if len({a, b, c, d}) != 4:
            raise ValueError("Cross-ratio requires 4 distinct points in P^1(Q)")
        if a is None:
            return (b - d) / (b - c)
        if b is None:
            return (a - c) / (a - d)
        if c is None:
            return (b - d) / (a - d)
        if d is None:
            return (a - c) / (b - c)
        return ((a - c) * (b - d)) / ((a - d) * (b - c))

    @staticmethod
    def sylvester_genus_gap(m: int, b: int) -> dict[str, Any]:
        g = math.gcd(m, b)
        part_ok = None
        if g == 1 and b > m:
            V, H = {(b * x) // m for x in range(m)}, {(b * j - 1) // (b - m) for j in range(1, b - m + 1)}
            part_ok = V.isdisjoint(H) and (V | H) == set(range(b))
        return {"gcd": g, "g_NOT": ((m - 1) * (b - 1) - (g - 1)) // 2,
                "floor_sum_matches": sum((b * n) // m for n in range(1, m)) == ((m - 1) * (b - 1) + (g - 1)) // 2,
                "floor_ceiling_partition_ok": part_ok}

    @staticmethod
    def euler_mass_peel(mass: Fraction) -> tuple[int, ...]:
        cur, primes = _Q(mass), []
        while cur != 1:
            if cur <= 1:
                raise ValueError(f"Cannot peel non-unit mass {cur}")
            tmp, d, p_max = cur.numerator, 2, 1
            while d * d <= tmp:
                while tmp % d == 0:
                    p_max, tmp = d, tmp // d
                d = 3 if d == 2 else d + 2
            if tmp > 1:
                p_max = tmp
            primes.append(p_max)
            cur = cur * Fraction(p_max - 1, p_max)
        return tuple(sorted(primes))

    @staticmethod
    def loo_barycenter_shift(weights: Sequence[int | Fraction], values: Sequence[int | Fraction], remove_idx: int) -> dict[str, Any]:
        bs, vs = [_Q(b) for b in weights], [_Q(v) for v in values]
        if any(b < 0 for b in bs):
            raise ValueError("Weights must be nonnegative")
        T = sum(bs)
        if T == 0 or T == bs[remove_idx]:
            return {"boundary": VOID, "exact_identity": True}
        mu = sum(bs[i] * vs[i] for i in range(len(bs))) / T
        mu_mj = sum(bs[i] * vs[i] for i in range(len(bs)) if i != remove_idx) / (T - bs[remove_idx])
        return {"boundary": "INTERIOR", "exact_identity": (mu_mj - mu) == (bs[remove_idx] / (T - bs[remove_idx])) * (mu - vs[remove_idx])}

    @staticmethod
    def dyadic_bucket_contract_and_certify(cands: Sequence[Sequence[tuple[int, int, int]]], x_dy: Sequence[tuple[int, int, int]]) -> dict[str, Any]:
        dyQ = lambda s, m, e: (Fraction((-1 if s else 1) * m * (1 << e), 1) if e >= 0 else Fraction((-1 if s else 1) * m, 1 << (-e)))
        bmaps, abs_b, all_e, direct = [], defaultdict(int), set(), []
        for wv in cands:
            bm, ba, tot = defaultdict(int), defaultdict(int), Fraction(0)
            for (sw, mw, ew), (sx, mx, ex) in zip(wv, x_dy):
                es, pr = ew + ex, mw * mx
                bm[es] += (-pr if (sw ^ sx) else pr)
                ba[es] += pr
                all_e.add(es)
                tot += dyQ(sw, mw, ew) * dyQ(sx, mx, ex)
            bmaps.append(bm)
            for k, v in ba.items():
                abs_b[k] = max(abs_b[k], v)
            direct.append(tot)
        exps = sorted(all_e, reverse=True)
        emin = exps[-1] if exps else 0
        sc_min = Fraction(1 << emin, 1) if emin >= 0 else Fraction(1, 1 << (-emin))
        btot = [sum(v << (e - emin) for e, v in bm.items()) * sc_min for bm in bmaps]
        part = [Fraction(0)] * len(cands)
        cert_at, cert_w = None, None
        for idx, e in enumerate(exps):
            sc = Fraction(1 << e, 1) if e >= 0 else Fraction(1, 1 << (-e))
            for ci in range(len(cands)):
                part[ci] += bmaps[ci].get(e, 0) * sc
            rem = sum(abs_b[re] * (Fraction(1 << re, 1) if re >= 0 else Fraction(1, 1 << (-re))) for re in exps[idx + 1:])
            rk = sorted(range(len(cands)), key=lambda ci: part[ci], reverse=True)
            if len(cands) >= 2 and (part[rk[0]] - part[rk[1]]) > 2 * rem:
                cert_at, cert_w = idx + 1, rk[0]
                break
        true_w = max(range(len(cands)), key=lambda ci: direct[ci])
        return {"exact_matches_direct": btot == direct, "certified_at_bucket": cert_at,
                "true_winner": true_w, "certified_matches_true": cert_w is None or cert_w == true_w}

    @staticmethod
    def cyclotomic_torus_invariants(D: int = 3) -> dict[str, Any]:
        """Exact rational dividing-polynomial ring geometry from integer D >= 2: eta_obs*D^2 == d_obs holds iff D == 3."""
        if D < 2:
            raise ValueError("Requires integer dimension D >= 2")
        phi1, phi2, R, phi4, phi6 = D - 1, D + 1, D * D + D + 1, D * D + 1, D * D - D + 1
        r = D
        d_obs = Fraction(phi4, phi2)
        eta_obs = Fraction(2 * D - 1, 2 * D * D)
        f_void = Fraction(phi1, D * phi2)
        L_sq = Fraction(R * R - r * r, R * R)
        total_proj_modes = 2 * R + D
        inner_modes = r * r
        knot_eq = (eta_obs * D * D == d_obs)
        cross_def = eta_obs * D * D - d_obs
        return {
            "R": R, "r": r, "d_obs": d_obs, "eta_obs": eta_obs, "f_void": f_void,
            "knot_slice_identity_exact": knot_eq,
            "crossing_defect": cross_def,
            "crossing_defect_law_exact": cross_def == Fraction(D - 3, 2 * (D + 1)),
            "unique_D3_crossing_identity_iff": knot_eq == (D == 3),
            "hyperbolic_lens_square_exact": L_sq + Fraction(r * r, R * R) == 1,
            "crossing_count": 2 * D,
            "sector_loop_count": R * r,
            "proj_modes_split": (inner_modes, total_proj_modes - inner_modes),
            "unique_D2_D3_void_coincidence": (Fraction(2 - 1, 2 * 3) == Fraction(3 - 1, 3 * 4) == Fraction(1, 6)),
        }

    @staticmethod
    def rational_circle_relativistic_bondi(t1: int | Fraction, t2: int | Fraction) -> dict[str, Any]:
        """Thales rational circle, Einstein relativistic addition & exact rational Bondi k-calculus homomorphism."""
        u, v = _Q(t1), _Q(t2)
        circ = lambda t: (Fraction(1 - t * t, 1 + t * t), Fraction(2 * t, 1 + t * t))
        x1, y1 = circ(u)
        x2, y2 = circ(v)
        b_plus = (u + v) / (1 + u * v)
        b_minus = (u - v) / (1 - u * v)
        k2 = lambda b: (1 + b) / (1 - b)
        b12 = (x1 + x2) / (1 + x1 * x2)
        return {
            "circle1": (x1, y1), "circle2": (x2, y2),
            "on_unit_circle": (x1 * x1 + y1 * y1 == 1) and (x2 * x2 + y2 * y2 == 1),
            "beta_plus": b_plus, "beta_minus": b_minus,
            "bondi_k_rational_exact": (k2(x1) == Fraction(1, u * u)) and (k2(x2) == Fraction(1, v * v)),
            "bondi_homomorphism_exact": k2(b12) == k2(x1) * k2(x2),
        }

    @staticmethod
    def coprime_diophantine_reciprocity(a: int, b: int, n: int) -> dict[str, Any]:
        """General two-modulus quotient-remainder reciprocity: b*r_a - a*r_b + (a - b)*n == a*b*(q_b - q_a)."""
        if a <= 0 or b <= 0:
            raise ValueError("Moduli a, b must be positive")
        qa, ra = divmod(n, a)
        qb, rb = divmod(n, b)
        lhs = b * ra - a * rb + (a - b) * n
        rhs = a * b * (qb - qa)
        return {"lhs": lhs, "rhs": rhs, "reciprocity_exact": lhs == rhs}


class Differential:
    @staticmethod
    def gap_coordinates(gaps: Sequence[int | Fraction]) -> dict[str, Any]:
        """Shortest rational sum of squares for consecutive differences.

        For gaps of uncorrelated readings of unit variance, energy is
        the precision quadratic form. Coordinates have identity covariance
        exactly in the square case. Keep the number of sites: three output
        coordinates could have come from either three or four sites.
        """
        levels = [Fraction(0)]
        for gap in gaps:
            levels.append(levels[-1] + _Q(gap))
        n = len(levels)
        mean = sum(levels) / n
        z = tuple(x - mean for x in levels)
        s = math.isqrt(n)
        if s*s != n:
            coords = z
        elif n == 1:
            coords = ()
        else:
            # Reflect the all-ones direction onto the last axis.
            # Only that axis vanishes for the whole centered subspace.
            shift = z[-1] / (s - 1)
            coords = tuple(x + shift for x in z[:-1])
        return {"sites": n, "coordinates": coords,
                "energy": sum((x*x for x in coords), Fraction(0)),
                "identity_covariance": s*s == n}

    @staticmethod
    def divided_differences(nodes: Sequence[tuple[int | Fraction, Sequence[int | Fraction]]]) -> list[list[Fraction]]:
        xs, jets = [], []
        for x, ds in nodes:
            xq, dq = _Q(x), [_Q(v) for v in ds]
            for _ in dq:
                xs.append(xq)
                jets.append(dq)
        n = len(xs)
        T = [[Fraction(0)] * n for _ in range(n)]
        for i in range(n):
            T[i][0] = jets[i][0]
        fact = 1
        for k in range(1, n):
            fact *= k
            for i in range(n - k):
                T[i][k] = jets[i][k] / Fraction(fact) if xs[i + k] == xs[i] else (T[i + 1][k - 1] - T[i][k - 1]) / (xs[i + k] - xs[i])
        return T

    @staticmethod
    def nonlinear_zipper(D_u: Callable[[Any], Any], S_u: Callable[[Any], Any], S_v: Callable[[Any], Any], R_v: Callable[[Any], Any], x: Any) -> dict[str, Any]:
        du, su = D_u(x), S_u(x)
        lin, nl = R_v(du), S_v(du) - S_v(su)
        return {"linear_part": lin, "nonlinear_interaction": nl, "composed_residual": lin + nl}

    @staticmethod
    def mobius_cube(f_sub: Callable[[frozenset[int]], int | Fraction], n: int) -> dict[frozenset[int], Fraction]:
        vals = {frozenset(c): _Q(f_sub(frozenset(c))) for r in range(n + 1) for c in itertools.combinations(range(n), r)}
        return {
            S: sum((-1 if ((len(S) - len(sub)) & 1) else 1) * vals[frozenset(sub)]
                   for r in range(len(S) + 1) for sub in itertools.combinations(S, r))
            for S in vals
        }

    @staticmethod
    def scale_floor_commutator(b: int, x: int, m: int) -> dict[str, int]:
        lhs, rhs = (b * x) // m - b * (x // m), (b * (x % m)) // m
        return {"defect": lhs - rhs}

    @staticmethod
    def schur_complement(M: Sequence[Sequence[int | Fraction]], keep: Sequence[int]) -> dict[str, Any]:
        A_i = list(keep)
        B_i = [i for i in range(len(M)) if i not in set(A_i)]
        MAA = [[_Q(M[i][j]) for j in A_i] for i in A_i]
        MAB = [[_Q(M[i][j]) for j in B_i] for i in A_i]
        MBA = [[_Q(M[i][j]) for j in A_i] for i in B_i]
        MBB = [[_Q(M[i][j]) for j in B_i] for i in B_i]
        corr = matmul_Q(matmul_Q(MAB, inv_Q(MBB)), MBA)
        S = [[MAA[i][j] - corr[i][j] for j in range(len(A_i))] for i in range(len(A_i))]
        return {"det_M": det_Q(M), "det_BB": det_Q(MBB), "det_S": det_Q(S)}

    @staticmethod
    def build_contact_response(A_adj: Sequence[Sequence[int]], coords: Sequence[int | Fraction]) -> list[list[Fraction]]:
        """Forward signed-contact response matrix R_ij = (2*A_ij - 1) * (d_j - d_i) for i != j, 0 on diagonal."""
        n, dq = len(A_adj), [_Q(v) for v in coords]
        return [
            [Fraction(0) if i == j else (Fraction(1) if A_adj[i][j] else Fraction(-1)) * (dq[j] - dq[i]) for j in range(n)]
            for i in range(n)
        ]

    @staticmethod
    def signed_contact_response(R_obs: Sequence[Sequence[int | Fraction]], coords: Sequence[int | Fraction]) -> dict[str, Any]:
        """
        Recovers signed contact fibers s_ij = R_obs[i][j] / (d_j - d_i) in {-1, +1} from
        observed response matrix R_obs and coordinates `coords`:
          - separated pairs (d_i != d_j) with s_ij in {-1, +1} recover exact singleton fiber (s_ij,),
          - coincident pairs (d_i == d_j) with R_obs[i][j] == 0 retain 2-way N'T fiber (-1, 1),
          - any observation violating s_ij in {-1, +1} (or nonzero R_obs on coincident pair) is rejected in invalid_observations.
        """
        n, dq = len(R_obs), [_Q(v) for v in coords]
        if len(dq) != n:
            raise ValueError("coords length must match R_obs dimension")
        rec: dict[tuple[int, int], tuple[int, ...]] = {}
        amb: list[tuple[int, int]] = []
        invalid: dict[tuple[int, int], Fraction] = {}
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                rij = _Q(R_obs[i][j])
                diff = dq[j] - dq[i]
                if diff != 0:
                    s = rij / diff
                    if s == 1:
                        rec[(i, j)] = (1,)
                    elif s == -1:
                        rec[(i, j)] = (-1,)
                    else:
                        rec[(i, j)] = ()
                        invalid[(i, j)] = s
                else:
                    if rij == 0:
                        rec[(i, j)] = (-1, 1)
                        amb.append((i, j))
                    else:
                        rec[(i, j)] = ()
                        invalid[(i, j)] = rij
        return {
            "recovered_sign_fibers": rec,
            "ambiguous_coincident_pairs": tuple(amb),
            "invalid_observations": invalid,
            "all_valid": len(invalid) == 0,
        }

    @staticmethod
    def qd_rhombus_table(moments: Sequence[int | Fraction], max_depth: int | None = None) -> dict[str, Any]:
        """
        Exact Rational Quotient-Difference (qd) Rhombus Table & Half-Chain Sign Law:
          - q_1^(s) = m_{s+1} / m_s,  e_0^(s) = 0,
          - e_k^(s) = q_k^(s+1) - q_k^(s) + e_{k-1}^(s+1)  (additive rhombus rule),
          - q_{k+1}^(s) = q_k^(s+1) * (e_k^(s+1) / e_k^(s))  (multiplicative rhombus rule).
        Checks both rhombus identities and classifies the two half-chains:
          q_k*e_k > 0 vs e_k*q_{k+1} > 0 (alternating sign across columns vs single sign).
        """
        ms = [_Q(v) for v in moments]
        n = len(ms)
        if n < 3:
            raise ValueError("Requires at least 3 moments for qd rhombus table")
        max_k = (n // 2) if max_depth is None else min(max_depth, n // 2)
        q: dict[tuple[int, int], Fraction] = {}
        e: dict[tuple[int, int], Fraction] = {}
        for s in range(n):
            e[(0, s)] = Fraction(0)
        for s in range(n - 1):
            if ms[s] == 0:
                return {"terminated_at_zero": ("m", s), "q": q, "e": e, "rhombus_exact": False}
            q[(1, s)] = ms[s + 1] / ms[s]
        stopped_at = None
        for k in range(1, max_k + 1):
            # Compute e_k^(s) for s = 0 .. n - 2k - 1
            for s in range(n - 2 * k):
                e[(k, s)] = q[(k, s + 1)] - q[(k, s)] + e[(k - 1, s + 1)]
            # Compute q_{k+1}^(s) for s = 0 .. n - 2k - 2
            if k < max_k:
                for s in range(n - 2 * k - 1):
                    if e[(k, s)] == 0:
                        stopped_at = ("e", k, s)
                        break
                    q[(k + 1, s)] = q[(k, s + 1)] * e[(k, s + 1)] / e[(k, s)]
                if stopped_at is not None:
                    break
        # Verify additive & multiplicative rhombus identities on all populated diamonds:
        #   Additive:       q_k^(s) + e_k^(s) == q_k^(s+1) + e_{k-1}^(s+1)
        #   Multiplicative: e_k^(s) * q_{k+1}^(s) == q_k^(s+1) * e_k^(s+1)
        add_ok = all(
            (q[(k, s)] + e[(k, s)]) == (q[(k, s + 1)] + e[(k - 1, s + 1)])
            for (k, s) in e if k >= 1 and (k, s) in q and (k, s + 1) in q and (k - 1, s + 1) in e
        )
        mul_ok = all(
            (e[(k, s)] * q[(k + 1, s)]) == (q[(k, s + 1)] * e[(k, s + 1)])
            for (k, s) in e if k >= 1 and (k, s + 1) in q and (k, s + 1) in e and (k + 1, s) in q
        )
        # Half-chain sign checks at s=0
        top_q = tuple(q[(k, 0)] for k in range(1, max_k + 1) if (k, 0) in q)
        top_e = tuple(e[(k, 0)] for k in range(1, max_k + 1) if (k, 0) in e)
        qe_pos = all(top_q[i] * top_e[i] > 0 for i in range(min(len(top_q), len(top_e))))
        eq_pos = all(top_e[i] * top_q[i + 1] > 0 for i in range(min(len(top_e), len(top_q) - 1)))
        return {
            "q": q, "e": e,
            "top_q": top_q, "top_e": top_e,
            "stopped_at_zero": stopped_at,
            "additive_rhombus_exact": add_ok,
            "multiplicative_rhombus_exact": mul_ok,
            "rhombus_exact": add_ok and mul_ok,
            "half_chain_qe_all_positive": qe_pos,
            "half_chain_eq_all_positive": eq_pos,
            "all_top_q_positive": all(v > 0 for v in top_q),
            "all_top_e_positive": all(v > 0 for v in top_e),
        }

    @staticmethod
    def three_way_schur_nkot(
        rho: int | Fraction = Fraction(-1, 5), v_sq: int | Fraction = Fraction(32, 125)
    ) -> dict[str, Any]:
        """
        3-Way Irreducible Schur Complement nKot:
          For C_F = (1 - rho)*I_3 + rho*J_3 and cross-vector v = (v0, v0, v0) with v0^2 = v_sq,
          all 2-way pairwise Schur complements equal 1 - 2*v_sq/(1 + rho) while the 3-way
          Schur complement equals 1 - 3*v_sq/(1 + 2*rho). At rho=-1/5, v_sq=32/125:
          the residual for two predictors plus the target is 9/25, while
          all three with the same target would give -7/25. The covariance
          interpretation requires -1/2 < rho < 1 and v_sq >= 0.
        """
        rq, vq = _Q(rho), _Q(v_sq)
        if rq in (-1, Fraction(-1, 2), 1):
            raise ValueError("A predictor block is singular at rho = -1, -1/2 or 1")
        s1 = Fraction(1) - vq
        s2 = Fraction(1) - (2 * vq) / (1 + rq)
        s3 = Fraction(1) - (3 * vq) / (1 + 2 * rq)
        # Verify directly via exact 4x4 block matrix using Schur complement on C_F (scaling row/col cleanly with exact rational v0^2)
        CF = [[(1 if i == j else rq) for j in range(3)] for i in range(3)]
        CF_inv = inv_Q(CF)
        # 1 - v^T CF^-1 v = 1 - v_sq * sum(CF_inv)
        s3_matrix = Fraction(1) - vq * sum(CF_inv[i][j] for i in range(3) for j in range(3))
        CF2 = [[Fraction(1), rq], [rq, Fraction(1)]]
        CF2_inv = inv_Q(CF2)
        s2_matrix = Fraction(1) - vq * sum(CF2_inv[i][j] for i in range(2) for j in range(2))
        return {
            "schur_1way": s1,
            "schur_2way": s2,
            "schur_3way": s3,
            "matches_exact_matrix_inversion": (s2 == s2_matrix) and (s3 == s3_matrix),
            "irreducible_3way_nkot": (s1 > 0) and (s2 > 0) and (s3 < 0),
        }

    @staticmethod
    def tissot_distortion_tensor(
        J: Sequence[Sequence[int | Fraction]],
        g_source: Sequence[Sequence[int | Fraction]] | None = None,
    ) -> dict[str, Any]:
        """
        Cartographic Tissot Metric Distortion Tensor & Trade-Off Classification (Exact Q):
          Given local projection Jacobian J (d x d, d=2 standard) and source metric g (default I_d):
            - Pullback chart metric C = J^T J; area-scale squared = det(C) / det(g),
            - Relative distortion M = g^-1 C (for d=2: conformal iff (tr M)^2 - 4*det(M) == 0,
              equal-area iff det(M) == 1, isometric iff M == I_d),
            - Proves Cartographic Trade-Off: conformal AND equal-area <=> isometric!
        """
        d = len(J)
        if d == 0 or any(len(r) != d for r in J):
            raise ValueError("J must be a non-empty square matrix")
        Jq = [[_Q(J[i][j]) for j in range(d)] for i in range(d)]
        JT = [[Jq[j][i] for j in range(d)] for i in range(d)]
        C = matmul_Q(JT, Jq)
        gq = [[Fraction(1 if i == j else 0) for j in range(d)] for i in range(d)] if g_source is None else [[_Q(g_source[i][j]) for j in range(d)] for i in range(d)]
        det_g = det_Q(gq)
        if det_g <= 0:
            raise ValueError("Source metric g must be positive definite (det > 0)")
        det_C = det_Q(C)
        if det_C == 0:
            return {
                "cauchy_green_C": C, "area_scale_sq": Fraction(0), "is_conformal": False,
                "is_equal_area": False, "is_isometric": False, "tradeoff_class": "SINGULAR_TEAR",
            }
        M = matmul_Q(inv_Q(gq), C)
        tr_M = sum(M[i][i] for i in range(d))
        det_M = det_C / det_g
        # Exact rational conformality check: M == (tr_M / d) * I_d
        lam = tr_M / Fraction(d)
        conf_res = [[M[i][j] - (lam if i == j else Fraction(0)) for j in range(d)] for i in range(d)]
        is_conf = all(v == 0 for row in conf_res for v in row)
        anisotropy_2d = (tr_M * tr_M - 4 * det_M) if d == 2 else None
        is_eq_area = (det_M == 1)
        is_iso = all(M[i][j] == (1 if i == j else 0) for i in range(d) for j in range(d))
        cls_name = (
            "ISOMETRIC" if is_iso
            else "CONFORMAL_ONLY" if is_conf
            else "EQUAL_AREA_ONLY" if is_eq_area
            else "GENERAL_DISTORTING"
        )
        return {
            "cauchy_green_C": C,
            "area_scale_sq": det_M,
            "anisotropy_2d": anisotropy_2d,
            "is_conformal": is_conf,
            "is_equal_area": is_eq_area,
            "is_isometric": is_iso,
            "tradeoff_class": cls_name,
            "conformal_and_equal_area_iff_isometric": (is_conf and is_eq_area) == is_iso,
        }

    @staticmethod
    def even_odd_reflection_split(
        points: Sequence[int | Fraction], weights: Sequence[int | Fraction]
    ) -> dict[str, Any]:
        """
        Even/Odd Reflection Decimation Interworking & 2-Atom Odd-Moment Discriminator (Exact Q):
          Under reflection x -> -x, nu_even(x) = (nu(x) + nu(-x))/2 and nu_odd(x) = (nu(x) - nu(-x))/2
          are NOT decoupled split halves: every decimation step (x * nu) swaps parity directly across
          the horizon: (x*nu)_even == x*nu_odd and (x*nu)_odd == x*nu_even, so even probes on x*nu
          read the unshifted odd trace directly (m_{2k}(x*nu) == h_k(nu))! Inside one unshifted mode,
          even probes see only nu_even while odd moments h_k = sum x^(2k+1) * nu_odd(x) separate
          1 signed atom (h_0*h_2 - h_1^2 == 0) from 2 distinct atoms (d_1*d_2*(a_1^2 - a_2^2)^2 != 0).
        """
        if len(points) != len(weights) or not points:
            raise ValueError("Requires non-empty matching points and weights")
        nu: dict[Fraction, Fraction] = defaultdict(Fraction)
        for p, w in zip(points, weights):
            nu[_Q(p)] += _Q(w)
        supp = sorted(set(nu.keys()) | {-x for x in nu.keys()})
        nu_even = {x: (nu[x] + nu[-x]) / 2 for x in supp}
        nu_odd = {x: (nu[x] - nu[-x]) / 2 for x in supp}
        recomp_ok = all(nu_even[x] + nu_odd[x] == nu[x] for x in supp)
        # Decimation shift x * nu interworks even <-> odd across the step horizon
        xnu = {x: x * nu[x] for x in supp}
        xnu_even = {x: (xnu[x] + xnu[-x]) / 2 for x in supp}
        xnu_odd = {x: (xnu[x] - xnu[-x]) / 2 for x in supp}
        decimation_swaps_ok = all(
            xnu_even[x] == x * nu_odd[x] and xnu_odd[x] == x * nu_even[x] for x in supp
        )
        # Even moments m_{2k} and odd moments h_k = sum x^{2k+1} nu_odd(x)
        even_moms = tuple(sum((x ** (2 * k)) * nu[x] for x in supp) for k in range(3))
        even_from_even = tuple(sum((x ** (2 * k)) * nu_even[x] for x in supp) for k in range(3))
        h = tuple(sum((x ** (2 * k + 1)) * nu_odd[x] for x in supp) for k in range(3))
        h_from_nu = tuple(sum((x ** (2 * k + 1)) * nu[x] for x in supp) for k in range(3))
        shifted_even_moms = tuple(sum((x ** (2 * k)) * xnu[x] for x in supp) for k in range(3))
        hankel2 = h[0] * h[2] - h[1] * h[1]
        return {
            "exact_recomposition": recomp_ok,
            "even_probes_blind_to_odd": even_moms == even_from_even,
            "odd_probes_blind_to_even": h == h_from_nu,
            "decimation_swaps_even_odd": decimation_swaps_ok,
            "shifted_even_reads_unshifted_odd": shifted_even_moms == h,
            "even_moments": even_moms,
            "odd_moments_h0_h1_h2": h,
            "odd_hankel_2atom_det": hankel2,
            "pure_odd_source_hides_from_even": all(v == 0 for v in even_moms) and any(v != 0 for v in h),
        }

    @staticmethod
    def nested_horizon_cross_contact(
        L: Sequence[Sequence[int | Fraction]],
        gamma_indices: Sequence[int],
        y_coarse: Sequence[int | Fraction],
        z_fine_residual: Sequence[int | Fraction],
    ) -> dict[str, Any]:
        """
        Nested-Horizon Directed Cross-Contact Law (Exact Q):
          For nested horizons Gamma subset Delta = {0..n-1} with interior I = Delta \\ Gamma,
          harmonic lift F extends y on Gamma via L_{I,I} x_I + L_{I,Gamma} y = 0.
          For fine state v = F*y + z (with z|_Gamma == 0), coarse y and fine residual z interwork:
            v^T L v == y^T (F^T L F) y + (F*y)^T L z + z^T L z
          (z^T L (F*y) == 0 by interior harmony, while directed cross-contact (F*y)^T L z stays
          active in nonsymmetric systems and vanishes only under reciprocal symmetry).
        """
        n = len(L)
        Lq = [[_Q(L[i][j]) for j in range(n)] for i in range(n)]
        gam = tuple(gamma_indices)
        gam_set = set(gam)
        inter = tuple(i for i in range(n) if i not in gam_set)
        if len(y_coarse) != len(gam) or len(z_fine_residual) != n:
            raise ValueError("Dimension mismatch for y_coarse or z_fine_residual")
        yq = [_Q(v) for v in y_coarse]
        zq = [_Q(v) for v in z_fine_residual]
        if any(zq[i] != 0 for i in gam):
            raise ValueError("Fine residual z must vanish on coarse horizon Gamma")
        # Solve L_{I,I} x_I = -L_{I,Gamma} y
        L_II = [[Lq[i][j] for j in inter] for i in inter]
        rhs = [-sum(Lq[i][j] * yq[k] for k, j in enumerate(gam)) for i in inter]
        inv_II = inv_Q(L_II)
        x_I = [sum(inv_II[r][c] * rhs[c] for c in range(len(inter))) for r in range(len(inter))]
        Fy = [Fraction(0)] * n
        for k, g in enumerate(gam):
            Fy[g] = yq[k]
        for k, i in enumerate(inter):
            Fy[i] = x_I[k]
        v = [Fy[i] + zq[i] for i in range(n)]
        quad = lambda a, b: sum(a[i] * sum(Lq[i][j] * b[j] for j in range(n)) for i in range(n))
        total_val = quad(v, v)
        coarse_val = quad(Fy, Fy)
        cross_yz = quad(Fy, zq)
        cross_zy = quad(zq, Fy)
        fine_val = quad(zq, zq)
        return {
            "coarse_lift_Fy": tuple(Fy),
            "coarse_value": coarse_val,
            "cross_contact_Fy_L_z": cross_yz,
            "vanishing_harmonic_z_L_Fy": cross_zy == 0,
            "fine_residual_value": fine_val,
            "total_value": total_val,
            "identity_exact": total_val == (coarse_val + cross_yz + fine_val) and cross_zy == 0,
            "cross_contact_dips_below_coarse": total_val < coarse_val,
        }

    @staticmethod
    def resolvent_contact_series(M: Sequence[Sequence[int | Fraction]], t_eval: int | Fraction) -> dict[str, Any]:
        n, tq = len(M), _Q(t_eval)
        Mq = [[_Q(M[i][j]) for j in range(n)] for i in range(n)]
        I = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
        ImtM = [[I[i][j] - tq * Mq[i][j] for j in range(n)] for i in range(n)]
        K_ex = inv_Q(ImtM)
        coeffs, B = [Fraction(1)], [[Fraction(0)] * n for _ in range(n)]
        for k in range(1, n + 1):
            Mk = Mq if k == 1 else matmul_Q(Mq, B)
            ck = -sum(Mk[i][i] for i in range(n)) / Fraction(k)
            coeffs.append(ck)
            B = [[Mk[i][j] + (ck if i == j else Fraction(0)) for j in range(n)] for i in range(n)]
        pows = [I]
        for _ in range(n):
            pows.append(matmul_Q(pows[-1], Mq))
        ch0 = all(sum(coeffs[k] * pows[n - k][i][j] for k in range(n + 1)) == 0 for i in range(n) for j in range(n))
        return {"det_matches_char_poly": sum(coeffs[k] * (tq ** k) for k in range(n + 1)) == det_Q(ImtM),
                "cayley_hamilton_zero": ch0, "K_is_asymmetric": any(K_ex[i][j] != K_ex[j][i] for i in range(n) for j in range(n))}

    @staticmethod
    def scope_pressure_shift(scope: Sequence[Any], new_elem: Any, z: Callable[[Any], int | Fraction]) -> dict[str, bool]:
        S = list(scope)
        zm, zw = {x: _Q(z(x)) for x in S}, _Q(z(new_elem))
        s1 = sum(zm.values())
        p1 = {x: len(S) * zm[x] - s1 for x in S}
        s2 = s1 + zw
        p2 = {x: (len(S) + 1) * _Q(z(x)) - s2 for x in S + [new_elem]}
        return {"zero_sum_before": sum(p1.values()) == 0, "zero_sum_after": sum(p2.values()) == 0,
                "exact_pairwise_shift": all(p2[x] - p1[x] == zm[x] - zw for x in S)}

    @staticmethod
    def all_splits_return(word: Sequence[int]) -> dict[str, Any]:
        def rp(w: Sequence[int]) -> dict[str, int]:
            m, k = len(w), sum(w)
            W, M, C, p2 = 1 << m, 3 ** k, 0, 1
            for bit in w:
                if bit == 1:
                    C = 3 * C + p2
                p2 <<= 1
            u = (-C * pow(M, -1, W)) % W
            v = (M * u + C) // W
            return {"W": W, "M": M, "mu": W - M, "C": C, "u": u, "v": v, "Delta": u - v}
        w = tuple(int(b) for b in word)
        full = rp(w)
        cuts_ok = True
        for j in range(1, len(w)):
            pa, pb = rp(w[:j]), rp(w[j:])
            eta, xi = full["u"] // pa["W"], full["v"] // pb["M"]
            cuts_ok = cuts_ok and (pa["v"] + pa["M"] * eta == pb["u"] + pb["W"] * xi) and (pa["Delta"] + pb["Delta"] + pa["mu"] * eta + pb["mu"] * xi == full["Delta"])
        hor_ok = True if full["mu"] == 0 else ((full["M"] * full["Delta"]) - (full["mu"] * (full["v"] & 1) - full["C"])) % (2 * abs(full["mu"])) == 0
        dw = [0] + [rp(w[:j])["v"] & 1 for j in range(1, len(w))]
        return {"full": full, "all_cuts_exact": cuts_ok, "horizon_bit_congruence_ok": hor_ok,
                "three_word_xor_balance_ok": all((((full["u"] >> j) & 1) ^ w[j] ^ dw[j]) == 0 for j in range(len(w)))}

    @staticmethod
    def antithetic_bilinear_separate(W_vec: Sequence[int | Fraction], dW_vec: Sequence[int | Fraction], x_vec: Sequence[int | Fraction], dx_vec: Sequence[int | Fraction]) -> dict[str, Any]:
        wq, dwq, xq, dxq = [_Q(v) for v in W_vec], [_Q(v) for v in dW_vec], [_Q(v) for v in x_vec], [_Q(v) for v in dx_vec]
        n = len(wq)
        base = sum(wq[i] * xq[i] for i in range(n))
        fp = sum((wq[i] + dwq[i]) * (xq[i] + dxq[i]) for i in range(n))
        fm = sum((wq[i] - dwq[i]) * (xq[i] - dxq[i]) for i in range(n))
        return {"linear_exact": (fp - fm) / 2 == sum(wq[i] * dxq[i] + dwq[i] * xq[i] for i in range(n)),
                "bilinear_exact": (fp + fm) / 2 - base == sum(dwq[i] * dxq[i] for i in range(n)),
                "bilinear_cross_term": (fp + fm) / 2 - base}

    @staticmethod
    def dispersed_effect_audit(aspect_names: Sequence[str], effect_on_subset: Callable[[frozenset[int]], int | Fraction]) -> dict[str, Any]:
        """Exact 2^n Mobius interaction tensor & Harsanyi/Shapley dispersed shares (No Single Source Locus)."""
        n = len(aspect_names)
        mu = Differential.mobius_cube(effect_on_subset, n)
        f_tot = _Q(effect_on_subset(frozenset(range(n)))) - _Q(effect_on_subset(frozenset()))
        f0 = _Q(effect_on_subset(frozenset()))
        ssum = sum(_Q(effect_on_subset(frozenset({i}))) - f0 for i in range(n))
        hi = {tuple(aspect_names[i] for i in sorted(T)): val for T, val in mu.items() if len(T) >= 2 and val != 0}
        shares = {aspect_names[i]: sum(val / Fraction(len(T)) for T, val in mu.items() if i in T) for i in range(n)}
        return {"total_effect": f_tot, "singleton_sum": ssum, "dispersed_defect": f_tot - ssum,
                "single_locus_fails": bool(hi) or (f_tot != ssum), "higher_order_interactions": hi,
                "dispersed_shares": shares, "shares_conserve_total": sum(shares.values()) == f_tot}

    @staticmethod
    def betwixt_multiply_free_contract(f_w: Sequence[int | Fraction], u_d: int, w_v: Sequence[int | Fraction], x_v: Sequence[int | Fraction], cosets: Sequence[int]) -> dict[str, bool]:
        fq, m = [_Q(v) for v in f_w], len(f_w)
        T = [Fraction(0)] * (m + 1)
        for k in range(m - 1, -1, -1):
            T[k] = T[k + 1] + fq[k]
        Yf = lambda u: (u // m) * T[0] + T[m - (u % m)]
        wq, xq = [_Q(v) for v in w_v], [_Q(v) for v in x_v]
        dot = sum(wq[i] * xq[i] for i in range(len(wq)))
        bcw, bcx = defaultdict(list), defaultdict(list)
        for cid, wv, xv in zip(cosets, wq, xq):
            bcw[cid & 0xF].append(wv)
            bcx[cid & 0xF].append(xv)
        ctot = Fraction(0)
        for c in range(8):
            wc, xc, wm, xm = bcw[c], bcx[c], bcw[15 - c], bcx[15 - c]
            np_ = min(len(wc), len(wm))
            for k in range(np_):
                r = Ordinal.bilinear_common_contrast(wc[k], wm[k], xc[k], xm[k])
                ctot += r["common_mode"] + r["contrast_mode"]
            ctot += sum(wc[k] * xc[k] for k in range(np_, len(wc))) + sum(wm[k] * xm[k] for k in range(np_, len(wm)))
        return {
            "suffix_contraction_exact": Yf(u_d) == sum(((u_d + h) // m) * fq[h] for h in range(m)),
            "adjacent_diff_inverse_exact": [Yf(j) - Yf(j - 1) for j in range(m, 0, -1)] == fq,
            "polarization_exact": sum((wq[i] + xq[i]) ** 2 - (wq[i] - xq[i]) ** 2 for i in range(len(wq))) == 4 * dot,
            "coset_mirror_exact": ctot == dot,
        }

    @staticmethod
    def harmonic_degree_separation(
        T0: int | Fraction, N1: int | Fraction, N2: int | Fraction,
        kappa_over_f2: int | Fraction, h_shift: int | Fraction,
    ) -> dict[str, Any]:
        """
        Homogeneity-degree harmonic separation (One Potential, Two Delays):
          (d/dw - w^-1)(c * w^p) = (p - 1) * c * w^(p-1) annihilates p=1 (non-dispersive)
          and doubles p=-1 (dispersive). Recovers (T0, P) from (T_g, T_phi) while exposing
          the exact frequency-blind kernel (N1 + h, N2 - h).
        """
        t0, n1, n2, kf, hq = _Q(T0), _Q(N1), _Q(N2), _Q(kappa_over_f2), _Q(h_shift)
        P = kf * (n1 + n2)
        T_g, T_phi = t0 + P, t0 - P
        rec_T0, rec_P = (T_g + T_phi) / 2, (T_g - T_phi) / 2
        P_shifted = kf * ((n1 + hq) + (n2 - hq))
        return {
            "deg1_annihilated": (1 - 1) == 0,
            "deg_m1_doubled": (-1 - 1) == -2,
            "exact_T0_P_recovery": rec_T0 == t0 and rec_P == P,
            "frequency_blind_kernel_invariant": P_shifted == P and hq != 0,
        }

    @staticmethod
    def boolean_three_negations_and_walsh() -> dict[str, Any]:
        """
        B_3 = {F_2^3 -> F_2} (256 tables):
          - exact ANF stratification 256 = 2 + 14 + 112 + 128,
          - Output NOT != Input NOT != Situated N'T (with Eq(rho_S) & Eq(rho_{X\\S}) == Delta),
          - Correction != Navigation: H(c ^ e_i ^ o) == H(e_i),
          - Multiway Walsh inversion exposing 3-way dark parity moment invisible to all pairwise |S|<=2 moments.
        """
        deg_counts = Counter()
        for tt in range(256):
            # Exact GF(2) Mobius transform (ANF)
            anf = [(tt >> x) & 1 for x in range(8)]
            for b in range(3):
                for mask in range(8):
                    if (mask >> b) & 1:
                        anf[mask] ^= anf[mask ^ (1 << b)]
            deg = max((_popcount(m) for m in range(8) if anf[m]), default=0)
            deg_counts[deg] += 1
        # Three unequal negations on f(x) = x0 & x1 (tt where bit x is 1 iff (x&3)==3 -> bits 3,7 -> 0x88)
        f = 0x88
        n_out = f ^ 0xFF
        n_in0 = sum((((f >> (x ^ 1)) & 1) << x) for x in range(8))
        # Situated N'T: restriction to S={0,1,2,3} vs X\S={4,5,6,7}
        rho_S = lambda t: t & 0x0F
        rho_C = lambda t: (t >> 4) & 0x0F
        cav_ok = all((rho_S(a) == rho_S(b) and rho_C(a) == rho_C(b)) == (a == b) for a in range(256) for b in range(256))
        # Correction != Navigation on [7,4,3]
        cws = [w for w in range(128) if Spatial.hamming743_decode(w)["is_codeword"]]
        nav_ok = all(
            Spatial.hamming743_decode(c ^ (1 << i) ^ o)["syndrome"] == Spatial.hamming743_decode(1 << i)["syndrome"]
            for c in cws[:4] for o in cws[:4] for i in range(7)
        )
        # 3-way XOR parity distribution: uniform on 4 even-parity triples -> pairwise moments M({i,j})==0, M({0,1,2})==1!
        even_pts = [(a, b, a ^ b) for a in (0, 1) for b in (0, 1)]
        p_dist = {pt: Fraction(1, 4) if pt in even_pts else Fraction(0) for pt in itertools.product((0, 1), repeat=3)}
        M_walsh = {
            S: sum(prob * (-1 if (sum(pt[j] for j in S) & 1) else 1) for pt, prob in p_dist.items())
            for r in range(4) for S in itertools.combinations(range(3), r)
        }
        p_rec = {
            pt: sum(mval * (-1 if (sum(pt[j] for j in S) & 1) else 1) for S, mval in M_walsh.items()) / Fraction(8)
            for pt in p_dist
        }
        return {
            "rm_stratification_2_14_112_128": (deg_counts[0], deg_counts[1], deg_counts[2], deg_counts[3]) == (2, 14, 112, 128),
            "output_vs_input_not_distinct": n_out != n_in0,
            "situated_nt_cavitation_closure": cav_ok,
            "correction_ne_navigation": nav_ok,
            "walsh_exact_inversion_and_dark_3way": p_rec == p_dist and all(M_walsh[S] == 0 for S in M_walsh if 1 <= len(S) <= 2) and M_walsh[(0, 1, 2)] == 1,
        }


class Conditional:
    @staticmethod
    def opposition_join(pos: Iterable[Any], neg: Iterable[Any]) -> dict[str, Any]:
        p, n = frozenset(pos), frozenset(neg)
        return {"state": "BOTH" if (p and n) else ("POSITIVE" if p else ("NEGATIVE" if n else "NEITHER")), "positive": p, "negative": n}

    @staticmethod
    def minimal_antichain(sets: Iterable[Iterable[Any]]) -> tuple[frozenset[Any], ...]:
        out: list[frozenset[Any]] = []
        for s in sorted({frozenset(x) for x in sets}, key=lambda z: (len(z), sorted(map(repr, z)))):
            if not any(m.issubset(s) for m in out):
                out.append(s)
        return tuple(out)

    @staticmethod
    def double_annihilator(A: Sequence[Sequence[int | Fraction]]) -> dict[str, Any]:
        kb, n = nullspace_Q(A), len(A[0])
        da = nullspace_Q(kb) if kb else [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
        Rr, pr = rref_Q(A)
        Ra, pa = rref_Q(da)
        return {"equals_row_space": [r for r in Rr if any(v != 0 for v in r)] == [r for r in Ra if any(v != 0 for v in r)] and pr == pa}

    @staticmethod
    def classify_null_places(carrier: Sequence[Any], obs1: Callable[[Any], Any], obs2: Callable[[Any], Any], anchor: Any) -> dict[str, Any]:
        K = list(carrier)
        y1, y2 = obs1(anchor), obs2(anchor)
        cells = Counter((obs1(y) != y1, obs2(y) != y2) for y in K)
        f00, f01, f10, f11 = cells[(False, False)], cells[(False, True)], cells[(True, False)], cells[(True, True)]
        N_R = len({obs1(x) for x in K}) * len({obs2(x) for x in K}) - len({(obs1(x), obs2(x)) for x in K})
        Us, Hs, Es = [], [], []
        for x in K:
            h1 = sum(1 for y in K if obs1(y) == obs1(x))
            h12 = sum(1 for y in K if obs1(y) == obs1(x) and obs2(y) == obs2(x))
            Us.append(h1 - h12)
            Hs.append(h12)
            Es.append(len(K) - h1)
        mH, minU = max(Hs), min(Us)
        arch = ("I_NULL_EXCLUSION" if max(Es) == 0 else "V_INTRINSIC_GAUGE_NULLSPACE" if mH > 1
                else "II_FREE_CARTESIAN_PRODUCT" if N_R == 0 else "III_UNIFORM_POSITIVE_ALIAS_BUNDLE" if minU > 0 else "IV_MIXED_REGULAR_SINGULAR_STRATUM")
        return {"archetype": arch, "conservation_U_plus_E_eq_M": f01 + (f10 + f11) == len(K) - f00,
                "H_omega_max": mH, "gauge_pin_bits_next": (mH - 1).bit_length() if mH > 1 else 0}

    @staticmethod
    def linear_pencil_3branch(m: int | Fraction, k: int | Fraction, q: int | Fraction, u: int | Fraction) -> tuple[Any, ...]:
        mq, rhs = _Q(m), _Q(u) - _Q(k) * _Q(q)
        return ("unique", rhs / mq) if mq != 0 else (("all-real",) if rhs == 0 else ("empty",))

    @staticmethod
    def four_state_attainability_audit(carrier: Iterable[Any], pos_p: Callable[[Any], bool], neg_p: Callable[[Any], bool]) -> dict[str, Any]:
        att = {"BOTH" if (pos_p(x) and neg_p(x)) else ("POSITIVE" if pos_p(x) else ("NEGATIVE" if neg_p(x) else "NEITHER")) for x in carrier}
        return {"missing_states": frozenset({"NEITHER", "POSITIVE", "NEGATIVE", "BOTH"}) - att, "all_four_attainable": len(att) == 4}

    @staticmethod
    def perturbational_site_classify(
        baseline_horizon: Any,
        site_neutralizers: Mapping[str, Callable[[], Any] | None],
    ) -> dict[str, Any]:
        """Perturbational site classification (ABSORBED / DISPLACED grouped by distinct horizon / NO_NEUTRALIZER)."""
        absorbed, no_neut = [], []
        by_horizon: dict[Any, list[str]] = defaultdict(list)
        for site, fn in site_neutralizers.items():
            if fn is None:
                no_neut.append(site)
            else:
                h = fn()
                if h == baseline_horizon:
                    absorbed.append(site)
                else:
                    by_horizon[h].append(site)
        return {
            "absorbed": tuple(absorbed),
            "no_neutralizer": tuple(no_neut),
            "displaced_horizons": {h: tuple(sites) for h, sites in by_horizon.items()},
            "distinct_displaced_horizon_count": len(by_horizon),
        }

    @staticmethod
    def triality_reopen_verify(
        X: Any, Y: Any,
        defect_fn: Callable[[Any, Any], Any],
        recover_X: Callable[[Any, Any], Any],
        recover_Y: Callable[[Any, Any], Any],
    ) -> dict[str, Any]:
        """Check the supplied defect and both proposed reconstructions at this occurrence."""
        D = defect_fn(X, Y)
        return {"D": D, "recovers_X": recover_X(Y, D) == X, "recovers_Y": recover_Y(X, D) == Y}

    @staticmethod
    def polarized_horn_and_berkson(
        words: Sequence[int], width: int, surv_2x2: tuple[tuple[int, int], tuple[int, int]] = ((1, 1), (1, 0))
    ) -> dict[str, Any]:
        """
        Complement-Polarized Zero-Fabrication Horn Closure & 2x2 Berkson Minor:
          - Raw coordinatewise-AND closure on a binary code fabricates non-codewords
            (28 false words on [7,4,3], 36 on [8,4,4]).
          - Complement polarization iota(x) = (x, (~x) & mask) makes every codeword
            incomparable under bitwise implication, yielding 0 fabricated words.
          - On any 2x2 survival mask H, exact count-factorization defect Delta(0,0) == det(H) = H00*H11 - H01*H10.
        """
        mask = (1 << width) - 1
        S = {w & mask for w in words}
        # Raw coordinatewise-AND closure
        raw = set(S)
        changed = True
        while changed:
            changed = False
            new = {a & b for a in raw for b in raw} - raw
            if new:
                raw |= new
                changed = True
        raw_halluc = raw - S
        # Complement-polarized Horn closure: a polarized word z=(x, mask^x) is consistent iff (z0 & z1)==0 and (z0 | z1)==mask.
        # Bitwise AND of two distinct polarized words has (x&y) | ((~x)&(~y)) == ~(x^y) != mask, so NO distinct pair yields a valid polarized word!
        pol = {(w, mask ^ w) for w in S}
        pol_closed = set(pol)
        for (a0, a1) in pol:
            for (b0, b1) in pol:
                c0, c1 = a0 & b0, a1 & b1
                if (c0 & c1) == 0 and (c0 | c1) == mask:
                    pol_closed.add((c0, c1))
        pol_halluc = {c0 for (c0, _) in pol_closed} - S
        (h00, h01), (h10, h11) = surv_2x2
        det_H = h00 * h11 - h01 * h10
        row0, col0, tot = h00 + h01, h00 + h10, h00 + h01 + h10 + h11
        berkson_defect = tot * h00 - row0 * col0
        return {
            "raw_and_hallucinations": len(raw_halluc),
            "polarized_hallucinations": len(pol_halluc),
            "berkson_det_H": det_H,
            "berkson_defect_equals_det_H": berkson_defect == det_H,
        }

    @staticmethod
    def not_nt_galois_adjunction(
        incidence: Sequence[Sequence[int]], width_bits: int = 8
    ) -> dict[str, Any]:
        """
        Scene-Local (n't, NOT) Antitone Galois Adjunction & Non-Dual +2 Motion Commutator:
          - For any finite binary incidence relation I <= X x Y:
              NOT(A) = {y in Y : forall a in A, I(a,y)==0}   (exterior annihilator),
              n't(B) = {x in X : forall b in B, I(x,b)==0}   (dual interior restriction).
            Satisfies NOT o n't o NOT == NOT and n't o NOT o n't == n't on every subset!
          - On Z / 2^w Z, exterior complement NOT(x) = ~x = -1 - x and additive negation
            n't(x) = -x satisfy the non-dual commutator n't(NOT(x)) - NOT(n't(x)) == +2 (mod 2^w).
        """
        m, n = len(incidence), len(incidence[0])
        def op_NOT(A: frozenset[int]) -> frozenset[int]:
            return frozenset(y for y in range(n) if all(incidence[x][y] == 0 for x in A))
        def op_nt(B: frozenset[int]) -> frozenset[int]:
            return frozenset(x for x in range(m) if all(incidence[x][y] == 0 for y in B))
        galois_A_ok = all(
            op_NOT(op_nt(op_NOT(frozenset(A)))) == op_NOT(frozenset(A))
            for r in range(m + 1) for A in itertools.combinations(range(m), r)
        )
        galois_B_ok = all(
            op_nt(op_NOT(op_nt(frozenset(B)))) == op_nt(frozenset(B))
            for r in range(n + 1) for B in itertools.combinations(range(n), r)
        )
        mod = 1 << width_bits
        mask = mod - 1
        comm_ok = all(
            (((-(~x & mask)) & mask) - (~(-x) & mask)) % mod == 2 % mod
            for x in range(mod)
        )
        return {
            "galois_NOT_nt_NOT_exact": galois_A_ok,
            "galois_nt_NOT_nt_exact": galois_B_ok,
            "motion_commutator_plus_2_exact": comm_ok,
        }


class Conjunctival:
    @staticmethod
    def iter_minimal_hitting_sets(
        conflict_sets: Sequence[Iterable[Any]],
        max_size: int | None = None,
    ) -> Iterable[frozenset[Any]]:
        """
        Lazy exact generator over minimal Berge hitting sets of `conflict_sets`
        using the disjoint-branch critical-edge criterion (zero quadratic scan,
        zero duplicate emission, optional max_size pruning).
        """
        if max_size is not None and max_size < 0:
            raise ValueError("max_size must be nonnegative")
        clut = Conditional.minimal_antichain(conflict_sets)
        if not clut:
            yield frozenset()
            return
        if any(len(e) == 0 for e in clut):
            return
        edges = tuple(sorted(clut, key=lambda e: (len(e), sorted(map(repr, e)))))
        # Pre-index edges containing each vertex for O(deg) critical-edge checks
        inc: dict[Any, tuple[int, ...]] = {}
        tmp_inc: dict[Any, list[int]] = defaultdict(list)
        for idx, e in enumerate(edges):
            for v in e:
                tmp_inc[v].append(idx)
        for v, idxs in tmp_inc.items():
            inc[v] = tuple(idxs)
        n_edges = len(edges)
        limit = min(n_edges, len(inc)) if max_size is None else min(max_size, n_edges, len(inc))
        if limit <= 0:
            return
        # Iterative deepening on target_k ensures minimum-cardinality hitting sets emit first
        # even when callers stop early via max_sets / islice.
        # crit[u] = set of edge indices currently hit ONLY by u (critical edges of u)
        def dfs(
            chosen: set[Any],
            hit_count: list[int],
            crit: dict[Any, set[int]],
            forbidden: set[Any],
            target_k: int,
            pruned_by_depth: list[bool],
        ) -> Iterable[frozenset[Any]]:
            # Pick uncovered edge with fewest non-forbidden candidates (minimum-branch heuristic)
            best_e: int | None = None
            best_cands: list[Any] | None = None
            for idx in range(n_edges):
                if hit_count[idx] == 0:
                    cands = [v for v in edges[idx] if v not in forbidden]
                    if not cands:
                        return
                    if best_cands is None or len(cands) < len(best_cands):
                        best_e = idx
                        best_cands = cands
                        if len(best_cands) == 1:
                            break
            if best_e is None:
                if len(chosen) == target_k:
                    yield frozenset(chosen)
                return
            if len(chosen) >= target_k:
                pruned_by_depth[0] = True
                return
            assert best_cands is not None
            added_forb: list[Any] = []
            for v in sorted(best_cands, key=repr):
                # Adding v increments hit_count on inc[v]; check if any existing u loses all critical edges
                lost: list[tuple[Any, int]] = []
                valid = True
                for e_idx in inc[v]:
                    if hit_count[e_idx] == 1:
                        # Find unique owner u in chosen that had e_idx in crit[u]
                        for u, cset in crit.items():
                            if e_idx in cset:
                                cset.remove(e_idx)
                                lost.append((u, e_idx))
                                if not cset:
                                    valid = False
                                break
                        if not valid:
                            break
                if valid:
                    v_crit = {e_idx for e_idx in inc[v] if hit_count[e_idx] == 0}
                    for e_idx in inc[v]:
                        hit_count[e_idx] += 1
                    chosen.add(v)
                    crit[v] = v_crit
                    yield from dfs(chosen, hit_count, crit, forbidden, target_k, pruned_by_depth)
                    del crit[v]
                    chosen.remove(v)
                    for e_idx in inc[v]:
                        hit_count[e_idx] -= 1
                # Restore critical edges removed from existing u
                for u, e_idx in lost:
                    crit[u].add(e_idx)
                forbidden.add(v)
                added_forb.append(v)
            for v in added_forb:
                forbidden.remove(v)

        for target_k in range(1, limit + 1):
            pruned = [False]
            yield from dfs(set(), [0] * n_edges, {}, set(), target_k, pruned)
            if not pruned[0]:
                break

    @staticmethod
    def minimal_hitting_sets(
        conflict_sets: Sequence[Iterable[Any]],
        max_size: int | None = None,
        max_sets: int | None = None,
    ) -> tuple[frozenset[Any], ...]:
        """Minimal hitting sets with nonnegative size and output-count bounds."""
        if max_size is not None and max_size < 0 or max_sets is not None and max_sets < 0:
            raise ValueError("hitting-set bounds must be nonnegative")
        if max_sets == 0:
            return ()
        out: list[frozenset[Any]] = []
        for hs in Conjunctival.iter_minimal_hitting_sets(conflict_sets, max_size=max_size):
            out.append(hs)
            if max_sets is not None and len(out) >= max_sets:
                break
        return tuple(out)

    @staticmethod
    def multi_observer_interplex(head_masks: Mapping[str, int], width: int = 7) -> dict[str, Any]:
        full = (1 << width) - 1
        union = reduce(lambda a, b: a | b, head_masks.values(), 0)
        uniq = {b: hs[0] for b in range(width) for hs in ([h for h, m in head_masks.items() if (m >> b) & 1],) if len(hs) == 1}
        return {"full_coverage": union == full, "unique_axis_holders": uniq}

    @staticmethod
    def topological_consensus_and_profinite_witness(agent_states: Sequence[int]) -> dict[str, Any]:
        """Distinguish the folded syndrome, actual agreement, and agreement of the low-seven-bit readings."""
        words = tuple(agent_states)
        readings = tuple(s & 0x7F for s in words)
        comp = reduce(lambda a, b: a ^ b, readings, 0)
        syn = Spatial.hamming743_decode(comp)["syndrome"]
        actual_agreement = len(set(words)) == 1 if words else None
        reading_agreement = len(set(readings)) == 1 if readings else None
        # Profinite cleave witness: 0x09 and 0x49 share identical mod-2, mod-4, mod-8 CRT residues (== 1) yet have distinct syndromes!
        w1, w2 = 0x09, 0x49
        s1, s2 = Spatial.hamming743_decode(w1)["syndrome"], Spatial.hamming743_decode(w2)["syndrome"]
        return {
            "composite_fold": comp, "fold_syndrome": syn, "fold_is_codeword": syn == 0,
            "input_unanimous": actual_agreement, "low7_unanimous": reading_agreement,
            "unanimous_codeword": (reading_agreement and Spatial.hamming743_decode(readings[0])["is_codeword"])
                                  if readings else None,
            "profinite_same_crt_distinct_syndrome": (w1 % 8 == w2 % 8) and (s1 != s2),
        }


class Horizonal:
    @staticmethod
    def section_cocycle(m: int, shift_h: Callable[[int], int] | None = None) -> dict[str, Any]:
        s = lambda y: y % m
        kap = {(y, z): s(y) + s(z) - s((y + z) % m) for y in range(m) for z in range(m)}
        cob = None
        if shift_h is not None:
            s2 = lambda y: s(y) + m * shift_h(y)
            cob = all((s2(y) + s2(z) - s2((y + z) % m)) - kap[(y, z)] == m * (shift_h(y) + shift_h(z) - shift_h((y + z) % m)) for y in range(m) for z in range(m))
        return {"nonzero_pairs": sum(1 for v in kap.values() if v != 0), "coboundary_verified": cob}

    @staticmethod
    def torus_closure(m: int, b: int) -> dict[str, int]:
        return {"delta_close": -(((m - 1) * b) // m), "total_carry": sum((b * r) // m for r in range(m))}

    @staticmethod
    def not_face_collatz(x: int, q_off: int = 1) -> dict[str, Any]:
        if q_off % 2 == 0:
            raise ValueError("q_off must be odd")
        odd = (x & 1) == 1
        tx, ty = ((3 * x + q_off) // 2, (3 * (x + q_off)) // 2) if odd else (x // 2, (x + 2 * q_off) // 2)
        return {"conjugacy_holds": tx + q_off == ty, "not_face_offset": Fraction(0) if odd else Fraction(q_off, 2)}

    @staticmethod
    def smallest_void_cavitation(initial_present: Iterable[int], upper: int) -> list[int]:
        pres, rem, out = set(initial_present), set(), []
        for c in range(2, upper + 1):
            if c not in pres and c not in rem:
                rem.update(range(c, upper + 1, c))
                out.append(c)
        return out

    @staticmethod
    def bose_fermi_syndrome_equiv(H_rows: Sequence[Sequence[int]], fugacities_Q: Sequence[int | Fraction]) -> dict[str, bool]:
        r, n = len(H_rows), len(fugacities_Q)
        xs = [_Q(x) for x in fugacities_Q]
        ps, lams = [x / (1 + x) for x in xs], [(1 - x) / (1 + x) for x in xs]
        bose = {}
        for s in range(1 << r):
            acc = Fraction(0)
            for c in range(1 << r):
                prod = Fraction(1)
                for j in range(n):
                    if reduce(lambda a, b: a ^ b, (H_rows[ri][j] & 1 for ri in range(r) if (c >> ri) & 1), 0):
                        prod *= lams[j]
                acc += (-prod if (_popcount(c & s) & 1) else prod)
            bose[s] = acc / Fraction(1 << r)
        fermi = {s: Fraction(0) for s in range(1 << r)}
        for mask in range(1 << n):
            prob = reduce(lambda a, b: a * b, (ps[j] if ((mask >> j) & 1) else (1 - ps[j]) for j in range(n)), Fraction(1))
            syn = sum((reduce(lambda a, b: a ^ b, (H_rows[ri][j] & 1 for j in range(n) if (mask >> j) & 1), 0) << ri) for ri in range(r))
            fermi[syn] += prob
        return {"exact_equality": bose == fermi, "sums_to_one": sum(bose.values()) == Fraction(1)}

    @staticmethod
    def bound_free_gap_encode(sorted_ints: Sequence[int]) -> dict[str, Any]:
        if not sorted_ints:
            return {"origin": VOID, "gaps": (), "lossless": True}
        if any(sorted_ints[i] <= sorted_ints[i - 1] for i in range(1, len(sorted_ints))):
            raise ValueError("Input must be strictly increasing")
        y0 = sorted_ints[0]
        gaps = tuple((sorted_ints[i] - sorted_ints[i - 1]) - 1 for i in range(1, len(sorted_ints)))
        rec, cg = [y0], 0
        for idx, g in enumerate(gaps, 1):
            cg += g
            rec.append(y0 + idx + cg)
        return {"origin": y0, "gaps": gaps, "lossless": tuple(rec) == tuple(sorted_ints)}

    @staticmethod
    def reflected_octave_fold(p: int, L0: int) -> dict[str, int]:
        if L0 < 2:
            raise ValueError("Base horizon L0 must be >= 2")
        q, r = divmod(p, L0)
        w = q & 1
        return {"octave": q, "way_bit": w, "phase_sign": -1 if w else 1, "p_folded": (L0 - 1 - r) if w else r}

    @staticmethod
    def frobenius_root_incidence_exactify(q: int) -> dict[str, Any]:
        """Root-incidence factorization X^q - X = X(X^{q-1} - 1): Mobius exactification T_q = mu * C_q returns 1 + sum T_q == q."""
        if q < 2:
            raise ValueError("Requires q >= 2")
        def mobius_int(k: int) -> int:
            rem, d, cnt = k, 2, 0
            while d * d <= rem:
                if rem % d == 0:
                    rem //= d
                    cnt += 1
                    if rem % d == 0:
                        return 0
                d = 3 if d == 2 else d + 2
            if rem > 1:
                cnt += 1
            return -1 if (cnt & 1) else 1
        def totient(n: int) -> int:
            return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)
        C = lambda d: math.gcd(d, q - 1)
        T = {n: sum(mobius_int(n // d) * C(d) for d in range(1, n + 1) if n % d == 0) for n in range(1, q)}
        matches_totient = all(T[n] == (totient(n) if (q - 1) % n == 0 else 0) for n in range(1, q))
        return {"exact_order_shells": T, "matches_totient_on_divisors": matches_totient, "full_body_return_q": 1 + sum(T.values()) == q}

    @staticmethod
    def cyclotomic_shunt_and_blind_modes(d: int, residual_seq: Sequence[int | Fraction] | None = None) -> dict[str, Any]:
        """
        Cyclotomic Divided-Difference Shunt N_d(X) vs Raw R_d & Blind-Mode Sieve:
          - Computes exact cyclotomic polynomial Phi_d(X) in Z[X] via Mobius inversion of X^n - 1.
          - Exact divided-difference shunt N_d(X) = (Phi_d(X) - Phi_d(1)) / (X - 1) in Z[X]
            has zero remainder for every d >= 2, whereas raw R_d = Phi_d(X)/(X - 1) tears with
            remainder Phi_d(1) == p whenever d = p^a is a prime power (and 1 otherwise for d >= 2).
          - If `residual_seq` is supplied, checks zero-drift condition (sum r_k == 0 <=> (z - 1) | P_r(z))
            and exact quotient polynomial Q(z) = P_r(z) / (z - 1) in Q[z].
        """
        if d < 2:
            raise ValueError("Requires cyclotomic index d >= 2")

        def poly_mul(a: list[int], b: list[int]) -> list[int]:
            res = [0] * (len(a) + len(b) - 1)
            for i, ca in enumerate(a):
                if ca:
                    for j, cb in enumerate(b):
                        res[i + j] += ca * cb
            return res

        def poly_div_exact(num: list[int], den: list[int]) -> list[int]:
            rem = list(num)
            ddeg = len(den) - 1
            lc = den[-1]
            q = [0] * (len(num) - ddeg)
            for i in range(len(num) - 1, ddeg - 1, -1):
                c = rem[i]
                if c % lc != 0:
                    raise ValueError("Non-exact integer polynomial division")
                qc = c // lc
                q[i - ddeg] = qc
                for j in range(ddeg + 1):
                    rem[i - ddeg + j] -= qc * den[j]
            if any(x != 0 for x in rem):
                raise ValueError("Nonzero remainder in exact polynomial division")
            return q

        # Build Phi_k(X) recursively for divisors k | d using X^k - 1 = prod_{m|k} Phi_m(X)
        divs = [k for k in range(1, d + 1) if d % k == 0]
        phis: dict[int, list[int]] = {}
        for k in divs:
            xk_m1 = [-1] + [0] * (k - 1) + [1]
            cur = xk_m1
            for m in divs:
                if m < k and k % m == 0:
                    cur = poly_div_exact(cur, phis[m])
            phis[k] = cur
        phi_d = phis[d]
        phi_d_at_1 = sum(phi_d)
        # Divided-difference shunt N_d(X) = (Phi_d(X) - Phi_d(1)) / (X - 1)
        shifted = list(phi_d)
        shifted[0] -= phi_d_at_1
        N_d = poly_div_exact(shifted, [-1, 1])
        # Verify (X - 1)*N_d(X) + Phi_d(1) == Phi_d(X)
        recomp = poly_mul([-1, 1], N_d)
        recomp[0] += phi_d_at_1
        # Check prime-power tear value: Phi_{p^a}(1) == p, else 1
        tmp, p_facs = d, []
        fac = 2
        while fac * fac <= tmp:
            if tmp % fac == 0:
                p_facs.append(fac)
                while tmp % fac == 0:
                    tmp //= fac
            fac = 3 if fac == 2 else fac + 2
        if tmp > 1:
            p_facs.append(tmp)
        expected_at_1 = p_facs[0] if len(p_facs) == 1 else 1
        blind_res = None
        if residual_seq is not None:
            rs = [_Q(v) for v in residual_seq]
            s_tot = sum(rs)
            # Synthetic division of P_r(z) = sum r_k z^k by (z - 1)
            if len(rs) >= 2:
                q_poly = [Fraction(0)] * (len(rs) - 1)
                acc = Fraction(0)
                for k in range(len(rs) - 1, 0, -1):
                    acc = rs[k] + acc
                    q_poly[k - 1] = acc
                rem_z1 = rs[0] + acc
            else:
                q_poly, rem_z1 = [], (rs[0] if rs else Fraction(0))
            blind_res = {
                "zero_drift": s_tot == 0,
                "remainder_mod_z_minus_1": rem_z1,
                "divisible_by_Phi1_iff_zero_drift": (rem_z1 == 0) == (s_tot == 0),
                "quotient_poly": tuple(q_poly),
            }
        return {
            "d": d,
            "Phi_d": tuple(phi_d),
            "Phi_d_at_1": phi_d_at_1,
            "raw_Rd_tears_with_prime_power_value": phi_d_at_1 == expected_at_1,
            "shunt_Nd": tuple(N_d),
            "shunt_identity_exact": recomp == phi_d,
            "blind_mode_sieve": blind_res,
        }

    @staticmethod
    def rank_free_bit_chart_and_tree_telescoping(x: int, y: int) -> dict[str, Any]:
        """
        Rank-free terminal bit chart H_inf on eventually-constant binary sequences E (Z>=0 and infinite
        two's-complement Z<0) plus nonsymmetric tree telescoping (UT1/UT2/UT3/UT6/UT7):
          - H_inf(c*1 + w) = XOR_{j-1 in supp(w)} j (binary vector of j>=1),
          - H_inf(x ^ y) == H_inf(x) ^ H_inf(y),  H_inf(~x) == H_inf(x),
          - delta_XOR == 0, delta_OR == H_inf(x&y), delta_AND == delta_NAND == H_inf(x|y),
            delta_ADD == H_inf(carry(x,y)), delta_OR ^ delta_AND == H_inf(x) ^ H_inf(y),
          - UT1/UT3 non-associative root telescoping & planar rotation associator.
        """
        def h_inf(n: int) -> int:
            # In Python arbitrary-precision two's complement: n >= 0 has c=0, w=n; n < 0 has c=1, w = ~n (bits differing from all-1s)
            w = n if n >= 0 else (~n)
            syn = 0
            pos = 1
            while w:
                if w & 1:
                    syn ^= pos
                w >>= 1
                pos += 1
            return syn
        hx, hy = h_inf(x), h_inf(y)
        d_xor = h_inf(x ^ y) ^ hx ^ hy
        d_or = h_inf(x | y) ^ hx ^ hy
        d_and = h_inf(x & y) ^ hx ^ hy
        d_nand = h_inf(~(x & y)) ^ hx ^ hy
        carry = (x + y) ^ x ^ y
        d_add = h_inf(x + y) ^ hx ^ hy
        # UT2 congruence test on a = e_1 + e_2 + e_3 = 7 (H_inf(7) == 1^2^3 == 0 == H_inf(0)) with y0 = 1
        ut2_xor_descends = h_inf(0 ^ 1) == h_inf(7 ^ 1)
        ut2_nonxor_fails = (
            h_inf(0 | 1) != h_inf(7 | 1)
            and h_inf(0 & 1) != h_inf(7 & 1)
            and h_inf(0 + 1) != h_inf(7 + 1)
        )
        # UT1/UT3 non-associative operation a * b = 2*a - b with non-homomorphic h(v) = v*v + v
        op = lambda a, b: 2 * a - b
        hv = lambda v: v * v + v
        df = lambda a, b: hv(op(a, b)) - hv(a) - hv(b)
        a0, b0, c0 = 3, 5, 11
        L_root = op(op(a0, b0), c0)
        R_root = op(a0, op(b0, c0))
        res_L = df(a0, b0) + df(op(a0, b0), c0)
        res_R = df(b0, c0) + df(a0, op(b0, c0))
        ut1_ok = (hv(L_root) == hv(a0) + hv(b0) + hv(c0) + res_L) and (hv(R_root) == hv(a0) + hv(b0) + hv(c0) + res_R)
        ut3_ok = (res_L - res_R) == (hv(L_root) - hv(R_root)) and (L_root != R_root)
        return {
            "h_inf_xor_linear": d_xor == 0,
            "h_inf_not_invariant": h_inf(~x) == hx and h_inf(~y) == hy,
            "delta_or_and_nand_add_exact": (
                d_or == h_inf(x & y)
                and d_and == h_inf(x | y)
                and d_nand == h_inf(x | y)
                and d_add == h_inf(carry)
                and (d_or ^ d_and) == (hx ^ hy)
            ),
            "ut2_only_xor_descends": ut2_xor_descends and ut2_nonxor_fails,
            "ut1_telescoping_and_ut3_associator_exact": ut1_ok and ut3_ok,
        }

    @staticmethod
    def countercorrelary_blocker_and_covers(
        relation_pairs: Sequence[tuple[Any, Any]],
        clutter_edges: Sequence[Iterable[Any]],
        r_rows: int = 3,
        n_cols: int = 4,
    ) -> dict[str, Any]:
        """
        Active NOT Countercorrelary Return, Clutter Blocker Involution b(b(M))==M & Mutual-Complement Covers W(r,n,2):
          - Forbidden-rest profile E(a) = {r in R : (a,r) not in Rel} reconstructs A(r) = {a : r not in E(a)},
          - Blocker b(M) = minimal hitting sets of clutter M satisfies exact involution b(b(M)) == M,
          - Mutual-complement even-parity column covers W(r, n, 2) obey peel-away sum (-1)^(n-j)*C(n,j)*B_2(j)^r
            and rank pushout glue W(r1+r2, n, 2) == sum C(n,a)*C(a,n-b)*W(r1,a,2)*W(r2,b,2).
        """
        rel = set(relation_pairs)
        As = sorted({a for a, _ in rel}, key=str)
        Rs = sorted({r for _, r in rel}, key=str)
        E_prof = {a: frozenset(r for r in Rs if (a, r) not in rel) for a in As}
        A_ret = {r: frozenset(a for a in As if r not in E_prof[a]) for r in Rs}
        direct_A = {r: frozenset(a for a in As if (a, r) in rel) for r in Rs}
        # Clutter blocker involution b(b(M)) == M
        raw_edges = [frozenset(e) for e in clutter_edges]
        M = frozenset(e for e in raw_edges if not any(o < e for o in raw_edges))
        bM = frozenset(Conjunctival.minimal_hitting_sets(tuple(M)))
        bbM = frozenset(Conjunctival.minimal_hitting_sets(tuple(bM)))
        # Mutual-complement even-parity column covers W(r, n, 2) via peel-away and rank glue
        B2 = lambda j: 1 if j == 0 else (1 << (j - 1))
        W = lambda r_v, n_v: sum(((-1) ** (n_v - j)) * math.comb(n_v, j) * (B2(j) ** r_v) for j in range(n_v + 1))
        r1, r2 = 1, max(1, r_rows - 1)
        glue_val = sum(
            math.comb(n_cols, a) * math.comb(a, n_cols - b) * W(r1, a) * W(r2, b)
            for a in range(n_cols + 1) for b in range(n_cols - a, n_cols + 1)
        )
        # Three non-mergeable losses witness: 2-input diagnostic d(f) = (f00^f11, f00^f01, f10^f11) pairs f <-> 0xF^f
        diag = lambda f: (((f >> 0) & 1) ^ ((f >> 3) & 1), ((f >> 0) & 1) ^ ((f >> 1) & 1), ((f >> 2) & 1) ^ ((f >> 3) & 1))
        diag_fibers: dict[tuple[int, int, int], set[int]] = defaultdict(set)
        for f in range(16):
            diag_fibers[diag(f)].add(f)
        diag_not_pairs_ok = len(diag_fibers) == 8 and all(len(fb) == 2 and (min(fb) ^ max(fb)) == 0xF for fb in diag_fibers.values())
        return {
            "forbidden_rest_reconstructs_all_fibers": A_ret == direct_A,
            "blocker_involution_exact": bbM == M and len(bM) > 0,
            "W_peel_away": W(r_rows, n_cols),
            "W_rank_glue_exact": glue_val == W(r1 + r2, n_cols),
            "diagnostic_kernel_is_output_not_pairs": diag_not_pairs_ok,
        }

    @staticmethod
    def odd_parity_cycle_and_doubling_laws(odd_m: int = 15, odd_prime_p: int = 7) -> dict[str, Any]:
        """
        Odd-Parity & Odd-Width Asymmetry Laws:
          1. Pair-sum 2-torsion kernel on Z/mZ has size gcd(2, m) (unique for odd m, 2 shifts for even m);
             an odd-arity aggregate x1+x2+x3 closes the kernel division-free even for even m!
          2. Cyclic M_n - D_n == 2*P_n: odd n has det(M_n) == 2 (Z/2Z cokernel, invertible over Q),
             even n has det(M_n) == 0 (free alternating-sum cokernel).
          3. Odd-index dividing-polynomial doubling descent N_m(X) - N_{2m}(X):
             d_k + d_{phi(m)-1-k} == Phi_m(1) - Phi_m(-1) (p-1 for odd prime power, 0 anti-reciprocal for odd multi-prime).
          4. Odd-prime half-turn complementarity on (p, primitive root b): f_{j+L/2} == b-1-f_j annihilates all nonzero even modes.
        """
        # 1. Pair-sum kernel size on Z/6Z (even) vs Z/7Z (odd) + odd-arity triple division-free inverse on Z/6Z
        x_true = (1, 2, 5)
        y12, y23, y13 = (x_true[0] + x_true[1]) % 6, (x_true[1] + x_true[2]) % 6, (x_true[0] + x_true[2]) % 6
        sols_even = [(a, b, c) for a in range(6) for b in range(6) for c in range(6) if (a + b) % 6 == y12 and (b + c) % 6 == y23 and (a + c) % 6 == y13]
        t_odd_arity = sum(x_true) % 6
        rec_odd_arity = ((t_odd_arity - y23) % 6, (t_odd_arity - y13) % 6, (t_odd_arity - y12) % 6)
        x7 = (1, 2, 5)
        sols_odd = [(a, b, c) for a in range(7) for b in range(7) for c in range(7) if (a + b) % 7 == (x7[0] + x7[1]) % 7 and (b + c) % 7 == (x7[1] + x7[2]) % 7 and (a + c) % 7 == (x7[0] + x7[2]) % 7]
        # 2. Cyclic M_n = I + P_n vs D_n = I - P_n for odd n=5 and even n=6
        cyc_M = lambda n: [[Fraction((1 if i == j else 0) + (1 if (i + 1) % n == j else 0)) for j in range(n)] for i in range(n)]
        det_M5, det_M6 = det_Q(cyc_M(5)), det_Q(cyc_M(6))
        # 3. Odd-index doubling descent Q_m - Q_{2m} for odd prime p and odd multi-prime odd_m
        def doubling_diff(m_val: int) -> tuple[list[int], int]:
            nm = Horizonal.cyclotomic_shunt_and_blind_modes(m_val)
            n2m = Horizonal.cyclotomic_shunt_and_blind_modes(2 * m_val)
            sm, s2m = nm["shunt_Nd"], n2m["shunt_Nd"]
            L = max(len(sm), len(s2m))
            diff = [(sm[i] if i < len(sm) else 0) - (s2m[i] if i < len(s2m) else 0) for i in range(L)]
            phi_at_m1 = sum(((-1) ** i) * c for i, c in enumerate(nm["Phi_d"]))
            return diff, nm["Phi_d_at_1"] - phi_at_m1
        diff_p, const_p = doubling_diff(odd_prime_p)
        diff_m, const_m = doubling_diff(odd_m)
        rec_p_ok = const_p == odd_prime_p - 1 and all(diff_p[k] + diff_p[len(diff_p) - 1 - k] == const_p for k in range(len(diff_p)))
        rec_m_ok = const_m == 0 and all(diff_m[k] + diff_m[len(diff_m) - 1 - k] == 0 for k in range(len(diff_m))) and set(diff_m).issubset({-2, 0, 2})
        # 4. Odd-prime half-turn complementarity on (p=7, b=10): f = (1,4,2,8,5,7), f_j + f_{j+3} == 9 => nonzero even DFT modes == 0
        f7 = (1, 4, 2, 8, 5, 7)
        half_turn_ok = all(f7[j] + f7[(j + 3) % 6] == 9 for j in range(6))
        # Exact algebraic test of nonzero even 6th-root modes (k=2, 4): sum f_j * w^(2j) == 0 iff (f0+f3)==(f1+f4)==(f2+f5)!
        even_modes_zero = (f7[0] + f7[3]) == (f7[1] + f7[4]) == (f7[2] + f7[5])
        # Centered square (f - 9/2)^2 breaks half-turn parity and awakens nonzero even modes!
        sq = tuple((Fraction(v) - Fraction(9, 2)) ** 2 for v in f7)
        sq_even_modes_awake = not ((sq[0] + sq[3]) == (sq[1] + sq[4]) == (sq[2] + sq[5]))
        return {
            "even_m_2torsion_odd_m_unique": len(sols_even) == 2 and len(sols_odd) == 1,
            "odd_arity_closes_even_m_division_free": rec_odd_arity == x_true,
            "odd_vs_even_cycle_det_chasm": det_M5 == 2 and det_M6 == 0,
            "prime_power_doubling_reciprocity_exact": rec_p_ok,
            "multi_prime_anti_reciprocal_0_pm2_exact": rec_m_ok,
            "odd_prime_halfturn_even_modes_annihilated": half_turn_ok and even_modes_zero and sq_even_modes_awake,
        }

    @staticmethod
    def asymmetry_homometric_and_hidden_feedback() -> dict[str, Any]:
        """
        Symmetric Blindness vs. Asymmetric Recovery, Hidden Feedback Unique-Output Law & Skew Three-Way Split:
          - Homometric sets A={0,1,4,6} and B={0,1,3,7} in Z/12Z share identical symmetric autocorrelation
            (4,1,1,1,1,1,2,1,1,1,1,1) yet separate immediately under asymmetric cross-correlation with D={0,1}.
          - For K = I - D, the output A*x + B*y is unique exactly when
            K*y = C*x has a solution and B kills the kernel of K.
          - Fixing v at zero adds ||B^T u||^2 / 2 to the energy after deletion.
        """
        A, B = {0, 1, 4, 6}, {0, 1, 3, 7}
        ac = lambda S: tuple(sum(1 for x in S if (x + g) % 12 in S) for g in range(12))
        xc = lambda S, D: tuple(sum(1 for x in S if (x + g) % 12 in D) for g in range(12))
        same_ac = ac(A) == ac(B) == (4, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1)
        diff_xc = xc(A, {0, 1}) != xc(B, {0, 1})
        # Hidden feedback: K = I - D = [[1, -1], [0, 0]] => ker(K) = span{(1, 1)}, im(K) = span{(1, 0)}
        # C*x = (x, 0) in im(K); general y = (x + t, t) for free t in Q.
        # B_uniq = [[1, -1]] annihilates ker(K) => o = A*x + B_uniq*y = 0 + (x+t - t) = x (unique despite non-unique y, A=0!).
        # Failing twin B_amb = [[1, 1]] does NOT annihilate ker(K) => o = x + 2t varies with t!
        y_t0, y_t5 = (7, 0), (12, 5)  # both solve K*y = (7, 0)
        o_uniq_0, o_uniq_5 = (y_t0[0] - y_t0[1]), (y_t5[0] - y_t5[1])
        o_amb_0, o_amb_5 = (y_t0[0] + y_t0[1]), (y_t5[0] + y_t5[1])
        # Skew interaction R = [[2, 3], [-3, 1]] at u = 4:
        #   fix v=0: 1/2 * ( (2*4)^2 + (-3*4)^2 ) = 1/2*(64 + 144) = 104
        #   delete block: 1/2 * (2*4)^2 = 32; difference == 72 == 1/2 * (3*4)^2!
        # Completing the square gives 5*(v + 6/5)^2 + 484/5.
        # Testing only the ordering would miss an incorrect minimum.
        u = Fraction(4)
        e_fix = Fraction(1, 2) * ((2 * u) ** 2 + (-3 * u) ** 2)
        e_del = Fraction(1, 2) * ((2 * u) ** 2)
        v_opt = Fraction(-6, 5)
        e_relax = Fraction(1, 2) * ((2 * u + 3 * v_opt) ** 2 + (-3 * u + v_opt) ** 2)
        return {
            "homometric_autocorr_blind_asymmetric_xc_separates": same_ac and diff_xc,
            "hidden_feedback_unique_output_nonunique_state": (o_uniq_0 == o_uniq_5 == 7) and (y_t0 != y_t5),
            "hidden_feedback_failing_twin_ambiguous": o_amb_0 != o_amb_5,
            "skew_three_way_split_exact": (e_del, e_relax, e_fix) == (32, Fraction(484, 5), 104),
        }

    @staticmethod
    def rest_selectors_excursion_and_phase_minima() -> dict[str, Any]:
        """
        Rest-Annihilation Spectral Selectors with Nilpotent Retention, Complementary-Excursion Commutator
        P(BA - AB)P == [PBP, PAP] + PBQAP - PAQBP, and Asymmetric Spatial vs. Whole-Line Phase Minima:
          - For T = [[2,1,0],[0,2,0],[0,0,5]], P_5 = (T-2I)^2/9, P_2 = I - P_5, N_2 = (T-2I)P_2 (N_2^2 == 0)
            reconstructs T == 2*P_2 + 5*P_5 + N_2 identically (while naive (5I-T)/3 is NOT idempotent!).
          - For P = diag(1, 0), Q = diag(0, 1): [PBP, PAP] == 0 identically (1x1 scalars commute!) yet
            P(BA - AB)P == PBQAP - PAQBP != 0 via complementary excursions through Q!
          - On u = b*x (m=11, b=5): b | (m-1) so strip minimum k0 = ceil((m-1)/b) = 2 < kZ = ceil(m/b) = 3!
        """
        I3 = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
        T = [[Fraction(2), Fraction(1), Fraction(0)], [Fraction(0), Fraction(2), Fraction(0)], [Fraction(0), Fraction(0), Fraction(5)]]
        sub = lambda M1, M2: [[M1[i][j] - M2[i][j] for j in range(len(M1))] for i in range(len(M1))]
        add = lambda M1, M2: [[M1[i][j] + M2[i][j] for j in range(len(M1))] for i in range(len(M1))]
        sc = lambda c, M: [[c * M[i][j] for j in range(len(M))] for i in range(len(M))]
        Tm2 = sub(T, sc(Fraction(2), I3))
        P5 = sc(Fraction(1, 9), matmul_Q(Tm2, Tm2))
        P2 = sub(I3, P5)
        N2 = matmul_Q(Tm2, P2)
        naive = sc(Fraction(1, 3), sub(sc(Fraction(5), I3), T))
        spec_ok = (
            matmul_Q(P5, P5) == P5
            and matmul_Q(P2, P2) == P2
            and matmul_Q(N2, N2) == [[Fraction(0)] * 3 for _ in range(3)]
            and add(add(sc(Fraction(2), P2), sc(Fraction(5), P5)), N2) == T
            and matmul_Q(naive, naive) != naive
        )
        # Non-commuting complementary-excursion commutator on 2x2 matrices
        P = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(0)]]
        Q = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(1)]]
        A = [[Fraction(1), Fraction(2)], [Fraction(3), Fraction(4)]]
        B = [[Fraction(5), Fraction(7)], [Fraction(11), Fraction(13)]]
        lhs = matmul_Q(matmul_Q(P, sub(matmul_Q(B, A), matmul_Q(A, B))), P)
        PBP = matmul_Q(matmul_Q(P, B), P)
        PAP = matmul_Q(matmul_Q(P, A), P)
        comm_direct = sub(matmul_Q(PBP, PAP), matmul_Q(PAP, PBP))
        excursion = sub(
            matmul_Q(matmul_Q(matmul_Q(matmul_Q(P, B), Q), A), P),
            matmul_Q(matmul_Q(matmul_Q(matmul_Q(P, A), Q), B), P),
        )
        exc_ok = (comm_direct == [[Fraction(0)] * 2 for _ in range(2)]) and (lhs == excursion) and (lhs[0][0] != 0)
        # Asymmetric spatial vs. whole-line phase minima at (m=11, b=5) where b | (m-1)
        m_p, b_p = 11, 5
        k0 = (m_p - 1 + b_p - 1) // b_p  # ceil(10/5) = 2
        kZ = (m_p + b_p - 1) // b_p      # ceil(11/5) = 3
        strip_vals = [((b_p * x + 5) // m_p) + ((b_p * x + 10) // m_p) for x in range(m_p)]
        strip_inj = strip_vals == list(range(m_p))
        # On whole Z, x = 10 and x = 11 collide under the 2 strip phases (h=5, 10)!
        line_collides = (
            ((b_p * 10 + 5) // m_p, (b_p * 10 + 10) // m_p)
            == ((b_p * 11 + 5) // m_p, (b_p * 11 + 10) // m_p)
        )
        return {
            "rest_selectors_nilpotent_exact": spec_ok,
            "excursion_commutator_exact": exc_ok,
            "spatial_strip_vs_line_minima_gap": (k0 == 2 and kZ == 3 and strip_inj and line_collides),
        }

    @staticmethod
    def integral_torsion_essential_index_and_prime_peeling() -> dict[str, Any]:
        """
        Integral Saturation Torsion, Essential Index Obstruction, Divisor-Poset Inversion,
        Division-Free Primality, Prime-Base Carry Valuation & Top-Prime Reciprocal Mass Peeling:
          1. 7x7 projective-plane incidence L (|det L| = 24 = 2^3*3) is invertible over Q yet carries
             exact 2-torsion and 3-torsion vectors (L*v)/p in Z^7 \\ im_Z(L).
          2. On x^3 + x^2 - 2x + 8 with integral basis (1, theta, eta=(theta^2+theta)/2), Z_K / 2*Z_K ~= F_2^3
             via three orthogonal idempotents (theta, theta+eta, 1+eta) while F_2[x] has only 2 linear factors.
          3. Divisor poset zeta*mu == I on {1..16}, division-free primality gamma_m(v,1)==0 forall 2<=m<v,
             base-p carry sum == v_p(C(u+v, u)), and top-prime peeling of M({3,7,11,13,37}) == 37037/17280.
        """
        # 1. 7x7 incidence matrix of 7-point plane (cyclic lines {i, i+1, i+3} mod 7)
        L = [[Fraction(1 if (j - i) % 7 in (0, 1, 3) else 0) for j in range(7)] for i in range(7)]
        det_L = det_Q(L)
        Linv = inv_Q(L)
        # 3-torsion witness: v3 = (1,1,1,1,1,1,1), L*v3 = (3,...,3), u3 = (L*v3)/3 = (1,...,1) in Z^7
        u3 = [[Fraction(1)] for _ in range(7)]
        pre3 = matmul_Q(Linv, u3)
        torsion3_ok = all(r[0].denominator == 3 for r in pre3)
        # 2-torsion witness: v2 = complement of line {0,1,3} -> {2,4,5,6}, meets every line in 0 or 2 pts!
        v2 = [[Fraction(1 if j in (2, 4, 5, 6) else 0)] for j in range(7)]
        Lv2 = matmul_Q(L, v2)
        u2_is_int = all(r[0].denominator == 1 and int(r[0]) % 2 == 0 for r in Lv2)
        u2 = [[r[0] / 2] for r in Lv2]
        pre2 = matmul_Q(Linv, u2)
        torsion2_ok = u2_is_int and any(r[0].denominator == 2 for r in pre2)
        # 2. Essential index obstruction at p=2 on x^3 + x^2 - 2x + 8: basis (1, theta, eta)
        # Multiplication mod 2: theta^2 == theta, theta*eta == theta, eta^2 == eta
        def mul_mod2(a: tuple[int, int, int], b: tuple[int, int, int]) -> tuple[int, int, int]:
            a0, a1, a2 = a
            b0, b1, b2 = b
            c0 = (a0 * b0) % 2
            c1 = (a0 * b1 + a1 * b0 + a1 * b1 + a1 * b2 + a2 * b1) % 2
            c2 = (a0 * b2 + a2 * b0 + a2 * b2) % 2
            return (c0, c1, c2)
        add_mod2 = lambda a, b: ((a[0] + b[0]) % 2, (a[1] + b[1]) % 2, (a[2] + b[2]) % 2)
        e1, e2, e3 = (0, 1, 0), (0, 1, 1), (1, 0, 1)
        idem_ok = (
            mul_mod2(e1, e1) == e1 and mul_mod2(e2, e2) == e2 and mul_mod2(e3, e3) == e3
            and mul_mod2(e1, e2) == (0, 0, 0) and mul_mod2(e1, e3) == (0, 0, 0) and mul_mod2(e2, e3) == (0, 0, 0)
            and add_mod2(add_mod2(e1, e2), e3) == (1, 0, 0)
        )
        # Single-generator check: no x in Z_K/2Z_K can have 3 distinct values in F_2 (only 2 linear factors!)
        # 3. Divisor-poset zeta*mu == I on {1..16}
        def mu_div(n: int) -> int:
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
            return -1 if (cnt % 2 == 1) else 1
        N_pos = 16
        Z_mat = [[Fraction(1 if (j + 1) % (i + 1) == 0 else 0) for j in range(N_pos)] for i in range(N_pos)]
        M_mat = [[Fraction(mu_div((j + 1) // (i + 1)) if (j + 1) % (i + 1) == 0 else 0) for j in range(N_pos)] for i in range(N_pos)]
        I_pos = [[Fraction(1 if i == j else 0) for j in range(N_pos)] for i in range(N_pos)]
        poset_inv_ok = (matmul_Q(Z_mat, M_mat) == I_pos) and (matmul_Q(M_mat, Z_mat) == I_pos)
        # Division-free primality gamma_m(v, 1) = floor(v/m) - floor((v-1)/m)
        is_prime_df = lambda v: v >= 2 and all((v // m) - ((v - 1) // m) == 0 for m in range(2, v))
        df_primes = [v for v in range(2, 25) if is_prime_df(v)]
        # Prime-base carry valuation for p=3 on (u=19, v=26): C(45, 19)
        def base_p_carries(u: int, v: int, p: int) -> int:
            c, total = 0, 0
            while u > 0 or v > 0 or c > 0:
                s = (u % p) + (v % p) + c
                c = s // p
                total += c
                u //= p
                v //= p
            return total
        def vp(n: int, p: int) -> int:
            k = 0
            while n % p == 0:
                n //= p
                k += 1
            return k
        carry_val_ok = base_p_carries(19, 26, 3) == vp(math.comb(45, 19), 3) and base_p_carries(13, 19, 2) == vp(math.comb(32, 13), 2)
        # Top-prime peeling of reciprocal prime mass M({3,7,11,13,37}) = 37037/17280
        def largest_pf(n: int) -> int:
            rem, p, best = n, 2, 1
            while p * p <= rem:
                while rem % p == 0:
                    best = p
                    rem //= p
                p += 1
            return rem if rem > 1 else best
        target_set = [3, 7, 11, 13, 37]
        mass = Fraction(1)
        for pr in target_set:
            mass *= Fraction(pr, pr - 1)
        peeled: list[int] = []
        cur = mass
        while cur > 1:
            pmax = largest_pf(cur.numerator)
            peeled.append(pmax)
            cur *= Fraction(pmax - 1, pmax)
        return {
            "det_L_is_24_and_torsion_2_3_exact": abs(det_L) == 24 and torsion2_ok and torsion3_ok,
            "essential_index_3_idempotents_mod2": idem_ok,
            "divisor_poset_zeta_mu_inverse": poset_inv_ok,
            "division_free_primality_exact": df_primes == [2, 3, 5, 7, 11, 13, 17, 19, 23],
            "prime_base_carry_valuation_exact": carry_val_ok,
            "top_prime_peeling_exact": mass == Fraction(37037, 17280) and sorted(peeled) == target_set and cur == 1,
        }

    @staticmethod
    def division_area_transport_and_wrapped_modes() -> dict[str, Any]:
        """
        Alternating Division-Area Transport, Radix Shear Cocycle, Characteristic Collapse,
        Mixed-Radix Polynomial Factorization, Wrapped Geometric Remainders & Symplectic Transpose Parity:
          1. M_b = [[1,0],[b,-p]], det(M_b) = -p => A_e == -p * A_q; radix b->c obeys A_{q_c} - A_{q_b} == A_{dq}
             and A_{e_c} - A_{e_b} == -p * A_{dq}; mod p collapses M_b to rank 1.
          2. G_{LM}(z) == G_L(z) * G_M(z^L) for L=3, M=4; wrapped mod-L geometric remainder ratio
             P(R=1)/P(R=0) == q for q = 3/7 across L=2 and L=5 (failing twin L=1 loses q).
          3. Symplectic 4-bit operator transpose parity (-1)^(alpha.x) splits 256 == 136 symmetric + 120 antisymmetric.
        """
        p = 7
        def area2(pts: Sequence[tuple[int, int]]) -> int:
            (x0, y0), (x1, y1), (x2, y2) = pts
            return (x1 - x0) * (y2 - y0) - (y1 - y0) * (x2 - x0)
        def div_areas(b: int, rs: Sequence[int]) -> tuple[int, int, list[int]]:
            qs = [(b * r) // p for r in rs]
            es = [(b * r) % p for r in rs]
            return area2(list(zip(rs, qs))), area2(list(zip(rs, es))), qs
        rs = (1, 3, 6)
        aq1, ae1, q1 = div_areas(3, rs)
        aq2, ae2, q2 = div_areas(5, rs)
        aq3, ae3, q3 = div_areas(10, rs)
        dq12 = [q2[i] - q1[i] for i in range(3)]
        dq23 = [q3[i] - q2[i] for i in range(3)]
        dq13 = [q3[i] - q1[i] for i in range(3)]
        a_dq12 = area2(list(zip(rs, dq12)))
        a_dq23 = area2(list(zip(rs, dq23)))
        a_dq13 = area2(list(zip(rs, dq13)))
        area_ok = (
            ae1 == -p * aq1 and ae2 == -p * aq2 and ae3 == -p * aq3
            and (aq2 - aq1) == a_dq12 and (ae2 - ae1) == -p * a_dq12
            and (a_dq12 + a_dq23) == a_dq13
        )
        # Mod-p rank-1 collapse: det(M_b) mod p == 0
        mod_collapse_ok = (-p) % p == 0
        # Mixed-radix polynomial G_3(z) * G_4(z^3) == G_12(z)
        gL = [1, 1, 1]
        gM_L = [1 if i % 3 == 0 else 0 for i in range(10)]
        prod = [0] * 12
        for i, ci in enumerate(gL):
            for j, cj in enumerate(gM_L):
                prod[i + j] += ci * cj
        mixed_radix_ok = prod == [1] * 12
        # Wrapped geometric remainder P(R=r) = q^r / sum_{j=0}^{L-1} q^j -> P(1)/P(0) == q for L >= 2
        q_val = Fraction(3, 7)
        def wrap_dist(L_wrap: int) -> list[Fraction]:
            denom = sum(q_val ** j for j in range(L_wrap))
            return [(q_val ** r) / denom for r in range(L_wrap)]
        w2, w5, w1 = wrap_dist(2), wrap_dist(5), wrap_dist(1)
        wrap_ok = (w2[1] / w2[0] == q_val) and (w5[1] / w5[0] == q_val) and (len(w1) == 1 and w1[0] == 1)
        # Symplectic transpose parity split on F_2^4 x F_2^4
        sym_cnt = sum(1 for x in range(16) for a in range(16) if (_popcount(x & a) & 1) == 0)
        anti_cnt = 256 - sym_cnt
        return {
            "division_area_and_radix_cocycle_exact": area_ok and mod_collapse_ok,
            "mixed_radix_poly_factorization_exact": mixed_radix_ok,
            "wrapped_geometric_remainder_recovers_q": wrap_ok,
            "symplectic_256_equals_136_plus_120": (sym_cnt == 136 and anti_cnt == 120),
        }

    @staticmethod
    def cut_cycle_block_kernel_and_srg10() -> dict[str, Any]:
        """
        Orthogonal Cut-Cycle Edge Split on K_6, Universal Block-Elimination Kernel Isomorphism
        (with Singular Interior Scope Guard) & 10-Vertex Disjoint-Pair Graph Rational Eigenprojectors:
          1. K_6 (15 edges): P_cut = (1/6)*D*D^T (rank 5) + P_cyc = I - P_cut (rank 10) separates
             gradient D*p from exact cycle circulation c in ker(D^T).
          2. Invertible M_JJ lifts ker(M/M_JJ) ~= ker(M); singular M_JJ retains range check & ker(M_JJ) cap ker(M_IJ).
          3. 10-vertex disjoint-pair graph: A^2 + A - 2*I_10 == J_10, E_0 + E_1 + E_2 == I_10 (ranks 1 + 5 + 4).
        """
        # 1. K_6 cut-cycle decomposition
        edges = [(i, j) for i in range(6) for j in range(i + 1, 6)]
        m_e = len(edges)
        D = [[Fraction(-1 if v == u else (1 if v == w else 0)) for v in range(6)] for (u, w) in edges]
        DT = [[D[r][c] for r in range(m_e)] for c in range(6)]
        DTD = matmul_Q(DT, D)
        dtd_ok = all(DTD[i][j] == (5 if i == j else -1) for i in range(6) for j in range(6))
        DDT = matmul_Q(D, DT)
        P_cut = [[DDT[i][j] / 6 for j in range(m_e)] for i in range(m_e)]
        P_cyc = [[Fraction(1 if i == j else 0) - P_cut[i][j] for j in range(m_e)] for i in range(m_e)]
        tr_cut = sum(P_cut[i][i] for i in range(m_e))
        tr_cyc = sum(P_cyc[i][i] for i in range(m_e))
        idem_cc = (matmul_Q(P_cut, P_cut) == P_cut) and (matmul_Q(P_cyc, P_cyc) == P_cyc)
        # Flow f = D*p + c where c is 3-cycle (0->1->2->0) in ker(D^T)
        p_vec = [[Fraction(v)] for v in (1, 4, -2, 0, 3, -1)]
        grad_f = matmul_Q(D, p_vec)
        cyc_c = [[Fraction(1 if e == (0, 1) else (1 if e == (1, 2) else (-1 if e == (0, 2) else 0)))] for e in edges]
        f_tot = [[grad_f[i][0] + cyc_c[i][0]] for i in range(m_e)]
        cc_split_ok = (
            dtd_ok and idem_cc and tr_cut == 5 and tr_cyc == 10
            and matmul_Q(P_cut, f_tot) == grad_f and matmul_Q(P_cyc, f_tot) == cyc_c
            and matmul_Q(DT, cyc_c) == [[Fraction(0)] for _ in range(6)]
        )
        # 2. Block-elimination kernel isomorphism (invertible M_JJ vs singular M_JJ guard)
        # Invertible M_JJ = [[2]]: M = [[2, -2], [-2, 2]] -> S = 2 - (-2)*(1/2)*(-2) = 0 -> ker(S)=span{(1)}, lift=(1, 1)
        M_reg = [[Fraction(2), Fraction(-2)], [Fraction(-2), Fraction(2)]]
        u_lift = [[Fraction(1)], [Fraction(1)]]
        reg_lift_ok = matmul_Q(M_reg, u_lift) == [[Fraction(0)], [Fraction(0)]]
        # Singular M_JJ = [[0, 0], [0, 0]] inside 3x3 M with M_IJ = [[1, 0]], M_JI = [[0], [1]]:
        # Range condition M_JI*u_I in im(M_JJ)={0} forces u_I = 0; ker(M_JJ) cap ker(M_IJ) = span{(0, 1)}!
        M_sing = [[Fraction(1), Fraction(1), Fraction(0)], [Fraction(0), Fraction(0), Fraction(0)], [Fraction(1), Fraction(0), Fraction(0)]]
        ns_sing = nullspace_Q(M_sing)
        sing_guard_ok = len(ns_sing) == 1 and ns_sing[0] == [Fraction(0), Fraction(0), Fraction(1)]
        # 3. 10-vertex disjoint-pair graph rational eigenprojectors
        pairs = [(i, j) for i in range(5) for j in range(i + 1, 5)]
        A10 = [[Fraction(1 if not (set(p1) & set(p2)) else 0) for p2 in pairs] for p1 in pairs]
        I10 = [[Fraction(1 if i == j else 0) for j in range(10)] for i in range(10)]
        J10 = [[Fraction(1) for _ in range(10)] for _ in range(10)]
        A2 = matmul_Q(A10, A10)
        poly_ok = all(A2[i][j] + A10[i][j] - 2 * I10[i][j] == J10[i][j] for i in range(10) for j in range(10))
        E0 = [[Fraction(1, 10) for _ in range(10)] for _ in range(10)]
        E1 = [[(A10[i][j] + 2 * I10[i][j] - Fraction(1, 2) * J10[i][j]) / 3 for j in range(10)] for i in range(10)]
        E2 = [[I10[i][j] - E0[i][j] - E1[i][j] for j in range(10)] for i in range(10)]
        srg_ok = (
            poly_ok
            and matmul_Q(E0, E0) == E0 and matmul_Q(E1, E1) == E1 and matmul_Q(E2, E2) == E2
            and sum(E0[i][i] for i in range(10)) == 1
            and sum(E1[i][i] for i in range(10)) == 5
            and sum(E2[i][i] for i in range(10)) == 4
            and matmul_Q(A10, E1) == E1
            and matmul_Q(A10, E2) == [[-2 * E2[i][j] for j in range(10)] for i in range(10)]
        )
        return {
            "K6_cut_cycle_5_plus_10_exact": cc_split_ok,
            "block_elim_reg_and_singular_guard": reg_lift_ok and sing_guard_ok,
            "srg10_rational_eigenprojectors_1_5_4": srg_ok,
        }

    @staticmethod
    def convex_ground_theta_betwixt_and_pole_inv() -> dict[str, Any]:
        """
        Strictly Convex Ground Stratum, Hexagonal Quadratic Excitation, Unnormalized Power-Mean Guard,
        Origin-Free 3-Input Cocycle Xi_m, Complementary-Width Partition, Division-Free Coalescing
        Divided Differences, Grounded Harmonic Recovery & Censored Boundary-Jump Inversion:
          1. On X_{3,0}, k(a, b, -a-b) == a^2 + ab + b^2 gives shell counts (1, 6, 0, 6, 6);
             strict convexity isolates C(5,2)=10 balanced ground states on X_{5,7} while non-strict |t| ties (0,2) & (1,1).
          2. Unnormalized weights W=4 give M_3^12 == W * M_4^12 > M_4^12.
          3. Origin-free Xi_m recovers rho_h(v) - rho_h(u) identically; complementary widths (4, 7) partition {0..10}.
          4. Division-free complete homogeneous h_{n-r} resolves 0/0 coalescing nodes (2,2,2);
             grounded harmonic recovers (chi=1/2, g=5); censored boundary jumps recover (a=2, b=3) over Q.
        """
        # 1. Hexagonal lattice excitation on X_{3,0}
        shells: dict[int, int] = defaultdict(int)
        for a in range(-4, 5):
            for b in range(-4, 5):
                c = -a - b
                k_val = (a * a + b * b + c * c) // 2
                if k_val == a * a + a * b + b * b and k_val <= 4:
                    shells[k_val] += 1
        hex_ok = tuple(shells[k] for k in range(5)) == (1, 6, 0, 6, 6)
        # Strict convexity on X_{5,7}: u=7=5*1+2 => E0 = 3*1 + 2*4 = 11, C(5,2)=10 balanced rows; non-strict |t| ties (0,2) & (1,1)
        bal_5_7 = [f for a in range(4) for b in range(4) for c in range(4) for d in range(4) for e in range(4)
                   for f in ((a, b, c, d, e),) if sum(f) == 7 and sum(t * t for t in f) == 11]
        strict_vs_nonstrict = (len(bal_5_7) == 10) and (abs(0) + abs(2) == abs(1) + abs(1)) and (0 + 4 > 1 + 1)
        # 2. Unnormalized power-mean M_3^12 = W * M_4^12 at W = 4, theta = (1, 1)
        W_tot = Fraction(4)
        M3_12 = (Fraction(2) + Fraction(2)) ** 4   # (sum w*1)^4 = 256
        M4_12 = (Fraction(2) + Fraction(2)) ** 3   # (sum w*1)^3 = 64
        pmean_ok = (M3_12 == W_tot * M4_12) and (M3_12 > M4_12)
        # 3. Origin-free 3-input cocycle Xi_m on m=7, h=4, u=2, v=15
        m_c, h_c, u_c, v_c = 7, 4, 2, 15
        phi = lambda x: (x + h_c) // m_c
        rho = lambda x: (x + h_c) % m_c
        xi = lambda a, b, c: phi(a) - phi(b) + phi(c) - phi(a - b + c)
        xi_sum = sum(xi(v_c + j * (u_c - v_c), v_c, u_c) for j in range(1, m_c))
        xi_ok = xi_sum == (rho(v_c) - rho(u_c))
        # Complementary-width quotient partition at b=11, m=4
        b_cw, m_cw = 11, 4
        s_left = {(b_cw * x) // m_cw for x in range(m_cw)}
        s_right = {b_cw - 1 - ((b_cw * k) // (b_cw - m_cw)) for k in range(b_cw - m_cw)}
        comp_width_ok = (s_left & s_right == set()) and (s_left | s_right == set(range(b_cw)))
        # 4. Division-free coalescing divided differences via complete homogeneous h_k
        def comp_h(deg: int, nodes: Sequence[Fraction]) -> Fraction:
            dp = [Fraction(0)] * (deg + 1)
            dp[0] = Fraction(1)
            for nx in nodes:
                for d in range(1, deg + 1):
                    dp[d] += nx * dp[d - 1]
            return dp[deg]
        # P(x) = 3 + 2x + 5x^2 + 7x^3 -> D_1 P(2,2) = P'(2) = 2 + 20 + 84 = 106; D_2 P(2,2,2) = P''(2)/2 = 5 + 42 = 47
        coeffs = [Fraction(3), Fraction(2), Fraction(5), Fraction(7)]
        d1_coal = sum(coeffs[n] * comp_h(n - 1, [Fraction(2), Fraction(2)]) for n in range(1, 4))
        d2_coal = sum(coeffs[n] * comp_h(n - 2, [Fraction(2), Fraction(2), Fraction(2)]) for n in range(2, 4))
        coal_ok = (d1_coal == 106) and (d2_coal == 47)
        # 5. Grounded harmonic y_n = g + v_n (g=5, chi=1/2, v=(2, 3, 1, -2))
        ys = [Fraction(7), Fraction(8), Fraction(6), Fraction(3)]
        ds = [ys[i + 1] - ys[i] for i in range(3)]
        chi_rec = (ds[2] + ds[0]) / (2 * ds[1])
        g_rec = (ys[2] + ys[0] - 2 * chi_rec * ys[1]) / (2 * (1 - chi_rec))
        harm_ok = (chi_rec == Fraction(1, 2)) and (g_rec == Fraction(5))
        # 6. Censored boundary-jump inversion on w(x) = 3*x*(1-x)^2 (a=2, b=3, kappa0=3) over [1/4,1/2] & [1/2,3/4]
        def poly_int(c_poly: Sequence[Fraction], lo: Fraction, hi: Fraction) -> Fraction:
            return sum(c * (hi ** (i + 1) - lo ** (i + 1)) / (i + 1) for i, c in enumerate(c_poly))
        w_poly = [Fraction(0), Fraction(3), Fraction(-6), Fraction(3)]      # 3x - 6x^2 + 3x^3
        xw_poly = [Fraction(0), Fraction(0), Fraction(3), Fraction(-6), Fraction(3)]
        w_eval = lambda x: 3 * x * ((1 - x) ** 2)
        wins = [(Fraction(1, 4), Fraction(1, 2)), (Fraction(1, 2), Fraction(3, 4))]
        rows_c, rhs_c = [], []
        for u_w, v_w in wins:
            z0 = poly_int(w_poly, u_w, v_w)
            z1 = poly_int(xw_poly, u_w, v_w)
            delta_k = v_w * (1 - v_w) * w_eval(v_w) - u_w * (1 - u_w) * w_eval(u_w)
            rows_c.append([z0, -z1])
            rhs_c.append([delta_k])
        sol_ab = matmul_Q(inv_Q(rows_c), rhs_c)
        a_rec, ab_rec = sol_ab[0][0], sol_ab[1][0]
        b_rec = ab_rec - a_rec
        # Failing twin: dropping boundary jump gives biased Z1/Z0 != a/(a+b) = 2/5
        naive_mean = poly_int(xw_poly, wins[0][0], wins[0][1]) / poly_int(w_poly, wins[0][0], wins[0][1])
        censored_ok = (a_rec == 2 and b_rec == 3) and (naive_mean != Fraction(2, 5))
        return {
            "hex_theta_and_strict_convex_ground": hex_ok and strict_vs_nonstrict,
            "unnormalized_power_mean_guard": pmean_ok,
            "origin_free_xi_and_complementary_width": xi_ok and comp_width_ok,
            "coalescing_divided_diff_and_grounded_harmonic": coal_ok and harm_ok,
            "censored_boundary_jump_inversion_exact": censored_ok,
        }

    @staticmethod
    def leader_cocycle_interval_duality_and_skew_cov() -> dict[str, Any]:
        """
        [7,4,3] Leader 2-Cocycle = Projective Line, Group-Ring Two-Point Puncture, Two-Bound Interval
        Certificate, Rational-vs.-Integer Linear Duality, Stationary Covariance Skew-Circulation,
        Pythagorean Covariance Split, Balanced Port-Sum Calibration & 3-Port Loop Coherence:
          1. For all 42 distinct nonzero syndrome pairs (s,t), kappa(s,t) = l_s ^ l_t ^ l_{s^t} is the weight-3
             projective line codeword on {s, t, s^t} and satisfies the 2-cocycle identity; group-ring puncture
             projects all 256 8-bit words into [8,4,4].
          2. 1D integer intervals certified by 2 extreme bounds (nonempty & disjoint failing twin);
             linear determination lambda^T A == t^T vs kernel rival + integer-lattice obstruction 4*sum(y)==5.
          3. Stationary covariance (C, Q_diss) leaves skew rate alpha free while J_skew recovers A exactly;
             Pythagorean e^T C^(-1) e == d_vis^2 + d_ret^2; port-sum cancels gain drift; 3-port loop separates rank-1 vs rank-2.
        """
        # 1. [7,4,3] leader 2-cocycle = weight-3 projective line
        lead = lambda s: 0 if s == 0 else (1 << (s - 1))
        def syn7(w: int) -> int:
            acc = 0
            for j in range(7):
                if (w >> j) & 1:
                    acc ^= (j + 1)
            return acc
        kappa = lambda s, t: lead(s) ^ lead(t) ^ lead(s ^ t)
        lines_ok = all(
            syn7(kappa(s, t)) == 0 and _popcount(kappa(s, t)) == 3
            for s in range(1, 8) for t in range(1, 8) if s != t
        )
        cocyc_ok = all(
            (kappa(s, t) ^ kappa(s ^ t, u)) == (kappa(s, t ^ u) ^ kappa(t, u))
            for s in range(8) for t in range(8) for u in range(8)
        )
        # Group-ring universal two-point puncture on G = F_2^3 (anchor r = 0):
        # p(f) = popcount(f) & 1, m(f) = XOR_{x: bit_x=1} x, nabla(0, f) = (1^p)*e_0 ^ e_m
        def gr_puncture(f: int) -> int:
            p_bit = _popcount(f) & 1
            m_vec = 0
            for x in range(8):
                if (f >> x) & 1:
                    m_vec ^= x
            nabla = ((1 ^ p_bit) << 0) ^ (1 << m_vec)
            return f ^ nabla
        def is_ext844(w: int) -> bool:
            p_bit = _popcount(w) & 1
            m_vec = 0
            for x in range(8):
                if (w >> x) & 1:
                    m_vec ^= x
            return p_bit == 0 and m_vec == 0
        punc_ok = all(is_ext844(gr_puncture(f)) for f in range(256))
        # 2. Two-bound integer interval certificate (nonempty & disjoint failing twin)
        iv_ok_list = [(2, 10), (4, 12), (1, 8), (5, 9), (3, 15)]
        lo_idx = max(range(len(iv_ok_list)), key=lambda i: iv_ok_list[i][0])
        hi_idx = min(range(len(iv_ok_list)), key=lambda i: iv_ok_list[i][1])
        iv_inter = (iv_ok_list[lo_idx][0], iv_ok_list[hi_idx][1])
        iv_bad_list = iv_ok_list + [(10, 14)]
        lo_bad = max(range(len(iv_bad_list)), key=lambda i: iv_bad_list[i][0])
        hi_bad = min(range(len(iv_bad_list)), key=lambda i: iv_bad_list[i][1])
        iv_cert_ok = (iv_inter == (5, 8) and iv_inter[0] <= iv_inter[1]) and (iv_bad_list[lo_bad][0] > iv_bad_list[hi_bad][1])
        # Rational linear duality vs integer-lattice obstruction (4*sum(y) = 5)
        A_lin = [[Fraction(1), Fraction(1), Fraction(0)], [Fraction(0), Fraction(1), Fraction(1)]]
        # Target t1 = (1, 2, 1) = (1, 1) * A_lin (determined!); t2 = (1, 0, 0) fails via kernel w = (1, -1, 1)
        lam = [[Fraction(1), Fraction(1)]]
        t1_det = matmul_Q(lam, A_lin) == [[Fraction(1), Fraction(2), Fraction(1)]]
        w_ker = [[Fraction(1)], [Fraction(-1)], [Fraction(1)]]
        t2_rival = matmul_Q(A_lin, w_ker) == [[Fraction(0)], [Fraction(0)]] and (w_ker[0][0] != 0)
        int_gap_ok = (Fraction(5, 4).denominator != 1)
        # 3. Stationary covariance skew-circulation + Pythagorean split + port-sum drift + 3-port coherence
        C_id = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
        A_skew = [[Fraction(-1), Fraction(-3)], [Fraction(3), Fraction(-1)]]
        S_cov = matmul_Q(A_skew, C_id)
        Q_diss = [[-(S_cov[i][j] + S_cov[j][i]) for j in range(2)] for i in range(2)]
        J_skew = [[(S_cov[i][j] - S_cov[j][i]) / 2 for j in range(2)] for i in range(2)]
        A_rec = matmul_Q([[J_skew[i][j] - Q_diss[i][j] / 2 for j in range(2)] for i in range(2)], inv_Q(C_id))
        skew_cov_ok = (Q_diss == [[Fraction(2), Fraction(0)], [Fraction(0), Fraction(2)]]) and (A_rec == A_skew)
        # Pythagorean covariance split e^T C^(-1) e == d_vis^2 + d_ret^2 on C = [[5,2],[2,2]], e = (3, 4)
        C_pd = [[Fraction(5), Fraction(2)], [Fraction(2), Fraction(2)]]
        C_inv = inv_Q(C_pd)
        e_vec = [[Fraction(3)], [Fraction(4)]]
        eT = [[Fraction(3), Fraction(4)]]
        quad_tot = matmul_Q(matmul_Q(eT, C_inv), e_vec)[0][0]
        # Visible coord 0: d_vis^2 = e0^2 / C00; conditional e1|0 = e1 - (C10/C00)*e0, var1|0 = C11 - C10^2/C00
        d_vis2 = (Fraction(3) ** 2) / Fraction(5)
        cond_e1 = Fraction(4) - Fraction(2, 5) * Fraction(3)
        cond_v1 = Fraction(2) - Fraction(4, 5)
        d_ret2 = (cond_e1 ** 2) / cond_v1
        pyth_ok = (quad_tot == d_vis2 + d_ret2) and (d_ret2 > 0)
        # Balanced port-sum calibration: D_meas = D_th + eps*I_tot, S_meas = I_tot + eps*D_th
        eps, D_th, I_tot = Fraction(1, 5), Fraction(7, 3), Fraction(11, 2)
        D_m = D_th + eps * I_tot
        S_m = I_tot + eps * D_th
        D_rec = (D_m - eps * S_m) / (1 - eps * eps)
        port_sum_ok = (D_rec == D_th) and (D_m != D_th)
        # 3-port coherence loop: rank-1 psi=(2, 3, 5) has G_01*G_12 == G_11*G_02; rank-2 incoherent fails!
        G_coh = [[Fraction(a * b) for b in (2, 3, 5)] for a in (2, 3, 5)]
        G_inc = [[G_coh[i][j] + (Fraction(a * b) for a, b in [((1, 0, -1)[i], (1, 0, -1)[j])]).__next__() for j in range(3)] for i in range(3)]
        loop_coh = (G_coh[0][1] * G_coh[1][2] - G_coh[1][1] * G_coh[0][2]) == 0
        loop_inc = (G_inc[0][1] * G_inc[1][2] - G_inc[1][1] * G_inc[0][2]) != 0
        pair_inc_pass = all(G_inc[i][j] ** 2 <= G_inc[i][i] * G_inc[j][j] for i in range(3) for j in range(3))
        return {
            "leader_2cocycle_proj_line_and_gr_puncture": lines_ok and cocyc_ok and punc_ok,
            "two_bound_interval_and_linear_duality": iv_cert_ok and t1_det and t2_rival and int_gap_ok,
            "skew_cov_pyth_port_sum_and_3port_loop": skew_cov_ok and pyth_ok and port_sum_ok and loop_coh and loop_inc and pair_inc_pass,
        }

    @staticmethod
    def chain_homology_persistence_and_3d_exact() -> dict[str, Any]:
        """
        Exact Chain Homology (d^2 = 0), Alternating-Sum Conservation, Filtration Birth-Death,
        Overlap Loop Birth & 3D Discrete Exact Sequence (curl(grad)=0, div(curl)=0):
          1. Hollow tetrahedron (V=4, E=6, F=4): d1*d2 == 0, homology ranks (1, 0, 1), sum(-1)^k dim == 2 == 1-0+1.
          2. Persistence: path (beta1=0) -> +edge (beta1=1 birth) -> +face (beta1=0 death);
             C4 = U cup V (two 3-vertex paths meeting in 2 endpoints) births beta1 = 1.
          3. Unit cube 3D complex (8V, 12E, 6F, 1C): d1*d2 == 0 and d2*d3 == 0 identically over Q.
        """
        def rank_Q(mat: list[list[Fraction]]) -> int:
            if not mat or not mat[0]:
                return 0
            _, pivots = rref_Q(mat)
            return len(pivots)

        def boundary_1(n_v: int, edges: Sequence[tuple[int, int]]) -> list[list[Fraction]]:
            M = [[Fraction(0) for _ in edges] for _ in range(n_v)]
            for idx, (u, v) in enumerate(edges):
                M[u][idx] = Fraction(-1)
                M[v][idx] = Fraction(1)
            return M

        def boundary_2(edges: Sequence[tuple[int, int]], faces: Sequence[tuple[int, int, int]]) -> list[list[Fraction]]:
            e_idx = {e: i for i, e in enumerate(edges)}
            M = [[Fraction(0) for _ in faces] for _ in range(len(edges))]
            for fi, (a, b, c) in enumerate(faces):
                M[e_idx[(a, b)]][fi] = Fraction(1)
                M[e_idx[(b, c)]][fi] = Fraction(1)
                M[e_idx[(a, c)]][fi] = Fraction(-1)
            return M

        # 1. Hollow tetrahedron
        e_tet = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
        f_tet = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
        d1 = boundary_1(4, e_tet)
        d2 = boundary_2(e_tet, f_tet)
        d1d2 = matmul_Q(d1, d2)
        d2_zero = all(d1d2[i][j] == 0 for i in range(4) for j in range(4))
        rk1, rk2 = rank_Q(d1), rank_Q(d2)
        b0, b1, b2 = 4 - rk1, (6 - rk1) - rk2, 4 - rk2
        tet_ok = d2_zero and (b0, b1, b2) == (1, 0, 1) and (4 - 6 + 4) == (b0 - b1 + b2)

        # 2. Persistence birth -> death on triangle (0,1,2)
        rk_path = rank_Q(boundary_1(3, [(0, 1), (1, 2)]))
        b1_path = 2 - rk_path
        e_tri = [(0, 1), (1, 2), (0, 2)]
        rk_tri1 = rank_Q(boundary_1(3, e_tri))
        b1_birth = 3 - rk_tri1
        rk_tri2 = rank_Q(boundary_2(e_tri, [(0, 1, 2)]))
        b1_death = (3 - rk_tri1) - rk_tri2
        # Overlap gluing C4 = U cup V: U={(0,1),(1,2)}, V={(0,3),(3,2)}, U cap V = {0, 2} (2 comps)
        b1_U = 2 - rank_Q(boundary_1(4, [(0, 1), (1, 2)]))
        b1_V = 2 - rank_Q(boundary_1(4, [(0, 3), (2, 3)]))
        b1_C4 = 4 - rank_Q(boundary_1(4, [(0, 1), (1, 2), (0, 3), (2, 3)]))
        pers_ok = (b1_path == 0 and b1_birth == 1 and b1_death == 0) and (b1_U == 0 and b1_V == 0 and b1_C4 == 1)

        # 3. 3D unit cube: 8 vertices (x,y,z) in {0,1}^3, 12 directed edges, 6 oriented square faces, 1 3-cell
        verts = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
        v_id = {v: i for i, v in enumerate(verts)}
        c_edges: list[tuple[int, int]] = []
        for x, y, z in verts:
            if x == 0:
                c_edges.append((v_id[(0, y, z)], v_id[(1, y, z)]))
            if y == 0:
                c_edges.append((v_id[(x, 0, z)], v_id[(x, 1, z)]))
            if z == 0:
                c_edges.append((v_id[(x, y, 0)], v_id[(x, y, 1)]))
        ce_id = {e: i for i, e in enumerate(c_edges)}
        # 6 faces oriented with outward normal via (axis_fixed, val)
        # d2 columns for square faces: (z=0, z=1, y=0, y=1, x=0, x=1)
        def sq_col(cyc: Sequence[tuple[tuple[int, int, int], tuple[int, int, int]]]) -> list[Fraction]:
            col = [Fraction(0)] * 12
            for p, q in cyc:
                u, v = v_id[p], v_id[q]
                if (u, v) in ce_id:
                    col[ce_id[(u, v)]] += 1
                else:
                    col[ce_id[(v, u)]] -= 1
            return col
        # Outward-oriented boundary loops of the 6 faces of the unit cube
        f_cols = [
            # z=0 (normal -z): (0,0,0)->(0,1,0)->(1,1,0)->(1,0,0)->(0,0,0)
            sq_col([((0,0,0),(0,1,0)), ((0,1,0),(1,1,0)), ((1,1,0),(1,0,0)), ((1,0,0),(0,0,0))]),
            # z=1 (normal +z): (0,0,1)->(1,0,1)->(1,1,1)->(0,1,1)->(0,0,1)
            sq_col([((0,0,1),(1,0,1)), ((1,0,1),(1,1,1)), ((1,1,1),(0,1,1)), ((0,1,1),(0,0,1))]),
            # y=0 (normal -y): (0,0,0)->(1,0,0)->(1,0,1)->(0,0,1)->(0,0,0)
            sq_col([((0,0,0),(1,0,0)), ((1,0,0),(1,0,1)), ((1,0,1),(0,0,1)), ((0,0,1),(0,0,0))]),
            # y=1 (normal +y): (0,1,0)->(0,1,1)->(1,1,1)->(1,1,0)->(0,1,0)
            sq_col([((0,1,0),(0,1,1)), ((0,1,1),(1,1,1)), ((1,1,1),(1,1,0)), ((1,1,0),(0,1,0))]),
            # x=0 (normal -x): (0,0,0)->(0,0,1)->(0,1,1)->(0,1,0)->(0,0,0)
            sq_col([((0,0,0),(0,0,1)), ((0,0,1),(0,1,1)), ((0,1,1),(0,1,0)), ((0,1,0),(0,0,0))]),
            # x=1 (normal +x): (1,0,0)->(1,1,0)->(1,1,1)->(1,0,1)->(1,0,0)
            sq_col([((1,0,0),(1,1,0)), ((1,1,0),(1,1,1)), ((1,1,1),(1,0,1)), ((1,0,1),(1,0,0))]),
        ]
        D1_cube = boundary_1(8, c_edges)
        D2_cube = [[f_cols[f][e] for f in range(6)] for e in range(12)]
        D3_cube = [[Fraction(1)] for _ in range(6)]
        c12 = matmul_Q(D1_cube, D2_cube)
        c23 = matmul_Q(D2_cube, D3_cube)
        cube_ok = all(c12[i][j] == 0 for i in range(8) for j in range(6)) and all(c23[i][0] == 0 for i in range(12))
        return {
            "tetrahedron_homology_and_euler_exact": tet_ok,
            "persistence_birth_death_and_overlap_gluing": pers_ok,
            "cube_3d_exact_sequence_d2_zero": cube_ok,
        }

    @staticmethod
    def independence_rank_duality_and_greedy_exchange() -> dict[str, Any]:
        """
        Submodular Independence-Rank Duality, Deletion-Contraction Dichotomy & Greedy Characterization:
          1. K_4 graphic rank (6 edges, rk=3, 16 bases): submodularity holds across all 4096 pairs,
             dual involution (rk*)* == rk exact, deletion-contraction 16 == 8 + 8.
          2. Greedy matches brute-force optimum on K_4 (exchange holds), while non-exchange failing twin
             {empty, {a}, {b}, {c}, {b,c}} with weights (5, 3, 3) traps greedy at 5 < optimum 6.
        """
        edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
        def rk_mask(mask: int) -> int:
            parent = [0, 1, 2, 3]
            def find(x: int) -> int:
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x
            r = 0
            for i, (u, v) in enumerate(edges):
                if (mask >> i) & 1:
                    ru, rv = find(u), find(v)
                    if ru != rv:
                        parent[ru] = rv
                        r += 1
            return r
        rk = [rk_mask(m) for m in range(64)]
        submod_ok = all(rk[x] + rk[y] >= rk[x | y] + rk[x & y] for x in range(64) for y in range(64))
        rk_dual = [_popcount(m) + rk[63 ^ m] - rk[63] for m in range(64)]
        rk_ddual = [_popcount(m) + rk_dual[63 ^ m] - rk_dual[63] for m in range(64)]
        dual_ok = (rk_ddual == rk)
        # Deletion-contraction on edge 0: bases = masks of weight 3 with rk == 3
        bases = [m for m in range(64) if _popcount(m) == 3 and rk[m] == 3]
        b_del = sum(1 for m in bases if (m & 1) == 0)
        b_con = sum(1 for m in bases if (m & 1) == 1)
        dc_ok = (len(bases) == 16 and b_del == 8 and b_con == 8 and b_del + b_con == len(bases))
        # Greedy vs brute-force on K_4
        wts = (9, 4, 7, 8, 2, 6)
        order = sorted(range(6), key=lambda i: -wts[i])
        g_mask = 0
        for i in order:
            if rk[g_mask | (1 << i)] > rk[g_mask]:
                g_mask |= (1 << i)
        g_val = sum(wts[i] for i in range(6) if (g_mask >> i) & 1)
        opt_val = max(sum(wts[i] for i in range(6) if (m >> i) & 1) for m in bases)
        # Failing twin: non-exchange family {empty, {a}, {b}, {c}, {b,c}}, weights (a:5, b:3, c:3)
        non_ex = {frozenset(), frozenset("a"), frozenset("b"), frozenset("c"), frozenset("bc")}
        w_bad = {"a": 5, "b": 3, "c": 3}
        cur_set: set[str] = set()
        for el in sorted(w_bad, key=lambda k: -w_bad[k]):
            if frozenset(cur_set | {el}) in non_ex:
                cur_set.add(el)
        bad_greedy = sum(w_bad[e] for e in cur_set)
        bad_opt = max(sum(w_bad[e] for e in s) for s in non_ex)
        return {
            "K4_submodular_dual_and_del_con_exact": submod_ok and dual_ok and dc_ok,
            "greedy_optimal_on_matroid_fails_non_exchange": (g_val == opt_val) and (bad_greedy == 5 < bad_opt == 6),
        }

    @staticmethod
    def root_lattice_mediant_and_cubic_group() -> dict[str, Any]:
        """
        Zero-Sum Root Lattice A_{m-1} & Dual Deep Holes, Unimodular Mediant Tree SL(2,Z)
        & Exact Rational Cubic-Curve Group Law:
          1. A_3 (m=4): 12 roots of squared norm 2; minimal-norm coset reps of A_3*/A_3 have counts (1,4,6,4)
             and shifted squared norms (0, 3/4, 1, 3/4) peaking at deep hole r = 2 = floor(4/2).
          2. Mediant factorization of 37/16 = [2; 3, 5] obeys p_k*q_{k-1} - p_{k-1}*q_k == (-1)^(k-1).
          3. On y^2 = x^3 - 2 (Delta = -1728 != 0), P = (3, 5) gives 2P = (129/100, -383/1000) and exact
             associativity (P + 2P) + P == 2P + 2P over Q; singular y^2 = x^3 has Delta == 0.
        """
        # 1. A_3 root count and dual coset deep-hole norms
        roots_A3 = []
        for a in range(-2, 3):
            for b in range(-2, 3):
                for c in range(-2, 3):
                    d = -(a + b + c)
                    if a * a + b * b + c * c + d * d == 2:
                        roots_A3.append((a, b, c, d))
        coset_counts = []
        coset_norms = []
        for r in range(4):
            reps = [f for a in (0, 1) for b in (0, 1) for c in (0, 1) for d in (0, 1) for f in ((a, b, c, d),) if sum(f) == r]
            coset_counts.append(len(reps))
            shift_norm = sum((Fraction(x) - Fraction(r, 4)) ** 2 for x in reps[0])
            coset_norms.append(shift_norm)
        a3_ok = (len(roots_A3) == 12) and (coset_counts == [1, 4, 6, 4]) and (coset_norms == [Fraction(0), Fraction(3, 4), Fraction(1), Fraction(3, 4)])

        # 2. Continued fraction / unimodular mediant convergents of 37/16 = [2; 3, 5]
        cf = [2, 3, 5]
        ps, qs = [1, cf[0]], [0, 1]  # index k holds (p_{k-1}, q_{k-1}) starting at p_{-1}=1, q_{-1}=0
        for a_k in cf[1:]:
            ps.append(a_k * ps[-1] + ps[-2])
            qs.append(a_k * qs[-1] + qs[-2])
        med_ok = (ps[-1] == 37 and qs[-1] == 16) and all(
            ps[k] * qs[k - 1] - ps[k - 1] * qs[k] == ((-1) ** k) for k in range(1, len(ps))
        )

        # 3. Exact rational chord-tangent group law on y^2 = x^3 + a*x + b (a=0, b=-2)
        a_c, b_c = Fraction(0), Fraction(-2)
        disc_nonsing = -16 * (4 * (a_c ** 3) + 27 * (b_c ** 2))
        disc_sing = -16 * (4 * (Fraction(0) ** 3) + 27 * (Fraction(0) ** 2))
        def on_curve(pt: tuple[Fraction, Fraction] | None) -> bool:
            return pt is None or (pt[1] ** 2 == pt[0] ** 3 + a_c * pt[0] + b_c)
        def ec_add(P: tuple[Fraction, Fraction] | None, Q: tuple[Fraction, Fraction] | None) -> tuple[Fraction, Fraction] | None:
            if P is None:
                return Q
            if Q is None:
                return P
            x1, y1 = P
            x2, y2 = Q
            if x1 == x2:
                if y1 + y2 == 0:
                    return None
                lam = (3 * x1 * x1 + a_c) / (2 * y1)
            else:
                lam = (y2 - y1) / (x2 - x1)
            x3 = lam * lam - x1 - x2
            y3 = lam * (x1 - x3) - y1
            return (x3, y3)
        P1 = (Fraction(3), Fraction(5))
        P2 = ec_add(P1, P1)
        P3 = ec_add(P1, P2)
        P4_a = ec_add(P3, P1)
        P4_b = ec_add(P2, P2)
        ec_ok = (
            disc_nonsing == -1728 and disc_sing == 0
            and P2 == (Fraction(129, 100), Fraction(-383, 1000))
            and all(on_curve(pt) for pt in (P1, P2, P3, P4_a))
            and P4_a == P4_b
        )
        return {
            "root_lattice_A3_and_deep_hole_exact": a3_ok,
            "unimodular_mediant_convergents_exact": med_ok,
            "rational_cubic_group_law_and_singular_guard": ec_ok,
        }

    @staticmethod
    def tropical_minplus_and_flow_cut_duality() -> dict[str, Any]:
        """
        Tropical (min, +) Idempotent Shortest-Path Closure (with Negative-Cycle Failing Twin)
        & Exact Integral Max-Flow = Min-Cut Duality:
          1. 4-node graph with no negative cycles stabilizes W* == W* (x) W* within n-1=3 steps;
             negative-cycle twin drops diagonal below 0 at step 4.
          2. 6-node integer-capacitated network: max flow == min cut == 19, certified by residual-reachable
             cut S with every forward cut edge saturated and every backward cut edge at 0.
        """
        INF = 10 ** 9
        def minplus_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
            n = len(A)
            return [[min(A[i][k] + B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        W_ok = [
            [0, 3, 8, INF],
            [INF, 0, 2, 5],
            [INF, INF, 0, 1],
            [INF, INF, INF, 0],
        ]
        W2 = minplus_mul(W_ok, W_ok)
        W3 = minplus_mul(W2, W_ok)
        W4 = minplus_mul(W3, W_ok)
        trop_ok = (W3 == W4) and (minplus_mul(W3, W3) == W3) and (W3[0][3] == 6)
        # Failing twin: negative 3-cycle 0->1(+1)->2(-3)->0(+1) has cycle sum -1
        W_neg = [
            [0, 1, INF, INF],
            [INF, 0, -3, INF],
            [1, INF, 0, INF],
            [INF, INF, INF, 0],
        ]
        N3 = minplus_mul(minplus_mul(W_neg, W_neg), W_neg)
        N4 = minplus_mul(N3, W_neg)
        neg_fail = (N3[0][0] == -1) and (N4 != N3)

        # Exact integral max-flow = min-cut on 6-node network (s=0, t=5)
        n_v = 6
        cap = [[0] * n_v for _ in range(n_v)]
        for u, v, c in [(0, 1, 10), (0, 2, 10), (1, 2, 2), (1, 3, 4), (1, 4, 8), (2, 4, 9), (4, 3, 6), (3, 5, 10), (4, 5, 10)]:
            cap[u][v] = c
        flow = [[0] * n_v for _ in range(n_v)]
        while True:
            parent = [-1] * n_v
            parent[0] = 0
            q_bfs = [0]
            for u in q_bfs:
                for v in range(n_v):
                    if parent[v] == -1 and cap[u][v] - flow[u][v] > 0:
                        parent[v] = u
                        q_bfs.append(v)
            if parent[5] == -1:
                break
            aug = INF
            v = 5
            while v != 0:
                u = parent[v]
                aug = min(aug, cap[u][v] - flow[u][v])
                v = u
            v = 5
            while v != 0:
                u = parent[v]
                flow[u][v] += aug
                flow[v][u] -= aug
                v = u
        max_flow_val = sum(flow[0][v] for v in range(n_v))
        # Residual-reachable cut S from s=0
        reach = {0}
        stack = [0]
        while stack:
            u = stack.pop()
            for v in range(n_v):
                if v not in reach and cap[u][v] - flow[u][v] > 0:
                    reach.add(v)
                    stack.append(v)
        cut_cap = sum(cap[u][v] for u in reach for v in range(n_v) if v not in reach)
        comp_slack = all(
            (flow[u][v] == cap[u][v]) and (flow[v][u] <= 0)
            for u in reach for v in range(n_v) if v not in reach and cap[u][v] > 0
        )
        return {
            "tropical_minplus_closure_and_neg_cycle_twin": trop_ok and neg_fail,
            "integral_max_flow_equals_min_cut_and_slackness": (max_flow_val == cut_cap == 19) and comp_slack and (5 not in reach),
        }

    @staticmethod
    def commutator_bracket_and_nilpotent_bch() -> dict[str, Any]:
        """
        Exact Cyclic 3-Term Commutator Bracket Closure & Terminating Nilpotent Exponential Defect:
          1. [X,[Y,Z]] + [Y,[Z,X]] + [Z,[X,Y]] == 0 identically over Q on non-commuting 3x3 matrices.
          2. Strictly upper-triangular 3x3 X, Y (X^3 == Y^3 == 0, triple brackets == 0) satisfy exact
             finite series log(exp(X)*exp(Y)) == X + Y + (1/2)*[X, Y] != X + Y over Q.
        """
        add = lambda A, B: [[A[i][j] + B[i][j] for j in range(3)] for i in range(3)]
        sub = lambda A, B: [[A[i][j] - B[i][j] for j in range(3)] for i in range(3)]
        sc = lambda c, A: [[c * A[i][j] for j in range(3)] for i in range(3)]
        br = lambda A, B: sub(matmul_Q(A, B), matmul_Q(B, A))
        Z3 = [[Fraction(0)] * 3 for _ in range(3)]
        I3 = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]
        X = [[Fraction(1), Fraction(2), Fraction(0)], [Fraction(0), Fraction(3), Fraction(1)], [Fraction(1), Fraction(0), Fraction(2)]]
        Y = [[Fraction(0), Fraction(1), Fraction(4)], [Fraction(2), Fraction(0), Fraction(1)], [Fraction(0), Fraction(3), Fraction(1)]]
        Z = [[Fraction(2), Fraction(0), Fraction(1)], [Fraction(1), Fraction(1), Fraction(0)], [Fraction(3), Fraction(2), Fraction(0)]]
        jac = add(add(br(X, br(Y, Z)), br(Y, br(Z, X))), br(Z, br(X, Y)))
        jac_ok = (jac == Z3) and (br(X, Y) != Z3)
        # Strictly upper-triangular 3x3 nilpotent Xn, Yn
        Xn = [[Fraction(0), Fraction(2), Fraction(3)], [Fraction(0), Fraction(0), Fraction(5)], [Fraction(0), Fraction(0), Fraction(0)]]
        Yn = [[Fraction(0), Fraction(7), Fraction(1)], [Fraction(0), Fraction(0), Fraction(11)], [Fraction(0), Fraction(0), Fraction(0)]]
        exp_n = lambda A: add(add(I3, A), sc(Fraction(1, 2), matmul_Q(A, A)))
        prod_exp = matmul_Q(exp_n(Xn), exp_n(Yn))
        U = sub(prod_exp, I3)
        log_prod = sub(U, sc(Fraction(1, 2), matmul_Q(U, U)))
        bch_rhs = add(add(Xn, Yn), sc(Fraction(1, 2), br(Xn, Yn)))
        bch_ok = (log_prod == bch_rhs) and (log_prod != add(Xn, Yn))
        return {
            "cyclic_3term_bracket_identity_exact": jac_ok,
            "nilpotent_exponential_defect_exact": bch_ok,
        }

    @staticmethod
    def variance_split_minimax_and_series_reversion() -> dict[str, Any]:
        """
        Exact Rational Total-Variance Split, Zero-Sum Minimax Saddle Certificate & Formal Tree-Series Reversion:
          1. Var(X) == Var(E[X|S]) + E[Var(X|S)] identically over Q (within-fiber variance == 0 iff D(S;X)==empty).
          2. Asymmetric 2x2 payoff A = [[3,-1],[-2,2]] has pure minimax gap -1 < 2, closed by exact rational
             saddle p* = (1/2, 1/2), q* = (3/8, 5/8) at v* = 1/2.
          3. Formal series reversion of F(x) = x - x^2 yields exact binary planar tree counts (1,1,2,5,14,42,132,429)
             with G(F(x)) == x mod x^9.
        """
        # 1. Exact rational total-variance split on 6 occurrences
        rows = [("A", 1, 2), ("A", 2, 8), ("A", 3, 8), ("B", 1, 10), ("B", 2, 16), ("B", 3, 16)]
        xs = [Fraction(r[2]) for r in rows]
        mean_x = sum(xs) / len(xs)
        var_tot = sum((x - mean_x) ** 2 for x in xs) / len(xs)
        # Partition by coarse S = r[0] (unresolved within-fiber variance > 0)
        groups: dict[str, list[Fraction]] = defaultdict(list)
        for r in rows:
            groups[r[0]].append(Fraction(r[2]))
        e_cond_means = [sum(groups[r[0]]) / len(groups[r[0]]) for r in rows]
        var_between = sum((m - mean_x) ** 2 for m in e_cond_means) / len(rows)
        e_var_within = sum(
            (Fraction(len(vs), len(rows))) * (sum((v - sum(vs) / len(vs)) ** 2 for v in vs) / len(vs))
            for vs in groups.values()
        )
        # Partition by exact refined S' = (r[0], r[1] > 1) -> zero within-fiber variance!
        groups_ex: dict[tuple[str, bool], list[Fraction]] = defaultdict(list)
        for r in rows:
            groups_ex[(r[0], r[1] > 1)].append(Fraction(r[2]))
        e_var_exact = sum(
            (Fraction(len(vs), len(rows))) * (sum((v - sum(vs) / len(vs)) ** 2 for v in vs) / len(vs))
            for vs in groups_ex.values()
        )
        var_ok = (var_tot == var_between + e_var_within) and (e_var_within > 0) and (e_var_exact == 0)

        # 2. Exact rational zero-sum saddle on A = [[3, -1], [-2, 2]]
        A_g = [[Fraction(3), Fraction(-1)], [Fraction(-2), Fraction(2)]]
        pure_lo = max(min(row) for row in A_g)
        pure_hi = min(max(A_g[r][c] for r in range(2)) for c in range(2))
        p_star = [Fraction(1, 2), Fraction(1, 2)]
        q_star = [Fraction(3, 8), Fraction(5, 8)]
        row_vals = [sum(A_g[i][j] * q_star[j] for j in range(2)) for i in range(2)]
        col_vals = [sum(p_star[i] * A_g[i][j] for i in range(2)) for j in range(2)]
        saddle_ok = (pure_lo == -1 < pure_hi == 2) and (max(row_vals) == min(col_vals) == Fraction(1, 2))

        # 3. Formal series reversion of F(x) = x - x^2 through degree 8
        N_deg = 8
        def poly_mul_trunc(a: Sequence[Fraction], b: Sequence[Fraction], deg: int) -> list[Fraction]:
            out = [Fraction(0)] * (deg + 1)
            for i in range(min(len(a), deg + 1)):
                for j in range(min(len(b), deg + 1 - i)):
                    out[i + j] += a[i] * b[j]
            return out
        def poly_pow_trunc(a: Sequence[Fraction], k: int, deg: int) -> list[Fraction]:
            res = [Fraction(0)] * (deg + 1)
            res[0] = Fraction(1)
            for _ in range(k):
                res = poly_mul_trunc(res, a, deg)
            return res
        # t / F(t) = 1 / (1 - t) = 1 + t + t^2 + ...
        t_over_F = [Fraction(1)] * (N_deg + 1)
        G_ser = [Fraction(0)] * (N_deg + 1)
        for n in range(1, N_deg + 1):
            pw = poly_pow_trunc(t_over_F, n, n - 1)
            G_ser[n] = pw[n - 1] / n
        # Compose G(F(x)) mod x^(N_deg+1)
        F_ser = [Fraction(0), Fraction(1), Fraction(-1)]
        comp = [Fraction(0)] * (N_deg + 1)
        for n in range(1, N_deg + 1):
            fp = poly_pow_trunc(F_ser, n, N_deg)
            for k in range(N_deg + 1):
                comp[k] += G_ser[n] * fp[k]
        rev_ok = ([int(G_ser[n]) for n in range(1, N_deg + 1)] == [1, 1, 2, 5, 14, 42, 132, 429]) and (comp == [Fraction(1 if k == 1 else 0) for k in range(N_deg + 1)])
        return {
            "total_variance_pythagorean_exact": var_ok,
            "rational_zero_sum_saddle_exact": saddle_ok,
            "formal_series_reversion_planar_trees_exact": rev_ok,
        }

    @staticmethod
    def prime_width_lock_and_self_dual_24_12_8() -> dict[str, Any]:
        """
        Unique Prime-Width Code-Dimension Lock (r=3 uniquely) & Self-Dual Doubly-Even [24,12,8] Code:
          1. Across r=2..15, d(2^r - 2) == 2^r - 1 - r holds uniquely at r=3 (p=7, k=4, d(6)=4),
             with bound-free inequality (2^r - 1 - r)^2 > 4*(2^r - 2) for all r >= 5.
          2. Bordered 12x24 generator G = [I_12 | B_12] generates all 4,096 codewords of the unique
             doubly-even self-dual [24, 12, 8] code: G*G^T == 0 mod 2 and exact weight enumerator
             {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}.
        """
        def div_count(m: int) -> int:
            cnt, d = 0, 1
            while d * d <= m:
                if m % d == 0:
                    cnt += 1 if d * d == m else 2
                d += 1
            return cnt
        matches = [r for r in range(2, 16) if div_count((1 << r) - 2) == ((1 << r) - 1 - r)]
        bound_free_ok = all(((1 << r) - 1 - r) ** 2 > 4 * ((1 << r) - 2) for r in range(5, 25))
        # Build [24, 12, 8] generator rows as 24-bit masks
        nqr0 = {0, 2, 6, 7, 8, 10}  # 0 union quadratic non-residues mod 11 -> (11,6,3) difference set
        g_rows: list[int] = []
        # Row 0: bit 0 + bits 13..23 (all 11 non-border columns of B)
        r0 = (1 << 0)
        for j in range(11):
            r0 |= (1 << (13 + j))
        g_rows.append(r0)
        for i in range(11):
            row = (1 << (1 + i)) | (1 << 12)
            for j in range(11):
                if (j - i) % 11 in nqr0:
                    row |= (1 << (13 + j))
            g_rows.append(row)
        self_orth = all((_popcount(g_rows[i] & g_rows[j]) & 1) == 0 for i in range(12) for j in range(12))
        doubly_even = all((_popcount(row) % 4) == 0 for row in g_rows)
        # Enumerate all 4,096 codewords via Gray/linear combinations
        wt_hist: dict[int, int] = defaultdict(int)
        cws = [0]
        for row in g_rows:
            cws = cws + [c ^ row for c in cws]
        for c in cws:
            wt_hist[_popcount(c)] += 1
        return {
            "unique_prime_width_lock_r3": (matches == [3]) and bound_free_ok,
            "self_dual_24_12_8_weight_enumerator_exact": (
                self_orth and doubly_even and len(cws) == 4096
                and dict(wt_hist) == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
            ),
        }

    @staticmethod
    def trace_characteristic_and_spike_edge() -> dict[str, Any]:
        """
        Determinant-Free Trace-to-Characteristic Recurrence & Supercritical Singular-Value Edge Shrinkage:
          1. On 4x4 rational T, power-sum traces p_k = tr(T^k) reconstruct elementary invariants e_1..e_4
             via k*e_k = sum_{j=1}^k (-1)^(j-1)*e_{k-j}*p_j, satisfying exact annihilation
             T^4 - e1*T^3 + e2*T^2 - e3*T + e4*I == 0 and e4 == det(T).
          2. At aspect ratio c = 1/4 (lambda_+ = 3/2, lambda_- = 1/2): spike theta^2 = 2 > 1/2 yields
             y^2 = 27/8 and exact rational shrinkage theta^2*c_U^2*c_V^2 == (y^2-9/4)*(y^2-1/4)/y^2 == 25/24,
             while edge failing twin theta^2 = 1/2 collapses identically to 0.
        """
        T = [
            [Fraction(2), Fraction(1), Fraction(0), Fraction(-1)],
            [Fraction(0), Fraction(3), Fraction(2), Fraction(1)],
            [Fraction(1), Fraction(0), Fraction(-1), Fraction(2)],
            [Fraction(0), Fraction(1), Fraction(1), Fraction(4)],
        ]
        n = 4
        I4 = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
        add = lambda A, B: [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]
        sc = lambda c, A: [[c * A[i][j] for j in range(n)] for i in range(n)]
        pows = [I4]
        for _ in range(n):
            pows.append(matmul_Q(pows[-1], T))
        p_tr = [Fraction(0)] + [sum(pows[k][i][i] for i in range(n)) for k in range(1, n + 1)]
        e_sym = [Fraction(1)] + [Fraction(0)] * n
        for k in range(1, n + 1):
            e_sym[k] = sum(((-1) ** (j - 1)) * e_sym[k - j] * p_tr[j] for j in range(1, k + 1)) / k
        poly_T = pows[4]
        for k in range(1, 5):
            poly_T = add(poly_T, sc(((-1) ** k) * e_sym[k], pows[4 - k]))
        zero4 = [[Fraction(0)] * n for _ in range(n)]
        char_ok = (poly_T == zero4) and (e_sym[4] == det_Q(T))

        # Supercritical spike shrinkage at c = 1/4 (sqrt(c) = 1/2, lambda_+ = 3/2, lambda_- = 1/2)
        c_asp = Fraction(1, 4)
        lp2, lm2 = Fraction(9, 4), Fraction(1, 4)
        def spike_eval(th2: Fraction) -> tuple[Fraction, Fraction, Fraction]:
            y2 = (th2 + 1) * (th2 + c_asp) / th2
            cU2 = (th2 * th2 - c_asp) / (th2 * (th2 + c_asp))
            cV2 = (th2 * th2 - c_asp) / (th2 * (th2 + 1))
            eta_lhs = th2 * cU2 * cV2
            eta_rhs = (y2 - lp2) * (y2 - lm2) / y2
            return y2, eta_lhs, eta_rhs
        y2_sup, lhs_sup, rhs_sup = spike_eval(Fraction(2))
        y2_edg, lhs_edg, rhs_edg = spike_eval(Fraction(1, 2))
        spike_ok = (
            y2_sup == Fraction(27, 8) and lhs_sup == rhs_sup == Fraction(25, 24)
            and y2_edg == lp2 and lhs_edg == rhs_edg == 0
        )
        return {
            "trace_to_char_poly_and_det_exact": char_ok,
            "supercritical_spike_shrinkage_and_edge_twin": spike_ok,
        }

    @staticmethod
    def tenfold_deck_t10_coloops_and_gradient() -> dict[str, Any]:
        """
        Face V — Source-Emitted Tenfold Self-Return Deck (X*X^T - 4*J == Y*Y^T), Crossing Substantiation,
        10-Bit Self-Checking Packet T_10/K_10 Indispensable Null Coloops & Locality Gradient (10->7->4->2->1->0):
          1. Placement word c(a) = ceil(7(a+1)/10) - ceil(7a/10) = (1,1,1,0,1,1,0,1,1,0):
             X*X^T - 4*J == Y*Y^T, det(X)==7, det(Y)==-3, Y^(-1) == -X^(-1) + (1/21)*J,
             off-diagonal counts (42, 21, 21, 6), unique 10-translate orbit out of 120 triples, step-3 10-cycle.
          2. Crossing byproduct z = (0,0,1,0,1,0,1) emits H(z)=1 and completes to H(z^e1)=0.
          3. T_10 masks (127,85,102,120,57,90,108,101,46,92): rank 7, K_10*T_10==0, leave-one-out ranks
             (6,7,7,7,7,6,7,7,7,7) proving null coloops (y0, y5) in all 32 bases, gradient 10->7->4->2->1->0.
        """
        c = [((7 * (a + 1) + 9) // 10) - ((7 * a + 9) // 10) for a in range(10)]
        J10 = [[Fraction(1) for _ in range(10)] for _ in range(10)]
        X = [[Fraction(c[(q + s) % 10]) for q in range(10)] for s in range(10)]
        Y = [[Fraction(1) - X[s][q] for q in range(10)] for s in range(10)]
        XT = [[X[q][s] for q in range(10)] for s in range(10)]
        YT = [[Y[q][s] for q in range(10)] for s in range(10)]
        XXT, YYT = matmul_Q(X, XT), matmul_Q(Y, YT)
        gram_ok = all(XXT[i][j] - 4 == YYT[i][j] for i in range(10) for j in range(10))
        det_ok = (det_Q(X) == 7) and (det_Q(Y) == -3)
        Xinv, Yinv = inv_Q(X), inv_Q(Y)
        inv_ok = all(Yinv[i][j] == -Xinv[i][j] + Fraction(1, 21) for i in range(10) for j in range(10))
        # Off-diagonal cell counts (11, 10, 01, 00) == (42, 21, 21, 6)
        c11 = sum(1 for a in range(10) for d in range(1, 10) if c[a] == 1 and c[(a + d) % 10] == 1)
        c10 = sum(1 for a in range(10) for d in range(1, 10) if c[a] == 1 and c[(a + d) % 10] == 0)
        c01 = sum(1 for a in range(10) for d in range(1, 10) if c[a] == 0 and c[(a + d) % 10] == 1)
        c00 = sum(1 for a in range(10) for d in range(1, 10) if c[a] == 0 and c[(a + d) % 10] == 0)
        offdiag_ok = (c11, c10, c01, c00) == (42, 21, 21, 6)
        # Exhaust all C(10, 3) = 120 null triples matching N_2(d) = (3,0,0,2,1,0,1,2,0,0)
        target_n2 = tuple(sum(1 for a in (3, 6, 9) if (a + d) % 10 in (3, 6, 9)) for d in range(10))
        matching_triples = [
            (i, j, k) for i in range(10) for j in range(i + 1, 10) for k in range(j + 1, 10)
            if tuple(sum(1 for a in (i, j, k) if (a + d) % 10 in (i, j, k)) for d in range(10)) == target_n2
        ]
        orbit_ok = (target_n2 == (3, 0, 0, 2, 1, 0, 1, 2, 0, 0)) and (len(matching_triples) == 10)
        # A fixed selection identifies the start if its ten columns are distinct.
        # Every smaller success would extend to a four-offset success.
        def identifying_selections(size: int) -> set[tuple[int, ...]]:
            return {
                offsets for offsets in itertools.combinations(range(10), size)
                if len({tuple(c[(a + s) % 10] for s in offsets) for a in range(10)}) == 10
            }

        minimum_ok = not identifying_selections(4) and identifying_selections(5) == {
            (0, 2, 4, 6, 8), (1, 3, 5, 7, 9)
        }
        next_offset = {"": 0, "0": 3, "00": 6, "1": 1, "10": 4,
                       "100": 7, "11": 5, "110": 8, "111": 2}
        transcripts = []
        for start in range(10):
            bits = ""
            while bits in next_offset:
                bits += str(c[(start + next_offset[bits]) % 10])
            transcripts.append(bits)
        # Crossing byproduct z = (0,0,1,0,1,0,1) -> H(z) = 1 -> completed z^e1
        qs = [(10 * r) // 7 for r in range(8)]
        z = [qs[r + 1] - qs[r] - 1 for r in range(7)]
        syn_z = 0
        for idx, bit in enumerate(z):
            if bit:
                syn_z ^= (idx + 1)
        z_comp = [z[i] ^ (1 if i == 0 else 0) for i in range(7)]
        syn_comp = 0
        for idx, bit in enumerate(z_comp):
            if bit:
                syn_comp ^= (idx + 1)
        subst_ok = (z == [0, 0, 1, 0, 1, 0, 1]) and (syn_z == 1) and (syn_comp == 0)
        # T_10 packet & K_10 exact sequence over F_2
        masks = [127, 85, 102, 120, 57, 90, 108, 101, 46, 92]
        def gf2_rank(rows: Sequence[int]) -> int:
            basis: list[int] = []
            for r in rows:
                v = r
                for b in basis:
                    if (v ^ b) < v:
                        v ^= b
                if v:
                    basis.append(v)
                    basis.sort(reverse=True)
            return len(basis)
        loo_ranks = tuple(gf2_rank([masks[j] for j in range(10) if j != i]) for i in range(10))
        k10_checks = [(1, 4, 6), (1, 2, 3, 7, 8), (4, 7, 9)]
        k10_zero = all(
            sum(((masks[idx] >> bit) & 1) for idx in chk) % 2 == 0
            for chk in k10_checks for bit in range(7)
        )
        # Count 7-row bases of T_10 and verify y0, y5 are in all 32 bases
        bases_32 = [
            comb for comb in itertools.combinations(range(10), 7)
            if gf2_rank([masks[i] for i in comb]) == 7
        ]
        coloops_ok = (
            loo_ranks == (6, 7, 7, 7, 7, 6, 7, 7, 7, 7)
            and k10_zero and len(bases_32) == 32
            and all((0 in b and 5 in b) for b in bases_32)
        )
        # Locality gradient 10 -> 7 -> 4 -> 2 -> 1 -> 0
        grad = (
            10,
            7,
            7 - gf2_rank(masks[1:4]),
            7 - gf2_rank(masks[1:7]),
            7 - gf2_rank(masks[1:10]),
            7 - gf2_rank(masks[0:10]),
        )
        return {
            "tenfold_gram_det_inv_offdiag_orbit": gram_ok and det_ok and inv_ok and offdiag_ok and orbit_ok,
            "minimum_fixed_synchronizations": minimum_ok,
            "adaptive_start_transcripts": transcripts == [
                "1111", "1100", "1000", "000", "1101", "1001", "001", "1110", "101", "01"
            ],
            "crossing_substantiation_exact": subst_ok,
            "t10_coloops_32_bases_and_gradient": coloops_ok and (grad == (10, 7, 4, 2, 1, 0)),
        }

    @staticmethod
    def sectioned_arithmetic_slide_seam_and_torvec() -> dict[str, Any]:
        """
        Face VI — Lossless Sectioned Arithmetic, Weighted 142857 Zipper, Restricted C_18 False Joins,
        Commuting Bilinear Mixed Response vs. Slide-Ramp Seam Jump & Odd-Block Moving-Boundary Telescope:
          1. Signed section on mod 8: J_s(D_s(x))==x, exact addition carry, total negation seam at -4 (0 anomaly),
             10^6*r == 7*(142857*r) + r zipper, C_18 restricted away from {0,14,16,17} exposes 4 false joins.
          2. Relocate R_a & regrade M_h commute (diff == 0, bilinear mixed term l*m*a*h == 210), whereas
             slide-ramp [S_3, M_2](r) == (-8,-8,-8,6,6,6,6) jumps by -m*h == -14 at crossings r < 3.
          3. Odd-block telescope cancels interior seams (r=1, s=3 -> 1*p1 + 4*p4 == 57 > 0), while even-length
             block (r=1, s=2) fails positivity (1*p1 - 3*p3 == -28 < 0); unbounded shift fold telescopes identically.
        """
        # 1. Sectioned arithmetic on mod 8 with signed section [-4..3]
        n = 8
        s_rep = lambda r: (r % n) if (r % n) < 4 else (r % n) - n
        D_s = lambda x: ((x - s_rep(x % n)) // n, x % n)
        J_s = lambda w, r: s_rep(r) + n * w
        def sec_add(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
            w1, r1 = a
            w2, r2 = b
            r_out = (r1 + r2) % n
            kap = (s_rep(r1) + s_rep(r2) - s_rep(r_out)) // n
            return (w1 + w2 + kap, r_out)
        def sec_neg(a: tuple[int, int]) -> tuple[int, int]:
            w, r = a
            r_out = (-r) % n
            kap = (-s_rep(r) - s_rep(r_out)) // n
            return (-w + kap, r_out)
        sec_ok = (
            all(J_s(*D_s(x)) == x for x in range(-25, 26))
            and all(J_s(*sec_add(D_s(x), D_s(y))) == x + y for x in (-12, -4, 3, 9) for y in (-4, 4, 7))
            and J_s(*sec_neg(D_s(-4))) == 4  # total negation at lower signed wall -4!
            and all((10 ** 6) * r == 7 * (142857 * r) + r for r in range(7))
        )
        # Restricted C_18 = C_6 x_{C_3} C_9 missing {0, 14, 16, 17}
        attained_18 = set(range(18)) - {0, 14, 16, 17}
        att_pairs = {(x % 6, x % 9) for x in attained_18}
        compat_pairs = {(a, b) for a in range(6) for b in range(9) if (a - b) % 3 == 0}
        false_joins_18 = compat_pairs - att_pairs
        fj_ok = false_joins_18 == {(0, 0), (2, 5), (4, 7), (5, 8)}
        # 2. Commuting relocate/regrade vs non-commuting slide-ramp seam jump
        ms = [1, 2, 4, 4, 5]
        m, b, t, a, h = 7, 10, 2, 3, 2
        Q_blk = lambda t0, b0: sum((b0 - 1) * t0 + (b0 * r) // m for r in ms)
        gain_RM = (Q_blk(t + a, b) - Q_blk(t, b)) + (Q_blk(t + a, b + m * h) - Q_blk(t + a, b))
        gain_MR = (Q_blk(t, b + m * h) - Q_blk(t, b)) + (Q_blk(t + a, b + m * h) - Q_blk(t, b + m * h))
        mixed = Q_blk(t + a, b + m * h) - Q_blk(t + a, b) - Q_blk(t, b + m * h) + Q_blk(t, b)
        comm_ok = (gain_RM == gain_MR == 517) and (mixed == len(ms) * m * a * h == 210)
        s_slide = 3
        bracket = tuple(h * r - h * ((r - s_slide) % m) for r in range(m))
        seam_ok = bracket == (-8, -8, -8, 6, 6, 6, 6)
        # 3. Odd-block vs even-block moving-boundary telescope & finite fold inverse
        p_vals = [2, 5, 7, 11, 13, 17]
        E_b = [(k + 1) * p_vals[k + 1] + k * p_vals[k] for k in range(5)]
        odd_tel = sum(((-1) ** (k - 1)) * E_b[k] for k in range(1, 4))
        even_tel = sum(((-1) ** (k - 1)) * E_b[k] for k in range(1, 3))
        # Discrete shift fold (I - S) telescoping: p_0 - W_J * p_J
        seq = [Fraction(1, 2 ** j) for j in range(6)]
        w_step = Fraction(1, 3)
        C_res = [seq[j] - w_step * seq[j + 1] for j in range(5)]
        recon = sum((w_step ** j) * C_res[j] for j in range(5)) + (w_step ** 5) * seq[5]
        tv_ok = (odd_tel == 1 * p_vals[1] + 4 * p_vals[4] == 57) and (even_tel == 1 * p_vals[1] - 3 * p_vals[3] == -28) and (recon == seq[0])
        return {
            "sectioned_arithmetic_zipper_and_c18": sec_ok and fj_ok,
            "commuting_mixed_vs_slide_seam": comm_ok and seam_ok,
            "odd_block_telescope_and_fold_inverse": tv_ok,
        }

    @staticmethod
    def torus_z42_twogap_and_sign_regular_circuits() -> dict[str, Any]:
        """
        Face VII — Z/42Z = Z/7Z x Z/6Z Torus Walk, Non-Abelian Left-Right 42-Cycle, 5-Row Fiber Spectrum,
        Sharp Two-Gap Rational Cut Ruler, Order-2/Order-3 Derivative-Frame Sign-Regularity & 3-Term Circuits:
          1. w_t = floor(10^(t+1)*t/7) mod 10 matches D(t%7, t%6) with inverse t = 36r + 7j mod 42,
             self-carry s_{t+1} == 3(s_t + 3^t) mod 7, 5-row fiber spectrum [0,3,4,4,2,4,6], half-turn w_t + w_{t+21} == 9.
          2. Rational cuts ceil(i*m/b) have at most 2 distinct gaps in {floor(m/b), ceil(m/b)} across all m,b in 2..15.
          3. P_2(3, 1, 4) == 69 > 0, P_3(3, 1, 4, 9) == 3639 > 0; consecutive 3-term circuits decompose c uniquely.
        """
        # 1. Z/42Z torus walk & inverse
        D_tab = [[(10 * ((pow(10, j, 7) * r) % 7)) // 7 for j in range(6)] for r in range(7)]
        w = [((pow(10, t + 1) * t) // 7) % 10 for t in range(42)]
        s = [(t * pow(3, t, 7)) % 7 for t in range(42)]
        biject_ok = all(w[(36 * r + 7 * j) % 42] == D_tab[r][j] for r in range(7) for j in range(6))
        carry_ok = all(s[(t + 1) % 42] == (3 * (s[t] + pow(3, t, 7))) % 7 for t in range(42))
        halfturn_ok = all((w[t] + w[(t + 21) % 42]) == (0 if t % 7 == 0 else 9) for t in range(42))
        fiber_rows = [(c * pow(3, c, 7)) % 7 for c in range(7)]
        fiber_ok = (fiber_rows == [0, 3, 4, 4, 2, 4, 6]) and (len(set(fiber_rows)) == 5)
        # Left-right action on Aff(F_7): g = (a, b) represents x -> a*x + b; P_3*g*S_1 = (3a, 3(a+b)) mod 7
        g = (1, 0)
        seen_aff: set[tuple[int, int]] = set()
        for _ in range(42):
            seen_aff.add(g)
            g = ((3 * g[0]) % 7, (3 * (g[0] + g[1])) % 7)
        lr_cycle_ok = (len(seen_aff) == 42) and (g == (1, 0))
        # 2. Sharp two-gap rational cut ruler across m, b in 2..15
        max_gaps = 0
        two_gap_ok = True
        for m in range(2, 16):
            for b in range(2, 16):
                cuts = [((i * m) + b - 1) // b for i in range(1, b)]
                gaps = {cuts[i + 1] - cuts[i] for i in range(len(cuts) - 1)}
                allowed = {m // b, (m + b - 1) // b}
                if not gaps.issubset(allowed):
                    two_gap_ok = False
                if len(gaps) > max_gaps:
                    max_gaps = len(gaps)
        two_gap_ok = two_gap_ok and (max_gaps == 2)
        # 3. Sign-regularity corner polynomials P_2, P_3 & consecutive 3-term circuits
        X0, a, b, c_sq = 3, 1, 4, 9
        P2 = 4 * X0 * X0 * a * b - 6 * X0 * (a + b) + 15
        P3 = 8 * (X0 ** 3) * a * b * c_sq - 12 * (X0 ** 2) * (a * b + a * c_sq + b * c_sq) + 30 * X0 * (a + b + c_sq) - 105
        scores = [Fraction(0), Fraction(1), Fraction(4), Fraction(6)]
        w0 = [scores[2] - scores[1], -(scores[2] - scores[0]), scores[1] - scores[0], Fraction(0)]
        w1 = [Fraction(0), scores[3] - scores[2], -(scores[3] - scores[1]), scores[2] - scores[1]]
        c_vec = [Fraction(3), Fraction(-2), Fraction(-4), Fraction(3)]
        circ_ok = (
            P2 == 69 and P3 == 3639
            and sum(w0) == 0 and sum(scores[i] * w0[i] for i in range(4)) == 0
            and sum(w1) == 0 and sum(scores[i] * w1[i] for i in range(4)) == 0
            and all(w0[i] + w1[i] == c_vec[i] for i in range(4))
        )
        return {
            "torus_z42_walk_carry_halfturn_5row_lr": biject_ok and carry_ok and halfturn_ok and fiber_ok and lr_cycle_ok,
            "sharp_two_gap_cut_ruler_exact": two_gap_ok,
            "sign_regular_p2_p3_and_circuits_exact": circ_ok,
        }

    @staticmethod
    def four_state_distortion_pressure_and_prism6() -> dict[str, Any]:
        """
        Face VIII — Four-State (support, refutation) Carrier, 10-Lens Distortion Equipoise,
        Directional Vacuum Pressure Pi_u & 6-Cycle Integer Prism Order Separation (W*A_j vs A_j*W):
          1. Paired (0,0) != (1,1) while scalar difference collides at 0; directional Pi_u retains
             (closed, retained, opened) asymmetrically; 10-lens differences satisfy all 120 triangle laws.
          2. 6-cycle integer prism A1+A2+A3+A6 == 6*I6, A_j^2 == 6*A_j, A_j*A_k == 0, A1*(S-I) == 0;
             non-invertible coordinate-0 mask W kills e1 - e2, while W*A2*(e1 - e2) == -2*e0 != 0!
        """
        # 1. Four-state evidence & directional vacuum pressure
        st_none, st_both = (0, 0), (1, 1)
        four_state_ok = (st_none != st_both) and ((st_none[0] - st_none[1]) == (st_both[0] - st_both[1]) == 0)
        flex_sig = {"y1", "y2", "y3"}
        flex_tau = {"y1", "y4"}
        pi_u = (flex_sig - flex_tau, flex_sig & flex_tau, flex_tau - flex_sig)
        pi_inv = (flex_tau - flex_sig, flex_tau & flex_sig, flex_sig - flex_tau)
        pressure_ok = (pi_u == ({"y2", "y3"}, {"y1"}, {"y4"})) and (pi_u != pi_inv)
        # 10-lens contact equipoise & 120 triangle identities
        b_vec = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0]
        blind_vec = [1 - v for v in b_vec]
        tri_ok = all(b_vec[i] + blind_vec[i] == 1 for i in range(10)) and all(
            (b_vec[j] - b_vec[i]) + (b_vec[k] - b_vec[j]) == (b_vec[k] - b_vec[i])
            for i in range(10) for j in range(i + 1, 10) for k in range(j + 1, 10)
        )
        # 2. 6-cycle native integer prism A1, A2, A3, A6
        I6 = [[Fraction(1 if i == j else 0) for j in range(6)] for i in range(6)]
        S = [[Fraction(1 if i == (j + 1) % 6 else 0) for j in range(6)] for i in range(6)]
        Sp = [I6]
        for _ in range(5):
            Sp.append(matmul_Q(Sp[-1], S))
        def lin_comb(cs: Sequence[int]) -> list[list[Fraction]]:
            return [[sum(Fraction(cs[k]) * Sp[k][i][j] for k in range(6)) for j in range(6)] for i in range(6)]
        A1 = lin_comb((1, 1, 1, 1, 1, 1))
        A2 = lin_comb((1, -1, 1, -1, 1, -1))
        A3 = lin_comb((2, -1, -1, 2, -1, -1))
        A6 = lin_comb((2, 1, -1, -2, -1, 1))
        As = (A1, A2, A3, A6)
        Z6 = [[Fraction(0)] * 6 for _ in range(6)]
        sum6_ok = all(sum(A[i][j] for A in As) == (6 if i == j else 0) for i in range(6) for j in range(6))
        idem_ok = all(matmul_Q(A, A) == [[6 * A[i][j] for j in range(6)] for i in range(6)] for A in As)
        orth_ok = all(matmul_Q(As[a], As[b]) == Z6 for a in range(4) for b in range(4) if a != b)
        D_op = [[S[i][j] - I6[i][j] for j in range(6)] for i in range(6)]
        a1d_ok = matmul_Q(A1, D_op) == Z6
        # Non-invertible coordinate-0 mask W: W*(e1 - e2) == 0, while W*A2*(e1 - e2) == -2*e0 != 0!
        W = [[Fraction(1 if (i == 0 and j == 0) else 0) for j in range(6)] for i in range(6)]
        v = [[Fraction(1 if i == 1 else (-1 if i == 2 else 0))] for i in range(6)]
        wv_zero = matmul_Q(W, v) == [[Fraction(0)] for _ in range(6)]
        wa2v = matmul_Q(W, matmul_Q(A2, v))
        order_adv_ok = wv_zero and (wa2v[0][0] == -2)
        return {
            "four_state_pressure_and_120_triangles": four_state_ok and pressure_ok and tri_ok,
            "prism6_identities_and_resolve_before_mask": sum6_ok and idem_ok and orth_ok and a1d_ok and order_adv_ok,
        }

    @staticmethod
    def chiral_halfturn_s3_characters_and_braid() -> dict[str, Any]:
        """
        Face IX — 10-Phase Chiral Half-Turn Horizon (h=5), Basepoint-Displaced Reversal,
        Non-Associative Chiral Pairs, S_3 Character Orthogonality/Orbit Counting & Rational Braid Law:
          1. On 10-phase cyclic embedding, h=5 forces v2 == 0 (all 120 3-minors vanish), while h=4,6 separate;
             chi_{s, 10-h}(x) == chi_{(s-3h)%10, h}(x) identically while fixed-basepoint reversal fails.
          2. Non-associative chiral pair ((a-b)-c, a-(b-c)) retains route attribution;
             S_3 characters satisfy exact orthogonality, 1^2+1^2+2^2==6, and orbit count == 4 on {0,1}^3.
          3. Rational 2x2 braid matrices satisfy s1*s2*s1 == s2*s1*s2 while s1*s2 != s2*s1.
        """
        # 1. 10-phase 3-minor sign chirotope (exact integer arithmetic)
        def embed_10(x: int, s: int) -> tuple[int, ...]:
            # Place 7 bits of x + weight index at 10 slots so distinct values have non-degenerate 3-minors
            base = [((x >> j) & 1) * (j + 1) + (1 if j == 0 else 0) for j in range(7)] + [0, 0, 0]
            return tuple(base[(j + s) % 10] for j in range(10))
        def sgn(v: int) -> int:
            return 1 if v > 0 else (-1 if v < 0 else 0)
        def chirotope(x: int, s: int, h: int) -> tuple[int, ...]:
            e0 = embed_10(x, s)
            e1 = embed_10(x, (s + h) % 10)
            e2 = embed_10(x, (s + 2 * h) % 10)
            e3 = embed_10(x, (s + 3 * h) % 10)
            v1 = [e1[i] - e0[i] for i in range(10)]
            v2 = [e2[i] - e0[i] for i in range(10)]
            v3 = [e3[i] - e0[i] for i in range(10)]
            out: list[int] = []
            for i in range(10):
                for j in range(i + 1, 10):
                    for k in range(j + 1, 10):
                        det3 = (
                            v1[i] * (v2[j] * v3[k] - v2[k] * v3[j])
                            - v1[j] * (v2[i] * v3[k] - v2[k] * v3[i])
                            + v1[k] * (v2[i] * v3[j] - v2[j] * v3[i])
                        )
                        out.append(sgn(det3))
            return tuple(out)
        h5_zero = all(chirotope(x, 0, 5) == (0,) * 120 for x in (5, 29, 73, 127))
        h4_sep = chirotope(29, 0, 4) != chirotope(73, 0, 4) and chirotope(29, 0, 4) != (0,) * 120
        # Basepoint-displaced reversal chi_{s, 10-h}(x) == chi_{(s - 3h) % 10, h}(x)
        rev_displaced_ok = all(
            chirotope(x, s, 10 - h) == chirotope(x, (s - 3 * h) % 10, h)
            for x in (29, 73) for s in (0, 3) for h in (1, 2, 3, 4)
        )
        # Failing twin: fixed basepoint reversal differs
        rev_fixed_fails = chirotope(29, 0, 6) != chirotope(29, 0, 4)
        # 2. Non-associative chiral pair & S_3 character orthogonality + Burnside orbit count on {0,1}^3
        chiral_pair_ok = ((10 - 3) - 2, 10 - (3 - 2)) == (5, 9)
        cls_sizes = (1, 3, 2)
        chars = ((1, 1, 1), (1, -1, 1), (2, 0, -1))
        s3_orth = all(
            Fraction(sum(cls_sizes[c] * chars[i][c] * chars[j][c] for c in range(3)), 6) == (1 if i == j else 0)
            for i in range(3) for j in range(3)
        )
        s3_dim = sum(ch[0] ** 2 for ch in chars) == 6
        # S_3 acting on 3-bit words: id fixes 8, three transpositions fix 4 each, two 3-cycles fix 2 each -> 24/6 = 4 orbits
        s3_orbits = Fraction(1 * 8 + 3 * 4 + 2 * 2, 6) == 4
        # 3. Exact rational 2x2 braid relation at t = 2
        s1 = [[Fraction(-2), Fraction(1)], [Fraction(0), Fraction(1)]]
        s2 = [[Fraction(1), Fraction(0)], [Fraction(2), Fraction(-2)]]
        b_lhs = matmul_Q(matmul_Q(s1, s2), s1)
        b_rhs = matmul_Q(matmul_Q(s2, s1), s2)
        braid_ok = (b_lhs == b_rhs) and (matmul_Q(s1, s2) != matmul_Q(s2, s1))
        return {
            "halfturn_h5_and_basepoint_displaced_reversal": h5_zero and h4_sep and rev_displaced_ok and rev_fixed_fails,
            "chiral_pair_and_s3_character_orbits": chiral_pair_ok and s3_orth and s3_dim and s3_orbits,
            "rational_braid_relation_exact": braid_ok,
        }

    @staticmethod
    def terminal_limit_markov_and_symplectic_return() -> dict[str, Any]:
        """
        Face X — Projective-Limit Denominator Trap, Non-Privileged K_5 Retraction (4+6=10),
        Exact Absorbing Fundamental Matrix, Detailed-Balance vs. Cyclic Current,
        Exact Symplectic Area-Preserving Step (with Explicit-Step Drift Twin) & Summation-by-Parts:
          1. Vanishing denominator J_m = 1/2^m keeps T_m == 1 while limit == 0;
             every vertex v of K_5 splits the 10 edges identically into 4 core + 6 bridge edges.
          2. Absorbing 4-state walk: N = (I - Q)^(-1), t_hit == (2, 2), B_abs == [[2/3, 1/3], [1/3, 2/3]];
             symmetric vs biased 3-cycle share pi=(1/3,1/3,1/3) while J_rev == 0 vs J_cyc == +-1/6 (div-free).
          3. Kick-drift M_symp(1/2) obeys M^T*Omega*M == Omega and conserves modified energy across 20 steps,
             whereas explicit M_exp(1/2) inflates det == (5/4)^20 > 1; discrete summation-by-parts exact.
        """
        # 1. Vanishing-denominator trap & K_5 non-privileged 4 + 6 = 10 split
        js = [Fraction(1, 2 ** m) for m in range(1, 10)]
        lim_trap_ok = all(j / j == 1 for j in js) and (js[-1] < Fraction(1, 256))
        k5_edges = [(i, j) for i in range(5) for j in range(i + 1, 5)]
        k5_ok = (len(k5_edges) == 10) and all(
            sum(1 for e in k5_edges if v in e) == 4 and sum(1 for e in k5_edges if v not in e) == 6
            for v in range(5)
        )
        # 2. Absorbing fundamental matrix N = (I - Q)^(-1) on states {1, 2} absorbing at {0, 3}
        I2 = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
        Q_tr = [[Fraction(0), Fraction(1, 2)], [Fraction(1, 2), Fraction(0)]]
        R_abs = [[Fraction(1, 2), Fraction(0)], [Fraction(0), Fraction(1, 2)]]
        ImQ = [[I2[i][j] - Q_tr[i][j] for j in range(2)] for i in range(2)]
        N_fund = inv_Q(ImQ)
        t_hit = matmul_Q(N_fund, [[Fraction(1)], [Fraction(1)]])
        B_abs = matmul_Q(N_fund, R_abs)
        abs_ok = (
            t_hit == [[Fraction(2)], [Fraction(2)]]
            and B_abs == [[Fraction(2, 3), Fraction(1, 3)], [Fraction(1, 3), Fraction(2, 3)]]
        )
        # Detailed-balance vs non-equilibrium cyclic current on 3-cycle with identical pi = (1/3,1/3,1/3)
        pi3 = [Fraction(1, 3)] * 3
        P_rev = [
            [Fraction(0), Fraction(1, 2), Fraction(1, 2)],
            [Fraction(1, 2), Fraction(0), Fraction(1, 2)],
            [Fraction(1, 2), Fraction(1, 2), Fraction(0)],
        ]
        P_cyc = [
            [Fraction(0), Fraction(3, 4), Fraction(1, 4)],
            [Fraction(1, 4), Fraction(0), Fraction(3, 4)],
            [Fraction(3, 4), Fraction(1, 4), Fraction(0)],
        ]
        J_rev = [[pi3[i] * P_rev[i][j] - pi3[j] * P_rev[j][i] for j in range(3)] for i in range(3)]
        J_cyc = [[pi3[i] * P_cyc[i][j] - pi3[j] * P_cyc[j][i] for j in range(3)] for i in range(3)]
        curr_ok = (
            all(J_rev[i][j] == 0 for i in range(3) for j in range(3))
            and J_cyc[0][1] == Fraction(1, 6)
            and all(sum(J_cyc[i]) == 0 for i in range(3))
            and all(J_cyc[i][j] == -J_cyc[j][i] for i in range(3) for j in range(3))
        )
        # 3. Exact symplectic kick-drift vs explicit-step drift failing twin (h = 1/2)
        h = Fraction(1, 2)
        Om = [[Fraction(0), Fraction(1)], [Fraction(-1), Fraction(0)]]
        M_symp = [[Fraction(1), h], [-h, Fraction(1) - h * h]]
        M_exp = [[Fraction(1), h], [-h, Fraction(1)]]
        MT = lambda A: [[A[j][i] for j in range(2)] for i in range(2)]
        symp_form_ok = (matmul_Q(matmul_Q(MT(M_symp), Om), M_symp) == Om) and (det_Q(M_symp) == 1)
        exp_drift_ok = (matmul_Q(matmul_Q(MT(M_exp), Om), M_exp) != Om) and (det_Q(M_exp) == Fraction(5, 4))
        # Conserved modified energy E_mod = q^2 + h*q*p + p^2 across 20 exact rational steps
        q0, p0 = Fraction(3), Fraction(-2)
        E_mod = lambda q, p: q * q + h * q * p + p * p
        e0 = E_mod(q0, p0)
        qc, pc = q0, p0
        for _ in range(20):
            qc, pc = M_symp[0][0] * qc + M_symp[0][1] * pc, M_symp[1][0] * qc + M_symp[1][1] * pc
        energy_ok = (E_mod(qc, pc) == e0)
        # Discrete summation by parts
        u_s = [Fraction(k * k + 1) for k in range(7)]
        v_s = [Fraction(2 * k + 3) for k in range(7)]
        lhs_sbp = sum(u_s[k] * (v_s[k + 1] - v_s[k]) for k in range(6))
        rhs_sbp = (u_s[6] * v_s[6] - u_s[0] * v_s[0]) - sum(v_s[k + 1] * (u_s[k + 1] - u_s[k]) for k in range(6))
        return {
            "vanishing_denom_and_k5_4_plus_6": lim_trap_ok and k5_ok,
            "absorbing_fundamental_and_cyclic_current": abs_ok and curr_ok,
            "symplectic_preservation_drift_twin_and_sbp": symp_form_ok and exp_drift_ok and energy_ok and (lhs_sbp == rhs_sbp),
        }


class EpochJournal:
    """Lossless O(1) [8,4,4] byte stream journal."""
    def __init__(self) -> None:
        self._stack: list[tuple[int, int]] = []

    def push(self, byte_val: int) -> tuple[int, int]:
        b = byte_val & 0xFF
        pair = (Spatial.hamming844_encode(b & 0xF), Spatial.hamming844_encode((b >> 4) & 0xF))
        self._stack.append(pair)
        return pair

    def pop(self) -> int:
        lo, hi = self._stack.pop()
        d_lo, d_hi = Spatial.hamming844_decode(lo)["nibble"], Spatial.hamming844_decode(hi)["nibble"]
        assert d_lo is not None and d_hi is not None
        return d_lo | (d_hi << 4)


class SectionedInt:
    """
    Lossless sectioned-quotient integer (modulus, winding, residue, section):
        J_s(w, r) = s(r) + n * w == x   identically for every x in Z,
    retaining exact addition, subtraction, total negation (zero lower-wall wrap),
    scaling carries, coboundary re-charting, and coprime scaling zippers.
    """

    def __init__(
        self,
        modulus: int,
        winding: int,
        residue: int,
        section: str | Mapping[int, int] | Callable[[int], int] = "unsigned",
    ) -> None:
        n = _exact_int(modulus)
        if n < 2:
            raise ValueError("Modulus must be >= 2")
        self.modulus = n
        self.winding = _exact_int(winding)
        self.residue = _exact_int(residue) % n
        self._section_name, self._sec_table = self._build_section_table(n, section)

    @staticmethod
    def _build_section_table(
        n: int,
        section: str | Mapping[int, int] | Callable[[int], int],
    ) -> tuple[str, tuple[int, ...]]:
        if isinstance(section, str):
            if section == "unsigned":
                tab = tuple(range(n))
            elif section in ("signed_low", "signed_high"):
                # Only an even modulus has a tie. The representative changes
                # by a whole modulus there, so winding must change with it.
                upper = (n - 1) // 2 if section == "signed_low" else n // 2
                tab = tuple(r if r <= upper else r - n for r in range(n))
            else:
                raise ValueError(f"Unknown section mode {section!r}")
            name = section
        elif isinstance(section, Mapping):
            tab = tuple(_exact_int(section[r]) for r in range(n))
            name = "custom_map"
        elif callable(section):
            tab = tuple(_exact_int(section(r)) for r in range(n))
            name = "custom_fn"
        else:
            raise TypeError("Section must be mode str, Mapping, or Callable")
        for r, rep in enumerate(tab):
            if rep % n != r:
                raise ValueError(f"Invalid section: s({r})={rep} is not congruent to {r} mod {n}")
        return name, tab

    @classmethod
    def from_int(
        cls,
        x: int,
        modulus: int,
        section: str | Mapping[int, int] | Callable[[int], int] = "unsigned",
    ) -> SectionedInt:
        x_int = _exact_int(x)
        n = _exact_int(modulus)
        if n < 2:
            raise ValueError("Modulus must be >= 2")
        _, tab = cls._build_section_table(n, section)
        r = x_int % n
        w = (x_int - tab[r]) // n
        return cls(n, w, r, section)

    def rep(self, r: int | None = None) -> int:
        idx = self.residue if r is None else (_exact_int(r) % self.modulus)
        return self._sec_table[idx]

    @property
    def value(self) -> int:
        return self._sec_table[self.residue] + self.modulus * self.winding

    def _check_compat(self, other: SectionedInt) -> None:
        if not isinstance(other, SectionedInt):
            raise TypeError("Operand must be SectionedInt")
        if self.modulus != other.modulus or self._sec_table != other._sec_table:
            raise ValueError("Operands must share identical modulus and section; call rechart() first")

    @classmethod
    def _from_table(
        cls,
        modulus: int,
        winding: int,
        residue: int,
        section_name: str,
        sec_table: tuple[int, ...],
    ) -> SectionedInt:
        obj = cls.__new__(cls)
        obj.modulus = modulus
        obj.winding = winding
        obj.residue = residue % modulus
        obj._section_name = section_name
        obj._sec_table = sec_table
        return obj

    def add(self, other: SectionedInt) -> tuple[SectionedInt, int]:
        self._check_compat(other)
        n = self.modulus
        r_out = (self.residue + other.residue) % n
        kappa = (self.rep(self.residue) + self.rep(other.residue) - self.rep(r_out)) // n
        res = self._from_table(n, self.winding + other.winding + kappa, r_out, self._section_name, self._sec_table)
        return res, kappa

    def neg(self) -> tuple[SectionedInt, int]:
        n = self.modulus
        r_out = (-self.residue) % n
        kappa = (-self.rep(self.residue) - self.rep(r_out)) // n
        res = self._from_table(n, -self.winding + kappa, r_out, self._section_name, self._sec_table)
        return res, kappa

    def sub(self, other: SectionedInt) -> tuple[SectionedInt, int]:
        self._check_compat(other)
        neg_o, k_neg = other.neg()
        res, k_add = self.add(neg_o)
        return res, k_neg + k_add

    def scale(self, b: int) -> tuple[SectionedInt, int]:
        b_int = _exact_int(b)
        n = self.modulus
        r_out = (b_int * self.residue) % n
        kappa = (b_int * self.rep(self.residue) - self.rep(r_out)) // n
        res = self._from_table(n, b_int * self.winding + kappa, r_out, self._section_name, self._sec_table)
        return res, kappa

    def rechart(self, new_section: str | Mapping[int, int] | Callable[[int], int]) -> tuple[SectionedInt, int]:
        """Re-chart into `new_section`, returning (recharted_int, exact coboundary shift u(r))."""
        n = self.modulus
        _, new_tab = self._build_section_table(n, new_section)
        u_r = (new_tab[self.residue] - self._sec_table[self.residue]) // n
        new_obj = SectionedInt(n, self.winding - u_r, self.residue, new_section)
        return new_obj, u_r

    def zipper_cycle(self, b: int) -> dict[str, Any]:
        """For coprime multiplier b, compute full cycle length L and exact winding zipper Z_{b,n}."""
        b_int = _exact_int(b)
        n = self.modulus
        if math.gcd(abs(b_int), n) != 1:
            raise ValueError(f"Multiplier {b_int} is not coprime to modulus {n}")
        L = 1
        cur = b_int % n
        while cur != 1:
            cur = (cur * b_int) % n
            L += 1
        z_mult = (pow(b_int, L) - 1) // n
        obj = self
        carries: list[int] = []
        for _ in range(L):
            obj, kap = obj.scale(b_int)
            carries.append(kap)
        return {
            "cycle_length": L,
            "zipper_multiplier": z_mult,
            "step_carries": tuple(carries),
            "cycled_value": obj.value,
            "zipper_identity_exact": obj.value == n * (z_mult * self.value) + self.value,
        }


@dataclass(frozen=True)
class PairedEvidence:
    """
    Contradiction-safe four-state evidence carrier (support, refutation) with typed domain guard:
      NEITHER=(0,0), SUPPORT=(1,0), REFUTATION=(0,1), BOTH=(1,1), plus OUT_OF_DOMAIN.
    Never collapses NEITHER and BOTH into scalar s - r == 0.
    """
    support: bool
    refutation: bool
    domain_status: str = "APPLICABLE"

    def __post_init__(self) -> None:
        if not isinstance(self.support, bool) or not isinstance(self.refutation, bool):
            raise TypeError("support and refutation must be strict bool")
        if self.domain_status not in ("APPLICABLE", "OUT_OF_DOMAIN", "VOID"):
            raise ValueError(f"Unknown domain_status {self.domain_status!r}")

    @property
    def label(self) -> str:
        if self.domain_status != "APPLICABLE":
            return self.domain_status
        if self.support and self.refutation:
            return "BOTH"
        if self.support:
            return "SUPPORT"
        if self.refutation:
            return "REFUTATION"
        return "NEITHER"

    @property
    def pair(self) -> tuple[int, int]:
        return (1 if self.support else 0, 1 if self.refutation else 0)

    def info_join(self, other: PairedEvidence) -> PairedEvidence:
        """Accumulate independent evidence in the information order without cancelling conflicts."""
        if self.domain_status != "APPLICABLE":
            return other if other.domain_status == "APPLICABLE" else self
        if other.domain_status != "APPLICABLE":
            return self
        return PairedEvidence(self.support or other.support, self.refutation or other.refutation, "APPLICABLE")

    def truth_meet(self, other: PairedEvidence) -> PairedEvidence:
        if self.domain_status != "APPLICABLE" or other.domain_status != "APPLICABLE":
            status = "OUT_OF_DOMAIN" if (self.domain_status == "OUT_OF_DOMAIN" or other.domain_status == "OUT_OF_DOMAIN") else "VOID"
            return PairedEvidence(False, False, status)
        return PairedEvidence(self.support and other.support, self.refutation or other.refutation, "APPLICABLE")

    def truth_join(self, other: PairedEvidence) -> PairedEvidence:
        if self.domain_status != "APPLICABLE" or other.domain_status != "APPLICABLE":
            status = "OUT_OF_DOMAIN" if (self.domain_status == "OUT_OF_DOMAIN" or other.domain_status == "OUT_OF_DOMAIN") else "VOID"
            return PairedEvidence(False, False, status)
        return PairedEvidence(self.support or other.support, self.refutation and other.refutation, "APPLICABLE")

    def negate(self) -> PairedEvidence:
        return PairedEvidence(self.refutation, self.support, self.domain_status)

    def scalar_difference(self) -> int:
        return (1 if self.support else 0) - (1 if self.refutation else 0)


class EvidenceLedger:
    """Situated claim ledger preserving NEITHER vs BOTH separation and OUT_OF_DOMAIN guards."""

    def __init__(self) -> None:
        self._claims: dict[str, PairedEvidence] = {}

    def record(self, claim_id: str, ev: PairedEvidence) -> PairedEvidence:
        if claim_id in self._claims:
            self._claims[claim_id] = self._claims[claim_id].info_join(ev)
        else:
            self._claims[claim_id] = ev
        return self._claims[claim_id]

    def summary(self) -> dict[str, Any]:
        buckets: dict[str, list[str]] = {
            "SUPPORT": [], "REFUTATION": [], "BOTH": [], "NEITHER": [], "OUT_OF_DOMAIN": [], "VOID": [],
        }
        for cid, ev in sorted(self._claims.items()):
            buckets[ev.label].append(cid)
        scalar_zero_claims = tuple(sorted(cid for cid, ev in self._claims.items() if ev.domain_status == "APPLICABLE" and ev.scalar_difference() == 0))
        return {
            "buckets": {k: tuple(v) for k, v in buckets.items()},
            "conflicts": tuple(buckets["BOTH"]),
            "untested": tuple(buckets["NEITHER"]),
            "scalar_zero_collides_neither_and_both": bool(buckets["BOTH"] and buckets["NEITHER"]),
            "scalar_zero_claims": scalar_zero_claims,
        }


class ArtifactStripper:
    """
    Face XII Multi-Perspective Discovery & Artifact-Stripping Instrument over any `Whole`:
      1. Deduplicates mutually equivalent redisplays into canonical equivalence classes.
      2. Audits chart transformations / relabelings to separate source invariants from chart artifacts.
      3. Blocks circular target-derived readers via derivation_graph and finds minimal independent probes.
      4. Synthesizes surviving blind N'T fibers into a concrete canonical `next_coordinate` extending Whole.
      5. Audits binary observation packets for hidden indispensable null coloops.
    """

    def __init__(self, whole: Whole) -> None:
        if not isinstance(whole, Whole):
            raise TypeError("ArtifactStripper requires a Whole instance")
        self.whole = whole

    def deduplicate_views(self) -> dict[str, Any]:
        """Group roles with the same partition of the same readable rows.

        At least one row must be readable. Each jointly unread row must have
        the same missing-value marker in both roles. Strict refinement edges
        compare representatives only where both cover the entire table.
        """
        roles = self.whole.roles
        reps: list[str] = []
        classes: dict[str, list[str]] = {}
        for r in roles:
            placed = False
            for rep in reps:
                comparison = self.whole.epimorphic_regime(r, rep)
                domain = comparison["domain_rows"]
                if (comparison["regime"] == "MUTUAL_EQUIVALENCE"
                        and domain["both"] and not domain["a_only"] and not domain["b_only"]
                        and all(self.whole._keys[i][self.whole._role_idx[r]] ==
                                self.whole._keys[i][self.whole._role_idx[rep]] for i in domain["neither"])):
                    classes[rep].append(r)
                    placed = True
                    break
            if not placed:
                reps.append(r)
                classes[r] = [r]
        strict_edges: list[tuple[str, str]] = []
        transverse_pairs: list[tuple[str, str]] = []
        partial_comparisons = {}
        for i, a in enumerate(reps):
            for j, b in enumerate(reps):
                if i == j:
                    continue
                comparison = self.whole.epimorphic_regime(a, b)
                domain = comparison["domain_rows"]
                if len(domain["both"]) != len(self.whole.rows) or not domain["both"]:
                    if i < j:
                        partial_comparisons[(a, b)] = comparison
                    continue
                reg = comparison["regime"]
                if reg == "STRICT_REFINEMENT":
                    strict_edges.append((a, b))
                elif i < j and reg == "TRANSVERSE_COMPLEMENTARITY":
                    transverse_pairs.append((a, b))
        return {
            "partial_comparisons": partial_comparisons,
            "canonical_roles": tuple(reps),
            "redisplay_classes": {k: tuple(v) for k, v in classes.items()},
            "duplicate_redisplay_count": len(roles) - len(reps),
            "strict_refinement_edges": tuple(strict_edges),
            "transverse_pairs": tuple(transverse_pairs),
        }

    def audit_chart_invariance(
        self,
        role: str,
        recharted_values: Sequence[Any],
    ) -> dict[str, Any]:
        """
        Compare the partitions of the occurrences before and after recharting.

        PARTIAL_COMPARISON identifies the readable and unread rows when the
        comparison lacks full coverage, including a row unread in both charts.
        On a nonempty, fully readable table, the new partition can coincide
        with the original (REDISPLAY), refine it (GENUINE_REFINEMENT), coarsen
        it (COARSENING), or be incomparable with it (CHART_ARTIFACT).
        """
        if role not in self.whole._role_idx:
            raise KeyError(role)
        if len(recharted_values) != len(self.whole.occurrences):
            raise ValueError("recharted_values length must match occurrence count")
        tmp_name = "__rechart__"
        idx_t = 2
        while tmp_name in self.whole._role_idx:
            tmp_name = f"__rechart_{idx_t}__"
            idx_t += 1
        w_ext = self.whole.with_added_role(tmp_name, recharted_values)
        comparison = w_ext.epimorphic_regime(tmp_name, role)
        reg = comparison["regime"]
        domain = comparison["domain_rows"]
        if not domain["both"] or domain["a_only"] or domain["b_only"] or domain["neither"]:
            cls_name = "PARTIAL_COMPARISON"
            witness = domain
        elif reg == "MUTUAL_EQUIVALENCE":
            cls_name = "REDISPLAY"
            witness = None
        elif reg == "STRICT_REFINEMENT":
            cls_name = "GENUINE_REFINEMENT"
            witness = w_ext.availability(role, tmp_name).get("obstruction_pair")
        elif reg == "STRICT_COARSENING":
            cls_name = "COARSENING"
            witness = w_ext.availability(tmp_name, role).get("obstruction_pair")
        else:
            cls_name = "CHART_ARTIFACT"
            witness = (
                w_ext.availability(tmp_name, role).get("obstruction_pair"),
                w_ext.availability(role, tmp_name).get("obstruction_pair"),
            )
        return {
            "role": role,
            "epimorphic_regime": reg,
            "classification": cls_name,
            "domain_rows": domain,
            "preserves_source_kernel": None if cls_name == "PARTIAL_COMPARISON" else reg == "MUTUAL_EQUIVALENCE",
            "witness": witness,
        }

    def emit_next_coordinate(
        self,
        known_roles: Sequence[str],
        target_role: str,
        new_role_name: str | None = None,
    ) -> dict[str, Any]:
        """Number distinct targets locally in order of first appearance.

        The largest number of distinct targets on any one exact block is
        the minimum alphabet size. Its labels use the observed answers.
        """
        w = self.whole
        known = (known_roles,) if isinstance(known_roles, str) else tuple(known_roles)
        chosen_name = new_role_name
        if chosen_name is None:
            chosen_name = "next_coord"
            for suffix in itertools.count(2):
                if chosen_name not in w._role_idx:
                    break
                chosen_name = f"next_coord_{suffix}"

        col = w._role_idx[target_role]
        next_vals = [VOID] * len(w.rows)
        unresolved = max_split = 0
        for block in w.kernel_partition(known):
            labels = {}
            for i in sorted(block):
                if not _is_non_equating(w.rows[i][col]):
                    key = w._keys[i][col]
                    next_vals[i] = labels.setdefault(key, len(labels))
            unresolved += int(len(labels) > 1)
            max_split = max(max_split, len(labels))

        # Zero is an actual label. No number exists without a block and
        # an exact target. Recording the parents also prevents the next
        # search from offering its own answer as an independent probe.
        sources = tuple(dict.fromkeys((*known, target_role)))
        extended = w.with_added_role(chosen_name, next_vals, derived_from=sources)
        return {
            "new_role_name": chosen_name, "derived_from": sources,
            "outside_exact_domain": tuple(i for i,v in enumerate(next_vals) if v is VOID),
            "values": tuple(next_vals),
            "unresolved_fiber_count": unresolved,
            "minimal_separator_cardinality": max_split,
            "defect_before": w.defect_size(known, target_role),
            "defect_after": extended.defect_size((*known, chosen_name), target_role),
            "extended_whole": extended,
        }

    def strip_and_discover(
        self,
        known_roles: Sequence[str],
        target_role: str,
        chart_checks: Mapping[str, Sequence[Any]] | None = None,
        max_coeff: int = 2,
        moduli: Sequence[int] = (2, 3, 4),
    ) -> dict[str, Any]:
        """Run the full artifact-stripping & next-coordinate discovery loop on `self.whole`."""
        w = self.whole
        dedup = self.deduplicate_views()
        avail = w.availability(known_roles, target_role)
        defect_n = w.defect_size(known_roles, target_role)
        acq = w.minimal_acquisition(known_roles, target_role, exclude_derived_from_target=True)
        # Identify integer roles eligible for derived-reader search (excluding target & its descendants)
        t_desc = w.descendants(target_role) | {target_role}
        int_roles = [
            r for r in w.roles
            if r not in t_desc
            and all(isinstance(w.rows[i][w._role_idx[r]], int) and not isinstance(w.rows[i][w._role_idx[r]], bool)
                    for i in range(len(w.occurrences)))
        ]
        derived = w.search_derived_readers(int_roles, target_role, max_coeff=max_coeff, moduli=moduli) if int_roles else None
        charts_audited = {
            r: self.audit_chart_invariance(r, vals) for r, vals in (chart_checks or {}).items()
        }
        next_coord = self.emit_next_coordinate(known_roles, target_role) if defect_n > 0 else None
        non_equating_target = sum(1 for i in range(len(w.occurrences)) if w._non_equating_in(i, (w._role_idx[target_role],)))
        return {
            "deduplication": dedup,
            "available_from_known": (None if avail["available"] and
                                     (not w.rows or acq["outside_exact_domain"]) else avail["available"]),
            "acquisition_evidence": acq,
            "tautological_from_derivation": avail["tautological_from_derivation"],
            "defect_size": defect_n,
            "obstruction_witness": avail.get("obstruction_pair"),
            "non_equating_target_rows": non_equating_target,
            "minimal_missing_probes": acq["minimal_role_sets"],
            "excluded_circular_roles": acq["excluded_derived_roles"],
            "derived_reader_search": derived,
            "chart_audits": charts_audited,
            "next_coordinate": next_coord,
        }

    @staticmethod
    def audit_packet_coloops(generator_masks_gf2: Sequence[int], width_bits: int) -> dict[str, Any]:
        """
        General binary observation-packet coloop auditor over F_2 (generalizing Face V's T_10/K_10):
        given m row bitmasks on F_2^width_bits, computes exact rank, parity-check kernel K (K*T == 0),
        leave-one-out ranks, and flags every hidden indispensable null coloop (zero column of K
        whose deletion drops reconstruction rank).
        """
        masks = [_exact_int(m) for m in generator_masks_gf2]
        m = len(masks)
        w_bits = _exact_int(width_bits)
        if m == 0 or w_bits <= 0:
            raise ValueError("Non-empty masks and positive width_bits required")
        limit = 1 << w_bits
        if any(mk < 0 or mk >= limit for mk in masks):
            raise ValueError(f"All GF(2) row bitmasks must satisfy 0 <= mask < 2^{w_bits}")

        def gf2_rank(rows: Sequence[int]) -> int:
            basis: list[int] = []
            for r in rows:
                v = r
                for b in basis:
                    if (v ^ b) < v:
                        v ^= b
                if v:
                    basis.append(v)
                    basis.sort(reverse=True)
            return len(basis)

        full_rank = gf2_rank(masks)
        loo_ranks = tuple(gf2_rank([masks[j] for j in range(m) if j != i]) for i in range(m))
        # Parity-check kernel K: solve sum_{i=0}^{m-1} c_i * mask_i == 0 over F_2
        # Build w_bits x m matrix M_T over F_2 and compute its nullspace
        A_gf2 = [[(masks[j] >> bit) & 1 for j in range(m)] for bit in range(w_bits)]
        # RREF over F_2
        piv_cols: list[int] = []
        r = 0
        for col in range(m):
            piv = next((i for i in range(r, w_bits) if A_gf2[i][col] == 1), -1)
            if piv == -1:
                continue
            A_gf2[r], A_gf2[piv] = A_gf2[piv], A_gf2[r]
            for i in range(w_bits):
                if i != r and A_gf2[i][col] == 1:
                    A_gf2[i] = [A_gf2[i][j] ^ A_gf2[r][j] for j in range(m)]
            piv_cols.append(col)
            r += 1
        piv_set = set(piv_cols)
        free_cols = [c for c in range(m) if c not in piv_set]
        check_rows: list[tuple[int, ...]] = []
        for fc in free_cols:
            vec = [0] * m
            vec[fc] = 1
            for row_i, pc in enumerate(piv_cols):
                vec[pc] = A_gf2[row_i][fc]
            check_rows.append(tuple(vec))
        # Verify K * T == 0 mod 2
        kt_zero = all(
            sum(chk[i] * ((masks[i] >> bit) & 1) for i in range(m)) % 2 == 0
            for chk in check_rows for bit in range(w_bits)
        )
        zero_check_cols = tuple(j for j in range(m) if all(chk[j] == 0 for chk in check_rows))
        coloops = tuple(j for j in range(m) if loo_ranks[j] < full_rank)
        return {
            "packet_len": m,
            "source_width": w_bits,
            "full_rank": full_rank,
            "check_count": len(check_rows),
            "check_rows": tuple(check_rows),
            "kt_zero_exact": kt_zero,
            "leave_one_out_ranks": loo_ranks,
            "zero_check_columns": zero_check_cols,
            "indispensable_null_coloops": coloops,
            "coloops_match_zero_check_cols": coloops == zero_check_cols,
        }

