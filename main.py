#!/usr/bin/env python3
"""Delete Prod, Say Please — one polite line about a very impolite outcome."""

import os
from pathlib import Path

LINE = (
    "I said 'please' to prod and got 'permission denied,' so I said "
    "'sudo please' — and deleted four years of customers, alphabetically."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "output.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
