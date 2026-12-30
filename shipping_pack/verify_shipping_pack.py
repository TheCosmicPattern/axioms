#!/usr/bin/env python3
"""verify_shipping_pack.py — Live snippet executor & hygiene verifier for shipping_pack/."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK_DIR = os.path.join(ROOT, "shipping_pack")
MANIFEST = os.path.join(ROOT, "CENSUS_MANIFEST.tsv")

PY_BLOCK_RE = re.compile(r"```python\n(.*?)```", re.DOTALL)
EXCL_PROSE_RE = re.compile(r"!")

# The quickstart promises a worked example for each of these public operations.
QUICKSTART = "PURE_RELATIONS_QUICKSTART.md"
CARDS = "F1_16_LIES.md"
CARD = re.compile(r'^## Lie #(\d+) \(`(M\d+)`\):', re.MULTILINE)
QUICKSTART_CALLS = {
    "archimedean_truncation_audit", "smith_normal_form_Z",
    "structural_causal_do_intervention", "scope_enlargement", "defect_size",
    "emit_next_coordinate", "minimal_acquisition",
}

# Keep the example in the same fresh interpreter (including -O) as before.
# Return calls actually reached in the package, even if a block prints output.
TRACE_EXAMPLE = """\
import json, sys
calls = set()
def observe(frame, event, arg):
    if event == "call" and frame.f_globals.get("__name__", "").startswith("pure_relations."):
        calls.add(frame.f_code.co_name)
sys.setprofile(observe)
try:
    exec(compile(sys.argv[1], "<quickstart>", "exec"), {"__name__": "__main__"})
finally:
    sys.setprofile(None)
print(json.dumps(sorted(calls)))
"""

# The cards promise standalone use. Withhold the checkout and installed
# packages until the example has run, then compare at its own address.
COMPARE = """\
import os, sys
namespace = {"__name__": "__main__"}
exec(compile(sys.argv[1], "<example>", "exec"), namespace)
sys.path.insert(0, os.getcwd())
from pure_relations import MisunderstandingDiagnosticEngine as Diagnostic
name = sys.argv[2]
answer = namespace.get("witness")
record = Diagnostic.audit_misunderstanding(name)
if not record["all_checks_passed"] or not isinstance(answer, dict) or not answer:
    raise ValueError(name + " missing example or diagnostic result")
for field, value in answer.items():
    expected = record["live_witness"][field]
    if type(value) is not type(expected) or value != expected:
        raise ValueError(f"{name} {field} gave {value!r}, expected {expected!r}")
