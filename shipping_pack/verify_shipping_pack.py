#!/usr/bin/env python3
"""verify_shipping_pack.py — Live snippet executor & hygiene verifier for shipping_pack/."""
from __future__ import annotations

import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK_DIR = os.path.join(ROOT, "shipping_pack")
MANIFEST = os.path.join(ROOT, "CENSUS_MANIFEST.tsv")

PY_BLOCK_RE = re.compile(r"```python\n(.*?)```", re.DOTALL)
EXCL_PROSE_RE = re.compile(r"!")


def _strip_code_and_math(md: str) -> str:
    s = re.sub(r"```.*?```", "", md, flags=re.DOTALL)
    s = re.sub(r"`[^`]*`", "", s)
    s = re.sub(r"\$\$.*?\$\$", "", s, flags=re.DOTALL)
    s = re.sub(r"\$[^$\n]*\$", "", s)
    return s


def main() -> int:
    md_files = sorted(f for f in os.listdir(PACK_DIR) if f.endswith(".md"))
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
        for idx, code in enumerate(blocks, 1):
            total_blocks += 1
            env = dict(os.environ)
            env["PYTHONPATH"] = ROOT + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
            for flags in (["-B"], ["-B", "-O"]):
                proc = subprocess.run(
                    [sys.executable, *flags, "-c", code],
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
        print(f"[PASS] {fname}: {len(blocks)} live (-B & -B -O) Python snippet(s) + prose hygiene clean")

    # 3. Verify CENSUS_MANIFEST.tsv release inventory has L8 rows and zero local home paths
    l8_rows = 0
    leaked_paths = 0
    user_prefix = "/" "Users/"
    with open(MANIFEST, encoding="utf-8") as mf:
        next(mf, None)
        for row in mf:
            if user_prefix in row or "~/" in row:
                leaked_paths += 1
            if row.startswith("L8_AXIOMS_Current_Release\t"):
                l8_rows += 1
    if leaked_paths != 0:
        print(f"[FAIL] CENSUS_MANIFEST.tsv contains {leaked_paths} local home-path row(s)")
        return 1
    if l8_rows < 65:
        print(f"[FAIL] CENSUS_MANIFEST.tsv L8 release row count unexpectedly low: {l8_rows}")
        return 1
    print(f"[PASS] CENSUS_MANIFEST.tsv clean: L8={l8_rows}, local_path_leaks={leaked_paths}")
    print(f"SHIPPING PACK VERIFIED: {len(md_files)} docs, {total_blocks} live -O snippets passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
