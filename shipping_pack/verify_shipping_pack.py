#!/usr/bin/env python3
"""verify_shipping_pack.py — Live snippet executor & hygiene verifier for shipping_pack/."""
from __future__ import annotations

import json
import os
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
QUICKSTART_CALLS = {
    "archimedean_truncation_audit", "smith_normal_form_Z",
    "structural_causal_do_intervention", "scope_enlargement", "defect_size",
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


def _strip_code_and_math(md: str) -> str:
    s = re.sub(r"```.*?```", "", md, flags=re.DOTALL)
    s = re.sub(r"`[^`]*`", "", s)
    s = re.sub(r"\$\$.*?\$\$", "", s, flags=re.DOTALL)
    s = re.sub(r"\$[^$\n]*\$", "", s)
    return s


def main() -> int:
    md_files = sorted(f for f in os.listdir(PACK_DIR) if f.endswith(".md"))
    if QUICKSTART not in md_files:
        print(f"[FAIL] Missing package quickstart: {QUICKSTART}")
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
        quickstart_calls = {"-B": set(), "-B -O": set()}
        for idx, code in enumerate(blocks, 1):
            total_blocks += 1
            env = dict(os.environ)
            env["PYTHONPATH"] = ROOT + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
            for flags in (["-B"], ["-B", "-O"]):
                command = ["-c", TRACE_EXAMPLE, code] if fname == QUICKSTART else ["-c", code]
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
                if fname == QUICKSTART:
                    quickstart_calls[" ".join(flags)].update(json.loads(proc.stdout.splitlines()[-1]))
        if fname == QUICKSTART:
            for mode, calls in quickstart_calls.items():
                missing = QUICKSTART_CALLS - calls
                if missing:
                    print(f"[FAIL] {fname} under {mode} never called {', '.join(sorted(missing))}")
                    return 1
        print(f"[PASS] {fname}: {len(blocks)} live (-B & -B -O) Python snippet(s) + prose hygiene clean")

    # 3. Verify CENSUS_MANIFEST.tsv release inventory has L8 rows and zero local home paths
    release_paths = set()
    leaked_paths = 0
    user_prefix = "/" "Users/"
    with open(MANIFEST, encoding="utf-8") as mf:
        next(mf, None)
        for row in mf:
            if user_prefix in row or "~/" in row:
                leaked_paths += 1
            if row.startswith("L8_AXIOMS_Current_Release\t"):
                fields = row.rstrip("\n").split("\t")
                if len(fields) != 9 or not fields[-1]:
                    print("[FAIL] L8 inventory row is missing its file path or fields")
                    return 1
                path = fields[-1]
                if path in release_paths:
                    print(f"[FAIL] Duplicate L8 inventory path: {path}")
                    return 1
                release_paths.add(path)
    if leaked_paths != 0:
        print(f"[FAIL] CENSUS_MANIFEST.tsv contains {leaked_paths} local home-path row(s)")
        return 1
    if len(release_paths) < 65:
        print(f"[FAIL] Too few distinct L8 inventory paths: {len(release_paths)}")
        return 1
    print(f"[PASS] Inventory format: {len(release_paths)} distinct L8 paths, local_path_leaks={leaked_paths}")
    print(f"SHIPPING PACK VERIFIED: {len(md_files)} docs, {total_blocks} live -O snippets passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
