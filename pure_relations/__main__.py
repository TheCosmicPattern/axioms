"""Module entrypoint for `python3 -B -m pure_relations`."""
from __future__ import annotations

from .cli import _cli_main

if __name__ == "__main__":
    raise SystemExit(_cli_main())
