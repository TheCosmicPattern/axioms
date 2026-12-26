#!/usr/bin/env python3
"""
self_audit_axioms.py — Nine-Gate Release, Terminology, Clean-Room & Reciprocity Verifier.

Gates:
  1. AST Zero-Float, Zero-.bit_count(), Zero Local-Path & Exact Package Inventory (68 classes, 76 PUBLIC_API, 48 CLI flags).
  2. Outward Prose, Terminology & Code Hygiene (zero shorthand, placeholders, A######, docket/stub tags, prose !, backtick-LaTeX, chronology, or defensive negation clutter).
  3. Symmetric K_6 15-Face Triangle Reciprocity (15 x 8 = 120 directed = 60 pairs) & Zero Broken Markdown Links.
  4. Context Headers, Sequential Numbering, Reason & Failing Twin Non-Vacuity across all 23 Relations (>= 3 sections) & 36 Atlas Part-B Theorems.
  5. Terminology Topology Audit (165 object types, 200 reversible transitions, 28 forbidden collapses, 16 residuals, connected non-Newtonian graph).
  6. Live Metric Consistency across root README.md and INDEX.md.
  7. Meta-Reflexive Whole Audit (defect_size == 0) & Clean L8 CENSUS_MANIFEST.tsv Update (0 local paths).
  8. Live Subprocess Verification Suites (python3 -B -m pure_relations --verify & verification/probes.py).
  9. Clean-Room Isolated Tempdir Execution of standalone `pure_relations/`.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from typing import Any

ROOT = Path(__file__).resolve().parent.parent

K6_EDGES: dict[tuple[int, int], str] = {
    (0, 1): "axioms/relational_whole.md",
    (0, 2): "axioms/discrete_incidence.md",
    (0, 3): "axioms/partial_offset_continuum.md",
    (0, 4): "axioms/residual_closure.md",
    (1, 2): "axioms/source_substantiation.md",
    (1, 3): "axioms/sectioned_quotient_folds.md",
    (2, 3): "axioms/toric_phase_interworking.md",
    (1, 4): "axioms/paired_evidence_and_exclusion.md",
    (2, 4): "axioms/chiral_orientation_and_horizon.md",
    (3, 4): "axioms/terminal_return_and_continuation.md",
    (0, 5): "axioms/refinement_holonomy_and_torsion.md",
    (1, 5): "axioms/cohomology_and_fiber_separation.md",
    (2, 5): "axioms/certified_archimedean_completion.md",
    (3, 5): "axioms/information_and_causal_intervention.md",
    (4, 5): "axioms/typed_categories_and_functoriality.md",
}

RELATION_FILES: tuple[str, ...] = (
    "relations/foundational_constructs_and_operators.md",
    "relations/finite_geometry_and_cyclic_transfers.md",
    "relations/arithmetic_cyclotomy_and_transducers.md",
    "relations/codes_trace_algebra_and_combinatorics.md",
    "relations/ascii_sesscii_and_boundary_delimiters.md",
    "relations/silicon_bit_routing_and_carriers.md",
    "relations/grammar_scripts_and_operator_dissolution.md",
    "relations/scene_presentation_and_standards.md",
    "relations/physical_constants_and_dimensional_incidence.md",
    "relations/continuum_transfer_and_operational_routing.md",
    "relations/spectral_boundary_and_physical_responses.md",
    "relations/heat_flow_equipoise_and_cavitation.md",
    "relations/collatz_affine_transport_and_carry_order.md",
    "relations/residual_transport_and_compactification_walls.md",
    "relations/measure_probability_and_martingales.md",
    "relations/complex_residues_and_harmonic_uncertainty.md",
    "relations/functional_operators_and_discrete_pdes.md",
    "relations/topology_cup_products_and_discrete_curvature.md",
    "relations/galois_sheaves_lie_and_number_rings.md",
    "relations/logic_categories_games_and_optimization.md",
    "relations/time_timing_rhythm_and_coupled_choreography.md",
    "relations/polytemporal_retiming_plural_jitter_and_differential_upgrades.md",
    "relations/universal_transition_connections_and_relative_offsets.md",
)

TERMINOLOGY_DOCS: tuple[str, ...] = (
    "terminology/GLOSSARY.md",
    "terminology/SYMBOL_CONVENTIONS.md",
)

ATLAS_DOCS: tuple[str, ...] = (
    "atlas/MISUNDERSTANDINGS.md",
    "atlas/THEOREM_ATLAS.md",
    "atlas/OPEN_FRONTIERS.md",
    "atlas/DISCIPLINE.md",
)

OUTWARD_DOCS: tuple[str, ...] = (
    tuple(K6_EDGES.values())
    + RELATION_FILES
    + TERMINOLOGY_DOCS
    + ATLAS_DOCS
    + ("INDEX.md", "README.md")
)

SHORTHAND_PATTERN = re.compile(
    r"(?:N'T|\bn't\b|\bnKot\b|\bskm\b|\bbetwixt\b|\bdiamorph\w*\b|\bapposed\b|"
    r"\b(?:WHO|WHAT|WHEN|WHERE|WHY|HOW|WHICH|AFT|WAY)\b|\\mathrm\{(?:N'T|aft|un)\})"
)
BACKTICK_SHORTHAND_PATTERN = re.compile(
    r"(?<![A-Za-z0-9_])(?:N'T|WHO|WHAT|WHEN|WHERE|WHY|HOW|WHICH|AFT|WAY)(?![a-z0-9_])"
)
PLACEHOLDER_PATTERN = re.compile(r"(?:\bTODO\b|\bTBD\b|\bFIXME\b|\bXXX\b|\bPLACEHOLDER\b|\[insert )", re.I)
OEIS_CODE_PATTERN = re.compile(r"\bA\d{6}\b")
MD_LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)#?\s]+)(?:#[^)]*)?\)")
CHRONO_DEFENSIVE_PATTERN = re.compile(
    r"(?:\bWave\s+\d+\b|\bBridges\s+(?:XII|XIII)\b|\bTier\s+[1234]\b|"
    r"proves_collatz[_]conjecture|proves_continuum[_]pde_regularity|"
    r"\bNOT\s+CLAIMED\b|\bnot\s+claimed\b|\bnot\s+(?:a\s+)?conjecture\s+proof\b|"
    r"\bnot\s+continuum\s+PDE\s+claim\b|\bU(?:0[1-9]|1[0-9]|2[0-8])\b|/Users[/]|~/[A-Za-z0-9._-])"
)
PY_CLUTTER_PATTERN = re.compile(
    r"(?:\bWave\s+\d+\b|\bBridges\s+(?:XII|XIII)\b|"
    r"proves_collatz[_]conjecture|proves_continuum[_]pde_regularity|"
    r"\bNOT\s+CLAIMED\b|\bnot\s+claimed\b|\bnot\s+(?:a\s+)?conjecture\s+proof\b|"
    r"\bnot\s+continuum\s+PDE\s+claim\b|/Users[/]|~/[A-Za-z0-9._-])"
)


def _strip_code_spans(md_text: str) -> str:
    """Remove fenced code blocks and inline backtick code spans, keeping prose and math."""
    no_fences = re.sub(r"```.*?```", " ", md_text, flags=re.S)
    return re.sub(r"`[^`\n]+`", " ", no_fences)


def _strip_code_and_math(md_text: str) -> str:
    """Strip code spans and LaTeX math spans before scanning markdown links."""
    s = _strip_code_spans(md_text)
    s = re.sub(r"\$\$.*?\$\$", " ", s, flags=re.S)
    return re.sub(r"\$[^$\n]+\$", " ", s)


def gate_1_ast_and_inventory() -> tuple[bool, dict[str, int], list[str]]:
    errors: list[str] = []
    pkg_files = sorted((ROOT / "pure_relations").glob("*.py"))
    py_files = pkg_files + [ROOT / "verification" / "probes.py", ROOT / "verification" / "retained_conditions.py", Path(__file__).resolve()]
    class_count = 0

    for pf in py_files:
        src = pf.read_text(encoding="utf-8")
        tree = ast.parse(src, filename=str(pf))
        if pf.name != "probes.py":
            floats = [
                n.lineno
                for n in ast.walk(tree)
                if isinstance(n, ast.Constant) and isinstance(n.value, float)
            ]
            if floats:
                errors.append(f"{pf.name}: float AST literals at lines {floats[:5]}")
        bit_counts = [
            n.lineno
            for n in ast.walk(tree)
            if isinstance(n, ast.Attribute) and n.attr == "bit_count"
        ]
        if bit_counts:
            errors.append(f"{pf.name}: .bit_count() calls at lines {bit_counts[:5]}")
        if pf.parent.name == "pure_relations":
            class_count += sum(1 for n in tree.body if isinstance(n, ast.ClassDef))

    sys.path.insert(0, str(ROOT))
    import pure_relations as pr  # noqa: E402
    pub_count = len(pr.PUBLIC_API)

    cli_src = (ROOT / "pure_relations" / "cli.py").read_text(encoding="utf-8")
    cli_count = len(re.findall(r'mode\.add_argument\(\s*"(--[a-z0-9-]+)"', cli_src))

    mod_count = len(pkg_files)
    if mod_count != 18:
        errors.append(f"pure_relations/*.py module count={mod_count}, expected 18")
    if class_count != 68:
        errors.append(f"pure_relations/*.py AST class count={class_count}, expected 68")
    if pub_count != 76:
        errors.append(f"pure_relations.PUBLIC_API count={pub_count}, expected 76")
    if cli_count != 48:
        errors.append(f"pure_relations CLI flag count={cli_count}, expected 48")

    try:
        col_inst = pr.CollatzAffineTransportEngine()
        _ = col_inst.collatz_offset_decoder_and_first_crossings(5)
        _ = col_inst.collatz_two_semigroups_all_splits_and_cosets()
        r_inst = pr.ResidualTransportAndObstructionEngine()
        _ = r_inst.residual_transport_semijoin_and_retraction_wall()
        _ = r_inst.hr2_sat_lie_jet_and_zsygmondy_audit()
        hf_inst = pr.HFieldAndTransportEngine()
        _ = hf_inst.h_field_envelope_and_pressure_audit()
        _ = hf_inst.transport_contract_audit()
        ut_inst = pr.UniversalTransitionBridgeEngine()
        _ = ut_inst.relative_offset_and_t_blind_trade_audit()
        md_inst = pr.MisunderstandingDiagnosticEngine()
        _ = md_inst.audit_misunderstanding("M01")
    except Exception as exc:
        errors.append(f"Engine @staticmethod instance-call check failed: {exc}")

    return len(errors) == 0, {
        "modules": mod_count, "classes": class_count,
        "pub_names": pub_count, "cli_flags": cli_count,
    }, errors


DOCKET_STUB_PATTERN = re.compile(
    r"\b(?:ON(?:[1-9]|1[0-9])|SZ5[0-4]|EQ(?:4[8-9]|5[0-4]|6[7-9]|7[0-2])|GI20|"
    r"PT(?:47|48|81|392f?|399\*?)|TV(?:494|669|696)|PRCT|Rule-10|MSC\s+\d+|"
    r"EXACT\s+FINITARY\s+ENGINE|CERTIFIED\s+BRACKETED|"
    r"Theorem\s+[ADFIN](?![a-zA-Z0-9_])|Thms?\s+\d+\.\d+|Thm\s+(?:[ADFI]|6\b))\b"
    r"|(?<![A-Za-z0-9_])HR\.[12](?![A-Za-z0-9_])"
    r"|(?<![A-Za-z0-9_])NOTES\.md(?![A-Za-z0-9_])"
    r"|\bCompendi(?:um|a)\s+#\d+"
    r"|§6B(?![A-Za-z0-9_])"
)
EXCLAMATION_PROSE_PATTERN = re.compile(r"(?<![!<>=])!(?!=)")


def gate_2_outward_prose_and_code_hygiene() -> tuple[bool, dict[str, list[str]], list[str]]:
    errors: list[str] = []
    per_file_hits: dict[str, list[str]] = {}
    for rel in OUTWARD_DOCS + ("terminology/OBJECT_TYPES.tsv", "terminology/TERMINOLOGY_TRANSITIONS.tsv"):
        fp = ROOT / rel
        if not fp.exists():
            errors.append(f"Missing outward doc: {rel}")
            per_file_hits[rel] = ["MISSING"]
            continue
        text = fp.read_text(encoding="utf-8")
        no_fences = re.sub(r"```.*?```", " ", text, flags=re.S)
        stripped = _strip_code_spans(text)
        prose_only = _strip_code_and_math(text)
        hits: list[str] = []
        for lineno, line in enumerate(stripped.splitlines(), 1):
            for pat_name, pat in (
                ("shorthand", SHORTHAND_PATTERN),
                ("placeholder", PLACEHOLDER_PATTERN),
                ("catalog_code", OEIS_CODE_PATTERN),
                ("docket_stub", DOCKET_STUB_PATTERN),
            ):
                for m in pat.finditer(line):
                    hits.append(f"{pat_name}@L{lineno}:{m.group(0)}")
        if rel.endswith(".md"):
            for lineno, line in enumerate(prose_only.splitlines(), 1):
                for m in EXCLAMATION_PROSE_PATTERN.finditer(line):
                    hits.append(f"prose_exclamation@L{lineno}:{m.group(0)}")
        for lineno, line in enumerate(no_fences.splitlines(), 1):
            for span in re.findall(r"`([^`\n]+)`", line):
                for m in BACKTICK_SHORTHAND_PATTERN.finditer(span):
                    hits.append(f"backtick_shorthand@L{lineno}:{m.group(0)}")
                for m in DOCKET_STUB_PATTERN.finditer(span):
                    hits.append(f"backtick_docket_stub@L{lineno}:{m.group(0)}")
                if "\\" in span:
                    hits.append(f"backtick_latex@L{lineno}:{span[:40]}")
        for lineno, line in enumerate(text.splitlines(), 1):
            for m in CHRONO_DEFENSIVE_PATTERN.finditer(line):
                hits.append(f"chrono_defensive@L{lineno}:{m.group(0)}")
        per_file_hits[rel] = hits
        if hits:
            errors.append(f"{rel}: {hits[:5]}")

    for pf in sorted((ROOT / "pure_relations").glob("*.py")) + sorted((ROOT / "verification").glob("*.py")) + [ROOT / "shipping_pack" / "verify_shipping_pack.py"]:
        rel_py = str(pf.relative_to(ROOT))
        hits_py: list[str] = []
        for lineno, line in enumerate(pf.read_text(encoding="utf-8").splitlines(), 1):
            for m in PY_CLUTTER_PATTERN.finditer(line):
                hits_py.append(f"py_clutter@L{lineno}:{m.group(0)}")
        if hits_py:
            errors.append(f"{rel_py}: {hits_py[:5]}")

    extra_docs = sorted(ROOT.glob("shipping_pack/*.md")) + [
        ROOT / "verification" / "FEEDBACK_2026-11-25.md",
        ROOT / "CONTRIBUTING.md",
        ROOT / "SECURITY.md",
        ROOT / "CODE_OF_CONDUCT.md",
        ROOT / "pyproject.toml",
    ]
    home_leak_re = re.compile(r"(?:/Users[/]|~/[A-Za-z0-9._-])")
    for ed in extra_docs:
        if not ed.exists():
            continue
        rel_ed = str(ed.relative_to(ROOT))
        for lineno, line in enumerate(ed.read_text(encoding="utf-8").splitlines(), 1):
            if home_leak_re.search(line):
                errors.append(f"{rel_ed}: local_path_leak@L{lineno}")

    return len(errors) == 0, per_file_hits, errors


def gate_3_k6_and_links() -> tuple[bool, dict[str, list[str]], list[str]]:
    errors: list[str] = []
    broken_links: dict[str, list[str]] = {}
    basenames = {Path(v).name: v for v in K6_EDGES.values()}
    adj: dict[str, set[str]] = {v: set() for v in K6_EDGES.values()}

    for edge, rel in K6_EDGES.items():
        fp = ROOT / rel
        if not fp.exists():
            errors.append(f"Missing Axiom Face: {rel}")
            continue
        text = fp.read_text(encoding="utf-8")
        m_k6 = re.search(r"Symmetric \$K_6\$ Triangle Incidence.*$", text, re.S)
        if not m_k6:
            errors.append(f"{rel}: missing Symmetric K_6 Triangle Incidence block")
            continue
        sec6 = m_k6.group(0)
        targets = {basenames[t] for t in re.findall(r"\(([a-z_]+\.md)\)", sec6) if t in basenames}
        adj[rel] = targets
        u, v = edge
        expected = {
            K6_EDGES[tuple(sorted((u, w)))] for w in range(6) if w not in (u, v)
        } | {
            K6_EDGES[tuple(sorted((v, w)))] for w in range(6) if w not in (u, v)
        }
        missing = sorted(expected - targets)
        extra = sorted(targets - expected)
        if missing or extra:
            errors.append(f"{rel} K_6 neighbor mismatch: missing={missing}, extra={extra}")

    if sum(len(s) for s in adj.values()) != 120:
        errors.append("K_6 directed edge sum != 120")
    for a, nbrs in adj.items():
        for b in nbrs:
            if a not in adj.get(b, set()):
                errors.append(f"Non-reciprocal K_6 edge: {a} -> {b}")

    for rel in OUTWARD_DOCS:
        fp = ROOT / rel
        if not fp.exists():
            broken_links[rel] = ["MISSING"]
            continue
        bads: list[str] = []
        cleaned = _strip_code_and_math(fp.read_text(encoding="utf-8"))
        for m in MD_LINK_PATTERN.finditer(cleaned):
            tgt = m.group(1)
            if tgt.startswith(("http://", "https://", "mailto:", "file://")):
                continue
            if not (fp.parent / tgt).exists():
                bads.append(tgt)
        broken_links[rel] = bads
        if bads:
            errors.append(f"{rel}: broken links {bads[:5]}")

    return len(errors) == 0, broken_links, errors


def gate_4_headers_reasons_and_twins() -> tuple[bool, list[str]]:
    errors: list[str] = []
    for rel in tuple(K6_EDGES.values()) + TERMINOLOGY_DOCS + RELATION_FILES + ATLAS_DOCS:
        txt = (ROOT / rel).read_text(encoding="utf-8")
        if "> **Context Header**" not in txt:
            errors.append(f"{rel}: missing standardized Context Header")

    for rel in RELATION_FILES:
        txt = (ROOT / rel).read_text(encoding="utf-8")
        chunks = re.split(r"(?m)^## ", txt)[1:]
        if len(chunks) < 3:
            errors.append(f"{rel}: only {len(chunks)} ## sections (expected >= 3)")
            continue
        for idx, chunk in enumerate(chunks, 1):
            heading = chunk.splitlines()[0]
            if not heading.startswith(f"{idx}. "):
                errors.append(f"{rel} §{idx}: expected numbered header '{idx}. ', got {heading[:35]!r}")
            if "Reason" not in chunk:
                errors.append(f"{rel} §{idx}: missing Reason")
            if "failing twin" not in chunk.lower():
                errors.append(f"{rel} §{idx}: missing Failing Twin")

    atlas = (ROOT / "atlas" / "THEOREM_ATLAS.md").read_text(encoding="utf-8")
    part_b = atlas.split("## Part B", 1)[1] if "## Part B" in atlas else ""
    theorems = re.split(r"(?m)^###\s+\d+\.", part_b)[1:]
    if len(theorems) != 36:
        errors.append(f"atlas/THEOREM_ATLAS.md Part B count={len(theorems)}, expected 36")
    face_anchor_pat = re.compile(
        r"Generating Core Faces.*?\b(?:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII|XIII|XIV|XV)\b"
    )
    for idx, th in enumerate(theorems, 1):
        if "Reason:" not in th:
            errors.append(f"THEOREM_ATLAS.md Theorem {idx}: missing Reason:")
        if "failing twin" not in th.lower():
            errors.append(f"THEOREM_ATLAS.md Theorem {idx}: missing Failing Twin")
        if not face_anchor_pat.search(th):
            errors.append(f"THEOREM_ATLAS.md Theorem {idx}: missing valid Generating Core Faces anchor")

    for rel in K6_EDGES.values():
        ftxt = (ROOT / rel).read_text(encoding="utf-8")
        if "> **Misunderstanding Addressed**:" not in ftxt:
            errors.append(f"{rel}: missing Misunderstanding Addressed callout")

    mis_path = ROOT / "atlas" / "MISUNDERSTANDINGS.md"
    mis_txt = mis_path.read_text(encoding="utf-8") if mis_path.exists() else ""
    for i in range(1, 17):
        if f"### M{i:02d}." not in mis_txt:
            errors.append(f"atlas/MISUNDERSTANDINGS.md: missing diagnostic section M{i:02d}")

    return len(errors) == 0, errors


def gate_5_terminology_topology(
    prose_hits: dict[str, list[str]],
    broken_links: dict[str, list[str]],
) -> tuple[bool, dict[str, int], list[str]]:
    errors: list[str] = []
    sys.path.insert(0, str(ROOT))
    import pure_relations as pr  # noqa: E402

    ot = ROOT / "terminology" / "OBJECT_TYPES.tsv"
    tr = ROOT / "terminology" / "TERMINOLOGY_TRANSITIONS.tsv"
    gl = ROOT / "terminology" / "GLOSSARY.md"
    res = pr.TerminologyTopologyEngine.audit_terminology_tables(ot, tr, gl)
    if res["type_count"] != 165:
        errors.append(f"OBJECT_TYPES.tsv count={res['type_count']}, expected 165")
    if res["transition_count"] != 200:
        errors.append(f"TERMINOLOGY_TRANSITIONS.tsv count={res['transition_count']}, expected 200")
    if not res["all_endpoints_valid"]:
        errors.append(f"Undeclared transition endpoints: {res['missing_endpoints']}")
    if res.get("orphan_count", -1) != 0:
        errors.append(f"Terminology graph has orphan types: {res.get('orphan_types')}")
    if res.get("weakly_connected_components", 0) != 1:
        errors.append(f"Terminology graph WCC={res.get('weakly_connected_components')}, expected 1")
    if res.get("cyclomatic_number", 0) < 15:
        errors.append(f"Terminology graph cyclomatic_number={res.get('cyclomatic_number')}, expected >= 15")
    if not res.get("non_newtonian_clock_not_root", False):
        errors.append("COORDINATE_TIME_CHART / ATOMIC_TICK must not be disconnected graph roots")
    if res.get("glossary_missing_types"):
        errors.append(f"terminology/GLOSSARY.md missing object types: {res['glossary_missing_types'][:10]}")

    glossary = gl.read_text(encoding="utf-8")
    for r_id in [f"`R{i:02d}`" for i in range(1, 17)]:
        if r_id not in glossary:
            errors.append(f"terminology/GLOSSARY.md missing residual coordinate {r_id}")
    if "Twenty-Eight Forbidden Type Collapses" not in glossary:
        errors.append("terminology/GLOSSARY.md missing Twenty-Eight Forbidden Type Collapses")

    live_res = pr.TerminologyTopologyEngine.presentation_residuals_schema_audit(
        live_metrics={
            "broken_links": sum(len(v) for v in broken_links.values()),
            "orphan_count": res["orphan_count"],
            "prose_hits": sum(len(v) for v in prose_hits.values()),
            "missing_endpoints": len(res["missing_endpoints"]),
            "glossary_missing": len(res.get("glossary_missing_types", ())),
        }
    )
    if not live_res["schema_complete"]:
        errors.append(f"Live R01..R16 presentation residual fixed-point failed: {live_res['live_residuals']}")

    return len(errors) == 0, {"types": res["type_count"], "transitions": res["transition_count"]}, errors


def gate_6_live_metric_consistency(counts: dict[str, int], verify_passed: int, probe_passed: int) -> tuple[bool, list[str]]:
    errors: list[str] = []
    checks: dict[str, tuple[str, ...]] = {
        "INDEX.md": (
            "15", "23", "36", "165", "200",
            f"`{counts['modules']}` source files",
            str(counts["classes"]), str(counts["pub_names"]), str(counts["cli_flags"]),
            f"{verify_passed}/{verify_passed}", f"{probe_passed}/{probe_passed}",
            "(1, 1, 1, 1, 1, 1, 1, 2)", "0x68E160", "20,408", "[15, 4, 8]", "5,338,123",
            "P = (4, 6, 5, 7, 1, 2, 3)", "(24, 63)", "E = ((1,1),(1,3))",
            "32,640/32,640", "[24, 12, 8]",
            "UniversalTransitionBridgeEngine",
            "MisunderstandingDiagnosticEngine",
            "atlas/MISUNDERSTANDINGS.md",
        ),
        "README.md": (
            "15", "23", "36", "165", "200",
            str(counts["classes"]), str(counts["pub_names"]), str(counts["cli_flags"]),
            f"{verify_passed}/{verify_passed}", f"{probe_passed}/{probe_passed}",
            "UniversalTransitionBridgeEngine",
            "MisunderstandingDiagnosticEngine",
            "atlas/MISUNDERSTANDINGS.md",
        ),
        "shipping_pack/AXIOMS_SHIPPING_PACK.md": (
            f"`{counts['modules']}` stdlib modules",
            f"`{counts['classes']}` classes",
            f"`{counts['pub_names']}` `PUBLIC_API` exports",
            f"`{counts['cli_flags']}` CLI flags",
            "165", "200",
            f"{verify_passed}/{verify_passed}", f"{probe_passed}/{probe_passed}",
            "`9/9`",
        ),
    }
    for fname, tokens in checks.items():
        text = (ROOT / fname).read_text(encoding="utf-8")
        for tok in tokens:
            if tok not in text:
                errors.append(f"{fname}: missing live metric/fact token {tok!r}")
    stale_guards = (
        ("atlas/MISUNDERSTANDINGS.md", (r"\b163\b", r"\b196\b", r"\b443\b", r"\bTR196\b")),
        ("atlas/OPEN_FRONTIERS.md", (r"\b163\b", r"\b196\b", r"\b443\b", r"\bTR196\b")),
        ("atlas/THEOREM_ATLAS.md", (r"`163` types", r"`196` connected bridges", r"\b443\b", r"\bTR196\b")),
        ("shipping_pack/AXIOMS_SHIPPING_PACK.md", (r"\b163\b", r"\b196\b", r"\b443\b", r"LOE-[CF]", r"HN pedants")),
    )
    for rel, stale_pats in stale_guards:
        txt = (ROOT / rel).read_text(encoding="utf-8")
        for pat in stale_pats:
            if re.search(pat, txt):
                errors.append(f"{rel}: stale count or internal tag matched {pat!r}")
    sym_txt = (ROOT / "terminology" / "SYMBOL_CONVENTIONS.md").read_text(encoding="utf-8")
    idx_txt = (ROOT / "INDEX.md").read_text(encoding="utf-8")
    for tok in ("`12` local roles", "`8` local roles"):
        if tok not in sym_txt or tok not in idx_txt:
            errors.append(f"SYMBOL_CONVENTIONS.md / INDEX.md inconsistent or missing symbol role token {tok!r}")
    return len(errors) == 0, errors


def gate_7_meta_whole_and_manifest(
    prose_hits: dict[str, list[str]],
    broken_links: dict[str, list[str]],
    check_manifest: bool = False,
) -> tuple[bool, dict[str, int], list[str]]:
    errors: list[str] = []
    sys.path.insert(0, str(ROOT))
    import pure_relations as pr  # noqa: E402

    tracked = sorted(
        list(OUTWARD_DOCS)
        + [
            "terminology/OBJECT_TYPES.tsv",
            "terminology/TERMINOLOGY_TRANSITIONS.tsv",
            "LICENSE",
            "NOTICE",
        ]
        + [str(p.relative_to(ROOT)) for p in sorted((ROOT / "pure_relations").glob("*.py"))]
        + ["verification/probes.py", "verification/retained_conditions.py", "verification/self_audit_axioms.py"]
    )
    rows: list[tuple[Any, ...]] = []
    manifest_rows: list[str] = []
    for rel in tracked:
        fp = ROOT / rel
        if rel.startswith("axioms/"):
            stratum = "GS_Axiom"
        elif rel.startswith("terminology/"):
            stratum = "GS_Terminology"
        elif rel.startswith("relations/"):
            stratum = "GS_Relation"
        elif rel.startswith("atlas/"):
            stratum = "GS_Atlas"
        elif rel in ("INDEX.md", "README.md", "LICENSE", "NOTICE"):
            stratum = "FS_Root"
        else:
            stratum = "RS_Executable"

        p_clean = 1 if len(prose_hits.get(rel, [])) == 0 else 0
        l_clean = 1 if len(broken_links.get(rel, [])) == 0 else 0
        ok = fp.exists() and p_clean == 1 and l_clean == 1
        rows.append((rel, stratum, p_clean, l_clean, "PASS" if ok else "FAIL"))

        data = fp.read_bytes()
        sha16 = hashlib.sha256(data).hexdigest()[:16]
        st = fp.stat()
        txt = data.decode("utf-8", errors="ignore")
        ax_hits = len(re.findall(r"\bAxiom\b", txt))
        rule_hits = len(re.findall(r"\b(?:Law|Safeguard|Theorem)\b", txt))
        manifest_rows.append(
            f"L8_AXIOMS_Current_Release\t{sha16}\t{st.st_size}\t{int(st.st_mtime)}\t{ax_hits}\t{rule_hits}\t0\t\t{rel}"
        )

    w = pr.Whole.from_tuples(["file_name", "stratum", "prose_clean", "links_clean", "gate_status"], rows)
    defects = w.defect_size(["prose_clean", "links_clean"], "gate_status")
    reg = w.epimorphic_regime(["prose_clean", "links_clean"], "gate_status")
    w_fail_twin = pr.Whole.from_tuples(
        ["file_name", "stratum", "prose_clean", "links_clean", "gate_status"],
        rows + [("_SYNTHETIC_FAIL_", "GS_Relation", 1, 1, "FAIL")],
    )
    twin_defects = w_fail_twin.defect_size(["prose_clean", "links_clean"], "gate_status")
    if defects != 0 or twin_defects == 0 or any(r[-1] != "PASS" for r in rows):
        errors.append(f"Meta-Whole audit failed: defect_size={defects}, twin_defects={twin_defects}, regime={reg}")

    manifest_path = ROOT / "CENSUS_MANIFEST.tsv"
    header = "lineage\tsha16\tsize\tmtime\taxiom_hits\trule_hits\trel10_count\trel10_dims\tpath"
    manifest_txt = manifest_path.read_text(encoding="utf-8") if manifest_path.is_file() else ""
    lines = manifest_txt.splitlines()
    def same_record(saved, current):
        fields, expected = saved.split("\t"), current.split("\t")
        return (len(fields) == len(expected) and re.fullmatch(r"-?[0-9]+", fields[3])
                and fields[:3] == expected[:3] and fields[4:] == expected[4:])

    if check_manifest:
        if lines[:1] != [header] or len(lines) != len(manifest_rows) + 1:
            errors.append("Census header or number of rows differs from the release inventory")
        for saved, current in zip(lines[1:], manifest_rows):
            # A checkout has new file times. The published time records the
            # earlier observation; all content-derived fields must still agree.
            if not same_record(saved, current):
                errors.append("Census mismatch for " + current.rsplit("\t", 1)[-1])
    else:
        prior = {row.rsplit("\t", 1)[-1]: row for row in lines[1:]}
        for i, current in enumerate(manifest_rows):
            saved = prior.get(current.rsplit("\t", 1)[-1], "")
            if same_record(saved, current):
                manifest_rows[i] = saved
        updated = "\n".join([header] + manifest_rows) + "\n"
        if updated != manifest_txt:
            with tempfile.TemporaryDirectory(dir=ROOT) as work:
                tmp_path = Path(work) / manifest_path.name
                tmp_path.write_text(updated, encoding="utf-8")
                os.replace(tmp_path, manifest_path)
        manifest_txt = updated
    user_prefix = "/" "Users/"
    path_leaks = sum(1 for row in manifest_rows if user_prefix in row or "~/" in row)
    if user_prefix in manifest_txt or "~/" in manifest_txt or len(manifest_rows) != len(rows):
        errors.append(
            f"Manifest cleanliness failed: rows={len(manifest_rows)}/{len(rows)}, path_leaks={path_leaks}"
        )

    return len(errors) == 0, {
        "tracked_files": len(rows),
        "meta_defect_size": defects,
        "path_leaks": path_leaks,
        "manifest_l8_rows": len(manifest_rows),
    }, errors


def completed_suite_count(output: str, label: str, unit: str) -> int:
    """Require one report in which every case ran and passed."""
    rows = re.findall(rf"^{label}: +(\d+)/(\d+) +{unit} passed\b", output, re.MULTILINE)
    if len(rows) != 1:
        return 0
    passed, total = map(int, rows[0])
    return passed if passed == total else 0


def gate_8_subprocess_suites() -> tuple[bool, int, int, list[str]]:
    errors: list[str] = []
    v_proc = subprocess.run(
        [sys.executable, "-B", "-m", "pure_relations", "--verify"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    v_passed = completed_suite_count(v_proc.stdout, "SUMMARY", "multi-epimorphic checks")
    if v_proc.returncode != 0 or not v_passed:
        errors.append(f"python3 -B -m pure_relations --verify failed (rc={v_proc.returncode})")

    p_proc = subprocess.run(
        [sys.executable, "-B", str(ROOT / "verification" / "probes.py")],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    p_passed = completed_suite_count(p_proc.stdout, "Summary", "probes")
    if p_proc.returncode != 0 or not p_passed:
        errors.append(f"verification/probes.py failed (rc={p_proc.returncode})")

    return len(errors) == 0, v_passed, p_passed, errors


def gate_9_cleanroom_isolation(expected_verify: int) -> tuple[bool, list[str]]:
    errors: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        dst = Path(tmp) / "pure_relations"
        shutil.copytree(ROOT / "pure_relations", dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        v_proc = subprocess.run(
            [sys.executable, "-B", "-m", "pure_relations", "--verify"],
            cwd=tmp,
            capture_output=True,
            text=True,
            check=False,
        )
        isolated_count = completed_suite_count(v_proc.stdout, "SUMMARY", "multi-epimorphic checks")
        if v_proc.returncode != 0 or not isolated_count or isolated_count != expected_verify:
            errors.append(f"Clean-room --verify failed in isolated tempdir (rc={v_proc.returncode})")

        for flag in (
            "--audit-terminology",
            "--audit-ascii-sesscii",
            "--audit-physical-constants",
            "--audit-timing-rhythm",
            "--audit-differential-upgrades",
            "--audit-hfield-transport",
            "--audit-universal-transitions",
            "--audit-misunderstandings",
        ):
            c_proc = subprocess.run(
                [sys.executable, "-B", "-m", "pure_relations", flag, "default"],
                cwd=tmp,
                capture_output=True,
                text=True,
                check=False,
            )
            if c_proc.returncode != 0:
                errors.append(f"Clean-room {flag} failed (rc={c_proc.returncode})")
            else:
                try:
                    json.loads(c_proc.stdout)
                except json.JSONDecodeError as exc:
                    errors.append(f"Clean-room {flag} invalid JSON: {exc}")
        exp_proc = subprocess.run(
            [sys.executable, "-B", "-m", "pure_relations", "--explain-misunderstandings", "whole"],
            cwd=tmp,
            capture_output=True,
            text=True,
            check=False,
        )
        if exp_proc.returncode != 0 or any(f"[M{i:02d}]" not in exp_proc.stdout for i in range(1, 7)):
            errors.append(f"Clean-room --explain-misunderstandings whole failed (rc={exp_proc.returncode})")
    return len(errors) == 0, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the nine release gates.")
    parser.add_argument("--check-manifest", action="store_true",
                        help="Compare the shipped census with this checkout without rewriting it.")
    args = parser.parse_args()
    ok1, counts, err1 = gate_1_ast_and_inventory()
    ok2, prose_hits, err2 = gate_2_outward_prose_and_code_hygiene()
    ok3, broken_links, err3 = gate_3_k6_and_links()
    ok4, err4 = gate_4_headers_reasons_and_twins()
    ok5, term_info, err5 = gate_5_terminology_topology(prose_hits, broken_links)
    ok8, v_passed, p_passed, err8 = gate_8_subprocess_suites()
    ok6, err6 = gate_6_live_metric_consistency(counts, v_passed, p_passed)
    ok7, meta_info, err7 = gate_7_meta_whole_and_manifest(prose_hits, broken_links, args.check_manifest)
    ok9, err9 = gate_9_cleanroom_isolation(v_passed)

    gates = [
        ("Gate 1: AST & Package Inventory", ok1, f"modules={counts['modules']}, classes={counts['classes']}, pub={counts['pub_names']}, cli={counts['cli_flags']}", err1),
        ("Gate 2: Prose, TSV & Code Hygiene", ok2, f"docs_checked={len(OUTWARD_DOCS) + 2}", err2),
        ("Gate 3: K_6 Reciprocity & Links", ok3, "15 faces x 8 links (120 directed = 60 pairs)", err3),
        ("Gate 4: Headers, Reasons & Twins", ok4, f"15 Faces + {len(RELATION_FILES)} Relations + 36 Theorems + 16 Diagnostics", err4),
        ("Gate 5: Terminology Topology", ok5, f"types={term_info['types']}, transitions={term_info['transitions']}", err5),
        ("Gate 6: Live Metric Consistency", ok6, "README.md & INDEX.md synced", err6),
        ("Gate 7: Whole Meta & Manifest", ok7, f"tracked={meta_info['tracked_files']}, L8={meta_info['manifest_l8_rows']}, leaks={meta_info['path_leaks']}", err7),
        ("Gate 8: Engine & Probes Suites", ok8, f"--verify={v_passed}/{v_passed}, probes={p_passed}/{p_passed}", err8),
        ("Gate 9: Clean-Room Isolation", ok9, f"isolated tempdir --verify={v_passed}/{v_passed} + 8 JSON + explain", err9),
    ]
    all_ok = True
    for label, ok, summary, errs in gates:
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {label:<34} | {summary}")
        if not ok:
            all_ok = False
            for e in errs[:10]:
                print(f"       -> {e}")
    print(f"\nSELF-AUDIT SUMMARY: {sum(1 for _, ok, _, _ in gates if ok)}/{len(gates)} release gates passed.")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

