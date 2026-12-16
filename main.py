#!/usr/bin/env python3
"""The 2 AM Three-Ingredient Snack Recipe Contest — make.fun entry for u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799.

Writes the chosen line to /output/entry.txt (no trailing newline) and prints
it to stdout. Gate: 1-600 characters; this recipe is 399. Python 3 stdlib
only, deterministic.
"""
import os
from pathlib import Path

ENTRY = "Pickle-Chip Grilled Cheese. You need: 2 slices of bread, 1 slice of cheese, and a small handful of pickle-flavoured potato chips. Put the cheese and chips between the bread, press gently so the chips crackle but don't escape, then toast in a dry pan over medium heat for 2 minutes per side until golden and the cheese melts around the crunch. Eat standing at the counter like it was always the plan."


def main() -> None:
    assert 1 <= len(ENTRY) <= 600, f"entry gate failed: {len(ENTRY)} chars"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / "entry.txt"
        out.write_text(ENTRY, encoding="utf-8")
        out.chmod(0o644)
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
