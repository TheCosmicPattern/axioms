"""Counterexamples for pure_relations. Run python3 -B verification/probes.py."""
from __future__ import annotations

import itertools
from fractions import Fraction
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import pure_relations as P


def _expect_exc(exc_type: type[BaseException], fn) -> bool:
    try:
        fn()
    except exc_type:
        return True
    return False


class _FloatSub(float):
    pass


class _ComplexSub(complex):
    pass


def return_maps():
    """Read all addresses, then withhold everything except selected destinations."""
    from collections import Counter

    labels = range(4)
    roles = ("left", "right", "out")
    pairs = tuple(itertools.permutations(labels, 2))
    first = tuple(labels)
    query = tuple((a, b, j) for a, b in pairs for j in labels)

    def tables(rows):
        if len(rows) == len(labels):
            yield rows
            return
        for row in itertools.permutations(labels):
            if all(x != y for old in rows for x, y in zip(old, row)):
                yield from tables(rows + (row,))

    def table_for(law):
        return tuple(tuple(law(a, j) for j in labels) for a in labels)

    addition = table_for(lambda a, j: (a+j) % 4)
    xor = table_for(lambda a, j: a ^ j)
    reference, signatures, kinds = {}, {}, Counter()
    sorts = (dict(zip(roles, roles)), dict.fromkeys(roles, "X"))
    for table in tables((first,)):
        # Fixing the first row removes only a common permutation of the
        # output symbols. Compare the actual row memberships, not their sizes.
        w = P.Whole.from_tuples(roles, [
            (str(a), str(j), str(table[a][j])) for a, j in itertools.product(labels, repeat=2)
        ])
        if any(len(w.fiber_indices(pair, args)) != 1
               for pair in itertools.combinations(roles, 2)
               for args in itertools.product(map(str, labels), repeat=2)):
            return False
        for i in range(len(w.rows)):
            report = w.reveal_ten_dimensions(i)
            if reference.setdefault(i, report) != report:
                return False
        for setting in sorts:
            record = w.reveal_ten_dimensions(role_sorts=setting)["1_Nominal"]["joint_incidence"]
            if record["rows"] != tuple((a, j, table[a][j]) for a, j in itertools.product(labels, repeat=2)):
                return False
        blocks = w.object_free_core()["role_partitions"]["out"]
        group = {i: block for block in blocks for i in block}
        moves = {}
        for a, b, j in query:
            k, = (idx % 4 for idx in group[4*a+j] if idx // 4 == b)
            idx, = w.fiber_indices(("left", "out"), (str(b), str(table[a][j])))
            if idx != 4*b+k or k == j:
                return False
            moves[a, b, j] = k
        signatures[table] = moves
        if any(moves[b, a, k] != j for (a, b, j), k in moves.items()):
            return False
        cycles = []
        for a, b in itertools.combinations(labels, 2):
            unseen = set(labels)
            while unseen:
                start = j = min(unseen)
                size = 0
                while j in unseen:
                    unseen.remove(j)
                    size += 1
                    j = moves[a, b, j]
                if j != start:
                    return False
                cycles.append(size)
        kinds[tuple(sorted(cycles))] += 1

    if kinds != {(2,)*12: 6, (2,)*4+(4,)*4: 18}:
        return False

    def partitions(q=()):
        if len(q) == len(labels):
            yield q
        else:
            for i in range(max(q, default=-1)+2):
                yield from partitions(q + (i,))

    # Follow the whole permutation inside a returning class. A class
    # total of zero survives even when its two contributions swap places.
    for table in (addition, xor):
        moves = signatures[table]
        stable = []
        for q in partitions():
            if len(set(q)) in (1, len(labels)):
                continue
            if any(q[i] == q[j] and q[moves[a,b,i]] != q[moves[a,b,j]]
                   for a,b in pairs for i,j in itertools.combinations(labels, 2)):
                continue
            stable.append(q)
            for a,b,start in query:
                j = moves[a,b,start]
                period = 1
                while q[j] != q[start]:
                    period += 1
                    j = moves[a,b,j]
                if table == addition and (a-b) % 2:
                    if period != 2 or j == start:
                        return False
                elif (period == 1) != (j != start):
                    return False
                for _ in range(period):
                    j = moves[b,a,j]
                if j != start:
                    return False
        expected = [(0,1,0,1)] if table == addition else [(0,0,1,1),(0,1,0,1),(0,1,1,0)]
        if stable != expected:
            return False
        weights = [1,0,-1,0]
        moved = weights
        for _ in range(2):
            moved = [moved[moves[1,0,k]] for k in labels]
            if any(sum(moved[c::2]) for c in (0,1)):
                return False
        for k in labels:
            pullback = sum(weights[j] for j in labels if moves[0,1,moves[0,1,j]] == k)
            if moved[k] != pullback or moved[k] != (-1 if table == addition else 1)*weights[k]:
                return False

    def separates(plan):
        replies = {tuple(m[x] for x in plan) for m in signatures.values()}
        return len(replies) == len(signatures)

    triangles = {frozenset(((a,b,j),(b,c,j),(c,a,j)))
                 for a,b,c in itertools.permutations(labels, 3) for j in labels}
    successful = {frozenset(plan) for plan in itertools.combinations(query, 3) if separates(plan)}
    if successful != triangles or not separates(((0,1,0),(0,2,1),(0,2,2),(1,2,0))):
        return False
    # Forward-only visits. Choose the last start from the two actual replies.
    traces = set()
    for m in signatures.values():
        x, y = m[0,1,0], m[1,2,0]
        k = 0 if x == y else next(iter(set(labels) - {0,x,y}))
        traces.add((x,y,m[0,2,k]))
    return len(traces) == len(signatures)


def joint_predictions():
    """Recompute M03 after withdrawals, without the closed-form loss formula."""
    def residual(g, c, omit):
        keep = [i for i in range(len(c)) if i not in omit]
        inv = P.inv_Q([[g[i][j] for j in keep] for i in keep])
        return 1 - sum(c[i]*c[j]*inv[u][v] for u,i in enumerate(keep) for v,j in enumerate(keep))

    goal = Fraction(9,25), Fraction(-7,25)
    for k in range(1,13):
        rho = Fraction(1-k,k*k+1)
        square = Fraction(32,25*(k*k+1))
        g = [[1 if i==j else rho for i in range(k+1)] for j in range(k+1)]
        losses = [1-square*sum(map(sum,P.inv_Q([r[:m] for r in g[:m]]))) for m in (k,k+1)]
        if tuple(losses) != goal:
            return False

    for m in range(1,6):
        reference = None
        pair_values = set()
        a = Fraction(m,2*(m+1))
        for h in range(2,8):
            b = (h*(1+a)/2-1)/(h-1)
            sites = range(m+h)
            g = P.inv_Q([[1 if i==j else a if min(i,j)<m else b for j in sites] for i in sites])
            c = [sum(row)*Fraction(4,5) for row in g]
            named = [r[:m] for r in g[:m]], c[:m]
            if reference is None:
                reference = named
            if named != reference or residual(g,c,()) != goal[1]:
                return False
            if any(residual(g,c,[i]) != goal[0] for i in sites):
                return False
            # Equal deletion counts and identical single losses do not say
            # whether the two omitted sites both belong to the hidden block.
            for i,j in itertools.combinations(sites,2):
                outcome = residual(g,c,[i,j])
                if outcome != goal[1] + Fraction(32,25)/(1+(a if i<m else b)):
                    return False
                if i >= m:
                    pair_values.add(outcome)
        if len(pair_values) != len(range(2,8)):
            return False
    return True


def typed_support():
    # Every subset is a possible report on this declared domain. Keep
    # the same domain through both complements, including unused labels.
    values = (False,0,True,1,(),(0,),(False,),None)
    for mask in range(1 << len(values)):
        rows = [(x,) for i,x in enumerate(values) if mask >> i & 1]
        w = P.Whole.from_tuples(("x",), rows+rows, declared_carriers={"x":values})
        report, lazy = w.anti_incidence(), w.anti_incidence(materialize=False)
        opposite = w.not_whole()
        restored = opposite.not_whole().rows
        if (len(report["attained"]) != len(rows) or len(restored) != len(rows)
                or len(report["not_set"]) != len(values)-len(rows)
                or len(report["signed_contrast"]) != len(values) or lazy["materialized"]):
            return False
        for i,x in enumerate(values):
            present = bool(mask >> i & 1)
            if ((x,) in report["attained"]) != present or ((x,) in report["not_set"]) == present:
                return False
            if lazy["is_not"]((x,)) == present or report["signed_contrast"][x,] != (1 if present else -1):
                return False
            if sum(repr(v) == repr((x,)) for v in restored) != int(present):
                return False
    empty = P.Whole.from_tuples((), [])
    return (empty.anti_incidence()["is_not"](()) and empty.not_whole().rows == ((),)
            and not empty.not_whole().not_whole().rows
            and P.Whole.from_tuples((),[(),()]).anti_incidence()["attained_count"] == 1)


def main() -> int:
    results: list[tuple[str, bool, str]] = []

    def check(name: str, ok: bool, detail: str) -> None:
        results.append((name, bool(ok), detail))

    # P1: end_around_zero_face_lift rejects b < 2
    check(
        "P1_end_around_rejects_b_lt_2",
        _expect_exc(ValueError, lambda: P.Nominal.end_around_zero_face_lift(5, 1)),
        "b=1 rejected with ValueError",
    )

    # P2: on_aliased_zero_face attains both False and True across n in 0..39, b in 2..8
    zface_vals = {
        P.Nominal.end_around_zero_face_lift(n, b)["on_aliased_zero_face"]
        for n in range(40)
        for b in range(2, 9)
    }
    check(
        "P2_zero_face_separates",
        zface_vals == {False, True},
        f"on_aliased_zero_face values={sorted(zface_vals)}",
    )

    # P3: three_modulus_reciprocity computes exact mu = W - M and all_three_exact
    tm_ok = all(
        (res := P.Cardinal.three_modulus_reciprocity(W, M, C))["mu"] == W - M
        and res["all_three_exact"]
        for W in (2, 8, 32)
        for M in (3, 9, 27)
        for C in (-1, 5, 7)
    )
    # A floor sum counts points on the diagonal too. Count the strict
    # points from the individual columns before comparing the fifth field.
    def signature(m):
        pairs = [divmod(10*x, m) for x in range(m)]
        q = [v for v,_ in pairs]
        strict = sum(v - int(r == 0) for v,r in pairs[1:])
        fields = (len(set(q)), max(q.count(v) for v in set(q)),
                  sum(v==x for x,v in enumerate(q)),
                  sum(m%d==0 for d in range(1,m+1)), strict)
        return fields, sum(r==0 for _,r in pairs[1:])

    seen, ties = {}, []
    for m in range(2,191):
        values, hits = signature(m)
        if values[-1] != P.Cardinal.sylvester_genus_gap(m,10)["g_NOT"]:
            tm_ok = False
        if values in seen:
            ties.append((seen[values],(m,hits)))
        seen[values] = (m,hits)
    wider = P.ScenePresentationAndStandardsEngine.five_field_g_not_and_999999_audit(190,10)
    check(
        "P3_three_modulus_reciprocity",
        tm_ok and ties == [((189,0),(190,9))] and wider["collisions_5field"] == 1,
        "three moduli agree, widths 189 and 190 share five fields but differ on the diagonal",
    )

    # P4: signed_contact_response depends materially on coords and detects invalid scaling
    sc_valid = P.Differential.signed_contact_response([[0, 5], [-5, 0]], [0, 5])
    sc_bad = P.Differential.signed_contact_response([[0, 5], [-5, 0]], [0, 1])
    check(
        "P4_signed_contact_coords_sensitive",
        sc_valid["all_valid"]
        and sc_valid["recovered_sign_fibers"] == {(0, 1): (1,), (1, 0): (1,)}
        and (not sc_bad["all_valid"])
        and sc_bad["invalid_observations"] == {(0, 1): Fraction(5), (1, 0): Fraction(5)},
        "valid slope +1 recovered at [0, 5]; invalid slope 5 rejected at [0, 1]",
    )

    # P5: float rejected in Whole (see P10 for subclasses too)
    check(
        "P5_whole_rejects_float",
        _expect_exc(TypeError, lambda: P.Whole.from_tuples(("a",), [(0.5,), (0.5,)])),
        "raw float rejected with TypeError",
    )

    # P6: A fast machine could enumerate the product within a time
    # limit. Withhold enumeration itself while querying membership.
    from unittest.mock import patch
    w9 = P.Whole.from_tuples(tuple("abcdefgh"), [tuple((i * j) % 9 for j in range(1, 9)) for i in range(40)])
    with patch.object(w9, "_unoccupied", side_effect=AssertionError("enumerated the complement")):
        t0 = time.monotonic_ns()
        ai = w9.anti_incidence(materialize=False)
        elapsed = time.monotonic_ns() - t0
        member = ai["is_not"]((0,)*7 + (1,)) and not ai["is_not"](w9.rows[1])
    check(
        "P6_anti_incidence_lazy_fast",
        typed_support() and member and not ai["materialized"]
        and ai["product_size"] == 9**7 and ai["attained_count"] == 9,
        f"product={ai['product_size']}, distinct={ai['attained_count']}, setup_ns={elapsed}",
    )

    # P7: Disjoint triples give many answers but cannot test size order.
    # Sharing a point gives a singleton and a larger minimal solution.
    edges9 = [{(i, 0), (i, 1), (i, 2)} for i in range(9)]
    stream = P.Conjunctival.iter_minimal_hitting_sets
    t0 = time.monotonic_ns()
    prefix = list(itertools.islice(stream(edges9), 5))
    elapsed = time.monotonic_ns() - t0
    def limited(*args, **kwargs):
        yield from prefix
        raise AssertionError("consumed another answer after the requested prefix")

    with patch.object(P.Conjunctival, "iter_minimal_hitting_sets", limited):
        bounded = P.Conjunctival.minimal_hitting_sets(edges9, max_sets=len(prefix))

    # The direct measurement and all the separate bits are two minimal
    # answers. Knowing the first gives no reason to stop looking for the second.
    from pure_relations.cli import _cli_audit_table
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as tmp:
        table = Path(tmp) / "readings.csv"
        bits = list("abcdefg")
        rows = ["t,s," + ",".join(bits), "0,0," + ",".join("0" for _ in bits)]
        rows.extend("1,1," + ",".join(str(int(i == j)) for j in bits) for i in bits)
        table.write_text("\n".join(rows), encoding="utf-8")
        def audit(**kwargs):
            return _cli_audit_table(str(table), "t", **kwargs)

        short = audit(max_bases=1)
        full = audit(max_bases=2)
        table.write_text("x,y,t\n1,,0\n,2,1\n", encoding="utf-8")
        disjoint = audit()
        table.write_text("x,t\n,0\n,1\n", encoding="utf-8")
        unread = audit()
    table_ok = (short["minimal_determining_bases"] == [["s"]] and not short["minimal_bases_exhaustive"]
                and full["minimal_determining_bases"] == [["s"], bits] and full["minimal_bases_exhaustive"]
                and disjoint["target_determined_by_all_columns"] is None
                and {tuple(b["joint_rows"]) for b in disjoint["minimal_basis_domains"]} == {(0,), (1,)}
                and unread["target_determined_by_known"] is None and not unread["minimal_determining_bases"])
    check(
        "P7_iter_hitting_sets_lazy_min_card",
        table_ok and len(set(prefix)) == len(prefix) == 5 and tuple(prefix) == bounded
        and all(len(s) == 9 and all(len(e & s) == 1 for e in edges9) for s in prefix)
        and list(stream([{"a","b"}, {"b","c"}])) == [{"b"}, {"a","c"}],
        f"one per triple, prefix_ns={elapsed}, shared point before separate hits",
    )

    # P8: derivation_graph blocks backward AND forward transitive tautologies
    w_der = P.Whole.from_tuples(
        ("tau", "s", "top", "mid", "lead"),
        [(t_, s, b + l, b + l, l) for t_, b in (("-2", 37), ("-4", 20)) for s, l in enumerate((0, 1, 0, 1))],
        derivation_graph={"lead": ["mid"], "mid": ["top"]},
    )
    acq = w_der.minimal_acquisition(["tau"], "top")
    avail_fwd = w_der.availability("lead", "top")
    avail_rev = w_der.availability("top", "lead")
    # A label made from the answer clears every defect. A second
    # measurement with the same values can have different ancestry.
    roles = tuple("abcdef")
    joint_ok = True
    for width in range(1, len(roles)+1):
        names = roles[:width]
        joint = P.Whole.from_tuples(names + ("t",), [
            bits + (sum(bits) % 2,) for bits in itertools.product(range(2), repeat=width)])
        witness = P.ArtifactStripper(joint).emit_next_coordinate([], "t")
        coded = witness["extended_whole"]
        joint_ok &= witness["defect_after"] == 0 and witness["minimal_separator_cardinality"] == 2
        for size in (width - 1, width):
            result = coded.minimal_acquisition([], "t", max_size=size)
            expected = () if size < width else (frozenset(names),)
            joint_ok &= result["minimal_role_sets"] == expected
            joint_ok &= result["excluded_derived_roles"] == ("next_coord",)
            joint_ok &= result["status"] == ("NO_SET_WITHIN_SIZE_LIMIT" if size < width
                                            else "SEPARATORS_ON_EXACT_DOMAIN")
        joint_ok &= coded.minimal_acquisition([], "t", max_sets=0)["status"] == "OUTPUT_LIMIT"
        joint_ok &= coded.minimal_acquisition([], "t", max_sets=1)["status"] == "SEPARATORS_ON_EXACT_DOMAIN"
        observed = coded.with_added_role("sensor", witness["values"])
        joint_ok &= set(observed.minimal_acquisition([], "t")["minimal_role_sets"]) == {
            frozenset(names), frozenset({"sensor"})}

    # Omit an intermediate result, then omit an independent premise.
    # The first is still computable. Reusing the second name cannot
    # supply the missing contact.
    last = w_der.project(["top", "lead"])
    joint_ok &= last.ancestors("lead") == {"top"} and last.is_circular("top", "lead")
    rule = P.Whole.from_tuples(("x","y","t"), [(0,0,0),(0,1,1)], derivation_graph={"t": ("x","y")})
    subset = rule.project(["x","t"]).with_added_role("y",[1,1])
    joint_ok &= subset.ancestors("t") == {"x"} and not subset.is_circular(["x","y"], "t")
    joined = subset.natural_join(last)
    joint_ok &= joined.ancestors("t") == {"x"} and joined.ancestors("lead") == {"top"}
    joint_ok &= joined.minimal_acquisition(["lead"],"top")["target_derived_known"] == ("lead",)

    partial = P.Whole.from_tuples(("x","y","t"), [(0,P.VOID,0),(0,1,1)])
    colliding = P.Whole.from_tuples(partial.roles, [*partial.rows,(0,1,0)])
    empty = P.Whole.from_tuples(partial.roles, [])
    numbers = P.ArtifactStripper(partial).emit_next_coordinate(["y"], "t")
    partial_ok = (partial.minimal_acquisition(["x"], "t")["status"] == "OPEN_COMPARISON"
                  and colliding.minimal_acquisition(["x"], "t")["witness_rows"] == (1,2)
                  and colliding.minimal_acquisition(["x"], "t")["unresolvable"] is True
                  and empty.minimal_acquisition([], "t")["status"] == "NO_EXACT_ROWS"
                  and numbers["values"][0] is P.VOID and numbers["values"][1] == 0
                  and P.ArtifactStripper(partial).deduplicate_views()["duplicate_redisplay_count"] == 0
                  and P.ArtifactStripper(partial).audit_chart_invariance("y",[0,1])["classification"]
                      == "PARTIAL_COMPARISON")
    check(
        "P8_derivation_blocks_fwd_and_bwd",
        joint_ok and partial_ok and acq["minimal_role_sets"] == (frozenset({"s"}),)
        and "lead" in acq["excluded_derived_roles"]
        and "mid" in acq["excluded_derived_roles"]
        and avail_fwd["tautological_from_derivation"]
        and avail_rev["tautological_from_derivation"],
        "target-derived labels, independent measurements and partial comparisons through projection",
    )

    # P9: retain the earlier numeric and conditional controls. An exact
    # partition can distinguish continuations absent from the default report.
    r10 = w_der.reveal_ten_dimensions()
    check(
        "P9_reveal_ten_dimensions_complete",
        return_maps()
        and len(r10["5_Causal"]["regime_matrix"]) == 20
        and isinstance(r10["3_Temporal"]["order_regimes"], dict)
        and len(r10["3_Temporal"]["order_regimes"]) == 12
        and r10["8_Conditional"]["inspected_pair"] is not None
        and r10["7_Differential"]["defect_size_matrix"][r10["8_Conditional"]["inspected_pair"]] > 0,
        "all role pairs, inspected defect, 24 return maps and every directed triple of questions",
    )

    # P10: exact scalar helper rejects float subclasses and complex/complex subclasses
    check(
        "P10_float_and_complex_subclasses_rejected",
        _expect_exc(TypeError, lambda: P._primitives._Q(_FloatSub(1.5)))
        and _expect_exc(TypeError, lambda: P._primitives._Q(_ComplexSub(1, 0)))
        and _expect_exc(TypeError, lambda: P.Whole.from_tuples(("a",), [(_FloatSub(2.0),)])),
        "float/complex subclasses rejected cleanly",
    )

    # P11: nt_whole max_pairs OverflowError guard vs O(1)-memory iter_nt_pairs
    w20 = P.Whole(list(range(20)), ["v"], [(x % 4,) for x in range(20)])
    nt_pairs = list(w20.iter_nt_pairs())
    nt_pairs_overflow = _expect_exc(OverflowError, lambda: w20.nt_whole(max_pairs=16))
    check(
        "P11_nt_whole_overflow_vs_iter",
        nt_pairs_overflow and len(nt_pairs) == 20 * 19,
        f"OverflowError raised above max_pairs=16; iter_nt_pairs yielded {len(nt_pairs)} pairs",
    )

    # P12: horizon8_dual_chart_decompose preserves [7,4,3] across all 8 horizons under relabeling vs fixed-coord
    cws8 = [P.Spatial.hamming844_encode(n) for n in range(16)]
    rel_ok = all(
        P.SiliconBitRoutingAndCarrierEngine.horizon8_dual_chart_decompose(0, c, h)["in_h7"]
        and P.SiliconBitRoutingAndCarrierEngine.horizon8_dual_chart_decompose(0, c, h)["exact_involution"]
        for c in cws8
        for h in range(8)
    )
    fixed_fails = any(
        not P.SiliconBitRoutingAndCarrierEngine.horizon8_dual_chart_decompose(0, c, h)["fixed_coord_in_h7"]
        for c in cws8
        for h in range(7)
    )
    check(
        "P12_horizon8_all8_relabeling_vs_fixed",
        rel_ok and fixed_fails,
        "all 8 horizons map [8,4,4]->[7,4,3] under affine relabeling; fixed-coord fails h != 7",
    )

    # P13: rank1_boundary_lift_and_off_character_audit genuine multiplicative character across arbitrary q >= 3
    char_ok = all(
        (res := P.ContinuousEquipoiseAndCavitationEngine.rank1_boundary_lift_and_off_character_audit(
            [[2, 0], [0, 3]], [1, 1], q
        ))["off_filter_separates"]
        and res["multiplicative_exact"]
        and res["nontrivial_character"]
        for q in (5, 8, 9, 12, 15, 24)
    )
    check(
        "P13_multiplicative_dirichlet_general_q",
        char_ok,
        "CRT Legendre/chi_4 multiplicative character orthogonality verified for q in (5,8,9,12,15,24)",
    )

    # P14: infranegative_spectrum data-driven attained_zero_forms (zero hardcoded assumptions)
    w_inf = P.Whole([0, 1, "OUT", "B"], ["m2", "m4"], [(0, 0), (1, 1), (P.VOID, P.VOID), (P.AtLeast(2), 1)])
    s_with = w_inf.infranegative_spectrum("m2", "m4", 0, 99)
    w_no_void = P.Whole([0, 1], ["x", "y"], [(0, 0), (1, 1)])
    s_without = w_no_void.infranegative_spectrum("x", "y", 0, 99)
    check(
        "P14_infranegative_data_driven_zero_forms",
        s_with["attained_zero_forms"] == ("0", "VOID")
        and s_with["one_sided_bounds"] == frozenset({"B"})
        and s_without["attained_zero_forms"] == ("0",)
        and s_without["one_sided_bounds"] == frozenset()
        and s_with["3_NULL_balance"] == 0,
        f"with={s_with['attained_zero_forms']}+bounds={sorted(s_with['one_sided_bounds'])}, without={s_without['attained_zero_forms']}",
    )

    # P15: RealMeasureAndConcentrationEngine Hahn cancellation gap & Doob optional stopping
    p15_h = P.RealMeasureAndConcentrationEngine.signed_jordan_hahn_and_lebesgue([3, -2, 4, -5], [1, 2, 1, 3])
    p15_d = P.RealMeasureAndConcentrationEngine.doob_meyer_and_optional_stopping(
        [[0, 1, 3], [0, 1, -1], [0, -1, 1], [0, -1, -3]], [Fraction(1, 4)] * 4, [1, 1, 2, 2], [2, 1, 2, 2]
    )
    check(
        "P15_hahn_tv_and_doob_stopping",
        p15_h["total_variation"] == 14 and p15_h["net_mass"] == 0 and p15_h["integrals_agree"]
        and p15_d["optional_stopping_holds"] and p15_d["anticipative_breaks_martingale"]
        and p15_d["anticipative_expected_M"] == Fraction(1, 2),
        "Hahn TV=14 vs net_mass=0; Doob E[M_tau]==0 vs anticipative E[M_sigma]=1/2",
    )

    # P16: ComplexAndHarmonicAnalysisEngine Donoho-Stark N=4 equality & double-pole residue
    p16_ds = P.ComplexAndHarmonicAnalysisEngine.exact_cyclotomic_dft_and_donoho_stark([1, 0, 1, 0], subgrid_step=2)
    p16_res = P.ComplexAndHarmonicAnalysisEngine.rational_laurent_residue([0, 1], 1, 2, [1, 1])
    check(
        "P16_donoho_stark_and_laurent_residue",
        p16_ds["parseval_exact"] and p16_ds["poisson_exact"] and p16_ds["donoho_stark_tight"]
        and p16_ds["donoho_stark_product"] == 4 and p16_res["residue"] == Fraction(1, 4)
        and p16_res["higher_pole_order1_fails"],
        "N=4 picket fence Donoho-Stark 2*2==4 exact; Laurent double-pole 1/4 vs order-1 1/2",
    )

    # P17: FunctionalAnalysisAndPDEEngine Galerkin Cea optimality & upwind CFL blowup twin
    p17_cea = P.FunctionalAnalysisAndPDEEngine.lax_milgram_cea_galerkin_audit(
        [[4, 1], [1, 3]], [1, 2], [[1, 0]], [Fraction(1, 3)]
    )
    p17_ok = P.FunctionalAnalysisAndPDEEngine.discrete_gronwall_and_cfl_upwind([0, 1, 0, 0, 0, 0], Fraction(1, 2), 6)
    p17_bad = P.FunctionalAnalysisAndPDEEngine.discrete_gronwall_and_cfl_upwind([0, 1, 0, 0, 0, 0], Fraction(3, 2), 6)
    check(
        "P17_galerkin_cea_and_upwind_cfl",
        p17_cea["galerkin_orthogonality_zero"] and p17_cea["cea_holds"]
        and p17_ok["tv_nonincreasing"] and p17_ok["cfl_satisfied"]
        and p17_bad["cfl_blowup_witness"],
        "Cea optimality holds; discrete upwind nu=1/2 contracts while nu=3/2 blows up",
    )

    # P18: TopologyAndDifferentialGeometryEngine T^2 cup det=49 vs wedge det=0 + RP^2 torsion + Descartes GB
    _t2_tris = [(i, (i + 1) % 7, (i + 3) % 7) for i in range(7)] + [(i, (i + 3) % 7, (i + 2) % 7) for i in range(7)]
    p18_t2 = P.TopologyAndDifferentialGeometryEngine.simplicial_cup_product_pairing(range(7), _t2_tris)
    pairing = P.TopologyAndDifferentialGeometryEngine.simplicial_cup_product_pairing
    doubled = pairing(range(7), _t2_tris * 2)
    flipped = pairing(range(7), [_t2_tris[0][::-1], *_t2_tris[1:]])
    p18_wdg = P.TopologyAndDifferentialGeometryEngine.simplicial_cup_product_pairing(
        range(8), [(1, 2, 3), (0, 3, 2), (0, 1, 3), (0, 2, 1)], [(0, 4), (4, 5), (0, 5), (0, 6), (6, 7), (0, 7)]
    )
    p18_gb = P.TopologyAndDifferentialGeometryEngine.polar_christoffel_and_descartes_gauss_bonnet(
        2,
        [
            {"name": "tet", "V": 4, "E": 6, "F": 4, "vertex_turns": [Fraction(1, 2)] * 4},
            {"name": "cube", "V": 8, "E": 12, "F": 6, "vertex_turns": [Fraction(3, 4)] * 8},
            {"name": "torus7v", "V": 7, "E": 21, "F": 14, "vertex_turns": [Fraction(1)] * 7},
        ],
    )
    check(
        "P18_cup_product_and_descartes_gb",
        p18_t2["cup_det"] == 49 and p18_wdg["cup_det"] == 0 and p18_t2["betti_Q"] == p18_wdg["betti_Q"]
        and doubled["betti_Q"] == flipped["betti_Q"] == (1, 2, 1)
        and doubled["cup_det"] == 196 and doubled["chain_boundary"] == []
        and flipped["chain_boundary"] == [(0, 1, -2), (0, 3, 2), (1, 3, -2)]
        and flipped["cup_matrix"] is None and flipped["cup_det"] is None
        and p18_gb["all_descartes_gauss_bonnet_exact"],
        "Torus and wedge give 49 and 0. Doubling the torus cycle gives 196; reversing one triangle leaves a boundary.",
    )

    # P19: Galois/Lie Killing & Arrow 2/64 + BoS mixed NE + KKT
    p19_lie = P.GaloisSheafLieAndNumberTheoryEngine.lie_killing_cartan_and_sl2z()
    p19_game = P.LogicCategoryAndMechanismEngine.nash_arrow_vcg_and_quadratic_kkt()
    check(
        "P19_lie_killing_arrow_bos_kkt",
        p19_lie["sl2_det_K"] == -128 and p19_lie["so3_det_K"] == -8 and p19_lie["heis3_det_K"] == 0
        and p19_game["arrow_transitive_count"] == 2 and p19_game["arrow_dictatorships"] == [(0, 0, 0), (1, 1, 1)]
        and p19_game["bos_mixed_ne_exact"] and p19_game["kkt_strict_optimal"],
        "Killing dets (-128,-8,0), Arrow 2/64 dictatorships, BoS 6/5 & KKT optimality",
    )

    # P20: CollatzAffineTransportEngine K=20 decoder + ResidualTransportAndObstructionEngine HR.2 & SZ52
    p20_col = P.CollatzAffineTransportEngine.collatz_offset_decoder_and_first_crossings(20)
    p20_tr = P.ResidualTransportAndObstructionEngine.residual_transport_semijoin_and_retraction_wall()
    p20_hr = P.ResidualTransportAndObstructionEngine.hr2_sat_lie_jet_and_zsygmondy_audit()
    check(
        "P20_collatz_decoder_hr2_sz52_guard",
        p20_col["sole_unit_only"] and p20_col["decoder_round_trip_11101100"]
        and p20_tr["sz52_retraction_fixed_but_nonzero_residual"] and p20_hr["hr2_separated"],
        "Collatz decoder K=20 sole unit '10', SZ52 R(0)=1 & HR.2 disjoint XOR masks",
    )

    # P21: AsciiSessciiAndBoundaryEngine: aperture, (r, H(x)), borrow cocycle, abelian walls & P=(4,6,5,7,1,2,3)
    p21_ap = P.AsciiSessciiAndBoundaryEngine.ascii_aperture_decompose(ord("a"))
    p21_cp = P.AsciiSessciiAndBoundaryEngine.complementary_ascii_parity_coordinates()
    p21_bc = P.AsciiSessciiAndBoundaryEngine.exact_borrow_cocycle_audit(24)
    p21_sc = P.AsciiSessciiAndBoundaryEngine.sesscii_chart_transport_and_ribosome_audit()
    check(
        "P21_ascii_aperture_sesscii_borrow_cocycle",
        p21_ap["all_256_bijective"] and p21_ap["flags"]["is_lower"]
        and p21_cp["recovered_all_128"] and p21_cp["center_paths_separated"]
        and p21_bc["borrow_identity_exact"] and p21_bc["cocycle_identity_exact"]
        and p21_sc["chart_transport_exact"] and p21_sc["finite_observer_collision"],
        "256-byte aperture, 128/128 (r,H), borrow cocycle & SESSCII P=(4,6,5,7,1,2,3) + (24,63) observer collision",
    )

    # P22: PhysicalConstantIncidenceEngine: affine-invariant equipoise I(S) & mod-2 integral lift ((1,1),(1,3))
    p22_eq = P.PhysicalConstantIncidenceEngine.dimensional_equipoise_kernel()
    p22_m2 = P.PhysicalConstantIncidenceEngine.mod2_integral_lift_audit()
    p22_uni = P.PhysicalConstantIncidenceEngine.unimodular_coupled_laws_audit()
    check(
        "P22_physical_constants_equipoise_mod2_lift",
        p22_eq["equipoise_rank"] == 3 and p22_eq["affine_rechart_invariant"] and p22_eq["open_extension_rank_with_Rgas"] == 4
        and p22_m2["mod2_obstruction_witness"] and p22_m2["even_lift_passing_twin"]
        and p22_uni["full_carrier_equivalence"] and p22_uni["wrong_loop_coeff_detected"],
        "SI equipoise rank 3->4 open extension, mod-2 lift countermodel ((1,1),(1,3)) & GL_3(Z) invariance",
    )

    # P23: TerminologyTopologyEngine: standalone sample, live TSVs, graph connectivity, synthetic bad rejection & live residual override
    p23_st = P.TerminologyTopologyEngine.audit_terminology_tables()
    p23_fc = P.TerminologyTopologyEngine.forbidden_collapses_audit()
    p23_pr_bad = P.TerminologyTopologyEngine.presentation_residuals_schema_audit({"R01_missing_source_object": 1})
    p23_live = P.TerminologyTopologyEngine.audit_terminology_tables(
        ROOT / "terminology" / "OBJECT_TYPES.tsv",
        ROOT / "terminology" / "TERMINOLOGY_TRANSITIONS.tsv",
        ROOT / "terminology" / "GLOSSARY.md",
    )
    p23_pr_live = P.TerminologyTopologyEngine.presentation_residuals_schema_audit(
        live_metrics={
            "orphan_count": p23_live["orphan_count"],
            "missing_endpoints": len(p23_live["missing_endpoints"]),
            "glossary_missing": len(p23_live["glossary_missing_types"]),
        }
    )
    check(
        "P23_terminology_topology_and_tsv_integrity",
        p23_st["all_endpoints_valid"] and p23_st["bad_endpoint_rejected"]
        and p23_st["transition_count"] == 20 and all(p23_fc.values())
        and not p23_pr_bad["schema_complete"] and p23_pr_bad["failing_twin_rejected"]
        and p23_pr_live["schema_complete"]
        and _expect_exc(ValueError, lambda: P.TerminologyTopologyEngine.audit_terminology_tables(ROOT / "terminology" / "OBJECT_TYPES.tsv"))
        and p23_live["all_endpoints_valid"] and p23_live["type_count"] == 165 and p23_live["transition_count"] == 200
        and p23_live["orphan_count"] == 0 and p23_live["weakly_connected_components"] == 1
        and p23_live["non_newtonian_clock_not_root"] and p23_live["glossary_missing_types"] == [],
        f"Standalone, graph-connected live TSVs (0 orphans, WCC=1) & glossary verified ({p23_live['type_count']} types, {p23_live['transition_count']} transitions)",
    )

    # P24: TemporalRhythmAndChoreographyEngine: custom (m=13, b=5), aligned b==ms guard, graded cocycle, Fredholm & 53-bit JD
    p24_custom = P.TemporalRhythmAndChoreographyEngine.temporal_categories_and_rhythm_audit(
        m=13, b=5, tempo_num=150, tempo_den=60, meter_stride=4,
    )
    p24_aligned = P.TemporalRhythmAndChoreographyEngine.temporal_categories_and_rhythm_audit(
        m=8, b=4, tempo_num=120, tempo_den=60, meter_stride=4,
    )
    p24_single = P.TemporalRhythmAndChoreographyEngine.temporal_categories_and_rhythm_audit(m=7,b=1)
    p24_pairs = P.TemporalRhythmAndChoreographyEngine.phase_moment_rank_and_step_descent_audit()
    p24_ep = P.TemporalRhythmAndChoreographyEngine.four_epochs_and_open_tail_pigeonhole_audit()
    p24_ch = P.TemporalRhythmAndChoreographyEngine.coupled_choreography_and_moving_base_audit()
    p24_cw = P.TemporalRhythmAndChoreographyEngine.multi_clock_cocycle_and_cwr_obstruction_audit()
    p24_dm = P.TemporalRhythmAndChoreographyEngine.dispersive_delay_schur_memory_and_lag_cov_audit()
    check(
        "P24_temporal_rhythm_epochs_cwr_dispersive",
        p24_custom["all_checks_passed"] and p24_custom["gaps"] == (3, 3, 2, 3, 2)
        and p24_custom["tempo_rate"] == Fraction(5, 2)
        and p24_aligned["all_checks_passed"] and not p24_aligned["meter_vs_cycle_separated"]
        and p24_single["all_checks_passed"] and not p24_single["nonuniform_perturbation_breaks_ratio"]
        and p24_pairs["step_determined_by_signed_pair"] and not p24_pairs["lex_descends_every_step"]
        and p24_pairs["T_V_conflicts"] == [(7,-1),(7,1)]
        and p24_ep["repeated_ninth_words"] == (0,1,2,4,8,16,32,64)
        and _expect_exc(TypeError, lambda: P.TemporalRhythmAndChoreographyEngine.temporal_categories_and_rhythm_audit(m=8.0))
        and p24_ep["all_checks_passed"] and p24_ep["pigeonhole_all_128_extensions_collide"]
        and p24_ch["all_checks_passed"] and p24_ch["pin_triples_checked"] == 11025
        and p24_cw["all_checks_passed"] and p24_cw["ieee64_grid_collapses_1ns"]
        and p24_dm["all_checks_passed"] and p24_dm["schur_E1"] == Fraction(5, 2),
        "Custom (13,5) Sturmian, aligned b==4 guard, 53-bit JD collapse, float rejection, 11,025 pins & graded cocycle",
    )

    # P25: DifferentialSyndromeAndRetimingEngine: [8,4,4] (7,21) folding, 32,640 lane rescue, Turyn [24,12,8] & 3-way flush -> 0
    p25_l5 = P.DifferentialSyndromeAndRetimingEngine.five_layer_retiming_hierarchy_and_law4_audit()
    p25_tg = P.DifferentialSyndromeAndRetimingEngine.turyn_golay_lift_and_addressed_boundary_derivative_audit()
    p25_pj = P.DifferentialSyndromeAndRetimingEngine.plural_jitter_schur_covariance_and_psd_audit()
    p25_sd = P.DifferentialSyndromeAndRetimingEngine.silicon_dither_sigma_delta_and_sign_flip_flush_audit()
    check(
        "P25_law4_turyn_golay_dither_sd_flush",
        p25_l5["all_checks_passed"] and p25_l5["layer2_h8_weight2_split"] == (7, 21)
        and p25_l5["law4_rescued"] == 32640 and p25_l5["syn_only_cw_missed"] == 1920
        and p25_l5["naive_leader_recon_missed"] == 30720
        and p25_l5["syndrome_agreements_on_addition"] == 4480
        and p25_l5["missed_internal_carries"] == 1564
        and p25_pj["all_principal_pairs"] == (Fraction(9,25), Fraction(9,25), 1)
        and not p25_pj["tikhonov_invents_null_energy"]
        and p25_tg["all_checks_passed"] and p25_tg["golay_min_nonzero_weight"] == 8 and p25_tg["same_code_twin_min_weight"] == 4
        and p25_pj["all_checks_passed"] and p25_pj["schur_bad_joint"] == Fraction(-7, 25)
        and p25_sd["all_checks_passed"] and p25_sd["int_flush_final_e"] == 0,
        "32,640/32,640 lane rescue, [8,4,4] (7,21) folding, Turyn [24,12,8], Schur -7/25, 16,384 dither & 3-way flush",
    )

    # P26: DifferentialSyndromeAndRetimingEngine: unique d=1 peak, triadic dissent, Pythagorean helix Xi_h & order census
    p26_ch = P.DifferentialSyndromeAndRetimingEngine.subtle_detune_triadic_basin_and_chirality_audit()
    p26_jp = P.DifferentialSyndromeAndRetimingEngine.triad_jitter_identity_and_fiber_scope_audit(n_max=15)
    check(
        "P26_detune_triadic_chirality_order_var",
        p26_ch["all_checks_passed"] and p26_ch["decode_profile"] == (
            Fraction(0), Fraction(1), Fraction(0), Fraction(0),
            Fraction(0), Fraction(0), Fraction(0), Fraction(0),
        )
        and p26_ch["xi_tumble_h1"] > 0 and p26_ch["xi_tumble_h4"] < 0
        and p26_ch["xi_tumble_h3"] == Fraction(30921792,1953125)
        and p26_jp["all_checks_passed"]
        and p26_jp["j_closed_sample_2_to_13"] == (2, 2, 2, 6, 2, 8, 6, 8, 6, 18, 6, 16)
        and _expect_exc(TypeError, lambda: P.DifferentialSyndromeAndRetimingEngine.triad_jitter_identity_and_fiber_scope_audit(n_max=15.0))
        and _expect_exc(ValueError, lambda: P.DifferentialSyndromeAndRetimingEngine.triad_jitter_identity_and_fiber_scope_audit(n_max=5)),
        "Exhaustive d=1 peak, Pythagorean helix Xi_h tumbling, order census n=2..15 exact + float/range guard",
    )

    # P27: HFieldAndTransportEngine + instance calls on ResidualTransportAndObstructionEngine
    p27_inst = P.ResidualTransportAndObstructionEngine()
    p27_r1 = p27_inst.residual_transport_semijoin_and_retraction_wall()
    p27_r2 = p27_inst.hr2_sat_lie_jet_and_zsygmondy_audit()
    p27_hf = P.HFieldAndTransportEngine.h_field_envelope_and_pressure_audit()
    p27_tc = P.HFieldAndTransportEngine.transport_contract_audit()
    check(
        "P27_hfield_envelope_pressure_and_transport_contract",
        p27_r1["operator_transport_exact"] and p27_r1["semijoin_pairwise_ok_global_empty"]
        and p27_r2["hr2_separated"] and p27_r2["lie_jet_grobner_monics"]
        and p27_hf["envelope_non_collapse"] and p27_hf["pi_u_directional_separated"]
        and p27_hf["closed_pullback_lossless"] and p27_hf["common_source_open_fails_pullback"]
        and p27_hf["six_layer_aperture_separated"]
        and p27_tc["valid_contract_ok"] and p27_tc["missing_lift_rejected"]
        and p27_tc["missing_boundary_rejected"] and p27_tc["broken_roundtrip_rejected"]
        and p27_tc["broken_law_rejected"],
        "Flex H(R), Pi_u pressure, open vs closed pullback, 8-field transport contract & ResidualTransport instance calls",
    )

    # P28: Honda height-h exact p-adic valuation + failing twin separation
    _ut_honda = P.UniversalTransitionBridgeEngine.honda_height_h_padic_valuation_audit()
    check(
        "P28_HondaPadicFailingTwinAndModCongruence",
        _ut_honda["all_checks_passed"]
        and _ut_honda["exact_valuation_equality_zero_loss"]
        and _ut_honda["exact_mod_p_ph_minus1_congruence"]
        and _ut_honda["valuation_slopes_per_m"] == {"p=2,h=1": 0, "p=2,h=2": 2, "p=2,h=3": 6, "p=3,h=2": 3}
        and _ut_honda["deformed_denominator_failing_twin_v2_c16"] == 9,
        "Exact height-h Honda slope equality with zero digit-sum loss + j=2 failing twin drops v_2(c_16) 10 -> 9",
    )

    # P29: General gauge-invariant Sachs-Holonomy K_4 (all 6 edges complex) + Pauli H^2/Gram separation
    _ut_gauge = P.UniversalTransitionBridgeEngine.invariant_type_and_gauge_holonomy_audit()
    # In characteristic two the difference of the two orders is
    # unchanged by a symmetric addition. The squares can still change.
    v4 = [[g ^ h for h in range(4)] for g in range(4)]
    def lifts(diagonal):
        omega = [[((g >> 1)*(h & 1) + diagonal*((g & 1)*(h & 1) + (g >> 1)*(h >> 1))) % 2
                  for h in range(4)] for g in range(4)]
        return P.RefinementHolonomy.finite_group_h2_extension(v4, 2, omega)
    dihedral, quaternion = lifts(0), lifts(1)
    check(
        "P29_GaugeInvariantSachsHolonomyAndPauliWitness",
        _ut_gauge["all_checks_passed"]
        and dihedral["commutator_antisym"] == quaternion["commutator_antisym"]
        and dihedral["commutator_antisym"][1][2] == 1
        and dihedral["order_spectrum"] == {1:1, 2:5, 4:2}
        and quaternion["order_spectrum"] == {1:1, 2:1, 4:6}
        and _ut_gauge["pauli_h2_nontrivial_with_pd_gram"]
        and _ut_gauge["y_adjoint_and_transpose_diagonal"] == (1, -1)
        and _ut_gauge["general_k4_gauge_invariant"]
        and _ut_gauge["real_edge_freeze_misconfig_broken"]
        and _ut_gauge["refuted_1_over_sqrt3_at_4_over_7"] == Fraction(-121, 343),
        "Pauli H^2 != PSD loss, general Q[i] K_4 gauge-invariant Sachs det & real-edge freeze misconfiguration separated",
    )

    # P30: Laguerre k=7->8 phase transition, Sturm real-root test & Collatz Midy complement
    _ut_lag = P.UniversalTransitionBridgeEngine.spectral_inertia_laguerre_and_boundary_obstruction_audit()
    _ut_col = P.UniversalTransitionBridgeEngine.collatz_midy_trade_and_complement_tree_audit()
    check(
        "P30_LaguerreP7P8PhaseTransitionAndCollatzMidy",
        _ut_lag["all_checks_passed"]
        and _ut_lag["k7_tangent_k8_phase_transition_exact"]
        and _ut_col["all_checks_passed"]
        and _ut_col["collatz_midy_verified_words_le7"] > 0
        and _ut_col["thm_c_sharpness_failing_twin_w0011_q17"] == (-1, 3),
        "Infinite P_k Laguerre ladder k=7 tangent vs k=8 opening + Collatz Midy complement & q=17 scope-2 twin",
    )

    # P31: MisunderstandingDiagnosticEngine whole & part audits, human report & failing twins
    _md_all = P.MisunderstandingDiagnosticEngine.audit_all_misunderstandings("all")
    _md_whole = P.MisunderstandingDiagnosticEngine.audit_all_misunderstandings("whole")
    _md_rep = P.MisunderstandingDiagnosticEngine.format_human_report("all")
    check(
        "P31_MisunderstandingDiagnosticWholeAndParts",
        joint_predictions() and _md_all["all_checks_passed"]
        and _md_all["passed_count"] == 16
        and _md_all["total_count"] == 16
        and _md_whole["passed_count"] == 6
        and all(f"[{mid}]" in _md_rep for mid in P.MisunderstandingDiagnosticEngine.list_ids())
        and _expect_exc(ValueError, lambda: P.MisunderstandingDiagnosticEngine.audit_misunderstanding("M99"))
        and _expect_exc(TypeError, lambda: P.MisunderstandingDiagnosticEngine.audit_misunderstanding(1.5)),  # type: ignore[arg-type]
        "16/16 whole+part misunderstandings live-verified + clean human report & ValueError/TypeError guards",
    )

    # P32: Relational Distinction v6 + 2026-12-11 horizon-return bridges (all exact Z/Q, 0 floats)
    _ut_full = P.UniversalTransitionBridgeEngine.full_universal_transitions_audit()
    _ut_phase = _ut_full["audits"]["all_phase_cocycle_and_noncommuting_settling"]
    _ut_hs = _ut_full["audits"]["overlap_hs_defect_and_noncommuting_sequential"]
    _ut_tess = _ut_full["audits"]["unbounded_tessellation_dalzell_and_mersenne_fold"]
    _ut_not = _ut_full["audits"]["three_not_eversion_c9_and_collatz_rotation"]
    check(
        "P32_RelationalDistinctionAndHorizonBridges",
        _ut_full["all_checks_passed"]
        and len(_ut_full["audits"]) == 15
        and _ut_phase["noncommuting_settling_exact"]
        and _ut_phase["noncommuting_eigs"] == (Fraction(16, 25), Fraction(34, 25))
        and _ut_hs["hs_defect_incompat"] == Fraction(1, 36)
        and _ut_tess["dalzell_q1_and_brackets"][0] == Fraction(22, 7)
        and _ut_tess["mersenne_rotate_xor_exact"]
        and _ut_not["three_not_russell_dissolved"]
        and _ut_not["energy_changes_under_rotation_twin"] == (Fraction(40, 13), Fraction(36, 13)),
        "15/15 universal bridges: non-commuting settling, D(A,B)=1/36, Dalzell (-4)^n, Mersenne rotl-XOR, 3-NOT & Collatz rot",
    )

    # P33: comparison_rows & scoped_not keep unavailable/one-sided rows in `open`, never silently in `excluded`
    w_cmp = P.Whole.from_tuples(
        ("x", "y", "t"),
        [(P.VOID, 0, 0), (1, 1, 1), (P.AtLeast(1), 1, 1), (2, P.VOID, 1)],
    )
    cmp_xy = w_cmp.comparison_rows(("x", "y"), (1, 1))
    check(
        "P33_comparison_rows_hit_excluded_open",
        cmp_xy == {"hit": (1,), "excluded": (0, 3), "open": (2,)}
        and w_cmp.scoped_not("x", 2) == (w_cmp.occurrences[1],)
        and w_cmp.fiber_indices("x", 1) == (1,)
        and _expect_exc(ValueError, lambda: w_cmp.comparison_rows("x", P.VOID))
        and _expect_exc(ValueError, lambda: w_cmp.comparison_rows("x", P.AtLeast(1))),
        "hit/excluded/open separated cleanly on VOID and AtLeast rows; non-equating targets rejected",
    )

    from retained_conditions import spectral_check, confluence_check, feedback_check
    check("P34_MovingNilpotentBlocks", spectral_check(), "finite Sylvester inverse and moving-family derivative")
    check("P35_LocalAndGlobalJoining", confluence_check(), "local joins retain the nonterminating fork counterexample")
    check("P36_FeasibleFeedbackOutput", feedback_check(), "one output needs feasibility and invariance")

    passed = sum(1 for _, ok, _ in results if ok)
    for name, ok, detail in results:
        print(f"[{'PASS' if ok else 'FAIL'}] {name:<44} | {detail}")
    print(f"Summary: {passed}/{len(results)} probes passed")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
