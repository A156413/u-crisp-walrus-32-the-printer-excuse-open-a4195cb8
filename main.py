#!/usr/bin/env python3
"""Write one printer excuse line to the output directory."""
import os
from pathlib import Path

ENTRY = (
    "It printed a 90-page manual nobody wanted yesterday, then saw "
    "my two pages due in ten minutes and chose early retirement."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    # Self-verify the gate: UTF-8 text, 1-160 characters, not only whitespace.
    written = target.read_text(encoding="utf-8").strip()
    assert written == ENTRY
    assert 1 <= len(written) <= 160
    print(written)


if __name__ == "__main__":
    main()