print("matched", name)
"""


def card_ids(text):
    sys.path.insert(0, ROOT)
    from pure_relations import MisunderstandingDiagnosticEngine as Diagnostic
    headings = list(CARD.finditer(text))
    ids = [h[2] for h in headings]
    if sorted(ids) != sorted(Diagnostic.list_ids()):
        raise ValueError(f"missing, unexpected or repeated diagnostic: {ids}")
    blocks = []
    for i,h in enumerate(headings):
        end = headings[i+1].start() if i+1 < len(headings) else len(text)
        own = PY_BLOCK_RE.findall(text[h.end():end])
        if int(h[1]) != int(h[2][1:]) or len(own) != 1:
            raise ValueError(f"expected one example under {h[2]}")
        blocks.extend(own)
    if blocks != PY_BLOCK_RE.findall(text):
        raise ValueError("example outside its diagnostic")
    return ids


def _strip_code_and_math(md: str) -> str:
    s = re.sub(r"```.*?```", "", md, flags=re.DOTALL)
    s = re.sub(r"`[^`]*`", "", s)
    s = re.sub(r"\$\$.*?\$\$", "", s, flags=re.DOTALL)
    s = re.sub(r"\$[^$\n]*\$", "", s)
    return s


def main() -> int:
    md_files = sorted(f for f in os.listdir(PACK_DIR) if f.endswith(".md"))
    if not {QUICKSTART, CARDS}.issubset(md_files):
        print("[FAIL] Missing quickstart or diagnostic guide")
        return 1
    total_blocks = 0
    for fname in md_files:
        path = os.path.join(PACK_DIR, fname)
        with open(path, encoding="utf-8") as fh:
            text = fh.read()

        # 1. Zero prose exclamation marks
        prose = _strip_code_and_math(text)
        if EXCL_PROSE_RE.search(prose):
            print(f"[FAIL] Prose exclamation mark found in {fname}")
            return 1

        # 2. Execute every Python block live BOTH with assertions (-B) and optimized (-B -O)
        blocks = PY_BLOCK_RE.findall(text)
        if fname == CARDS:
            try:
                ids = card_ids(text)
            except ValueError as exc:
                print(f"[FAIL] {exc}")
                return 1
        quickstart_calls = {"-B": set(), "-B -O": set()}
        for idx, code in enumerate(blocks, 1):
            total_blocks += 1
            env = dict(os.environ)
            env["PYTHONPATH"] = ROOT + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
            for flags in (["-B"], ["-B", "-O"]):
                command = ["-c", TRACE_EXAMPLE, code] if fname == QUICKSTART else ["-c", code]
                if fname == CARDS:
                    command = ["-I", "-S", "-c", COMPARE, code, ids[idx-1]]
                proc = subprocess.run(
                    [sys.executable, *flags, *command],
                    cwd=ROOT,
                    env=env,
                    capture_output=True,
                    text=True,
                    timeout=15,
                )
                if proc.returncode != 0:
                    print(f"[FAIL] {fname} snippet #{idx} failed under {' '.join(flags)} (rc={proc.returncode}):")
                    print(proc.stderr or proc.stdout)
                    return 1
                if fname == CARDS and proc.stdout.splitlines()[-1:] != ["matched " + ids[idx-1]]:
                    print(f"[FAIL] No comparison returned for {ids[idx-1]}")
                    return 1
                if fname == QUICKSTART:
                    quickstart_calls[" ".join(flags)].update(json.loads(proc.stdout.splitlines()[-1]))
        if fname == QUICKSTART:
            for mode, calls in quickstart_calls.items():
                missing = QUICKSTART_CALLS - calls
                if missing:
                    print(f"[FAIL] {fname} under {mode} never called {', '.join(sorted(missing))}")
                    return 1
        print(f"[PASS] {fname}: {len(blocks)} live (-B & -B -O) Python snippet(s) + prose hygiene clean")

    # Approach from what a recipient actually has. Removing a module and
    # replacing it with an extra row elsewhere must not repair the count.
    root = Path(ROOT)
    required = {path.relative_to(root).as_posix(): path
                for pattern in ("pure_relations/*.py", "verification/*.py",
                                "shipping_pack/*.py", "shipping_pack/*.md")
                for path in root.glob(pattern)}
    required["pyproject.toml"] = root / "pyproject.toml"
    release_paths = {}
    leaked_paths = 0
    user_prefix = "/" "Users/"
    with open(MANIFEST, encoding="utf-8") as mf:
        next(mf, None)
        for row in mf:
            if user_prefix in row or "~/" in row:
                leaked_paths += 1
            fields = row.rstrip("\n").split("\t")
            if len(fields) != 9 or not fields[-1] or fields[0] != "L8_AXIOMS_Current_Release":
                print("[FAIL] Unexpected inventory row or missing file path")
                return 1
            path = fields[-1]
            if path in release_paths:
                print(f"[FAIL] Duplicate L8 inventory path: {path}")
                return 1
            release_paths[path] = fields[1:3]
    if leaked_paths != 0:
        print(f"[FAIL] CENSUS_MANIFEST.tsv contains {leaked_paths} local home-path row(s)")
        return 1
    for name, path in required.items():
        data = path.read_bytes()
        if release_paths.get(name) != [hashlib.sha256(data).hexdigest()[:16], str(len(data))]:
            print(f"[FAIL] No matching inventory entry for {name}")
            return 1
    print(f"[PASS] Matched {len(required)} package, example and verification files")
    print(f"SHIPPING PACK VERIFIED: {len(md_files)} docs, {total_blocks} live -O snippets passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
