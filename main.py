"""Deterministic entry generator for make.fun 'Sauvage at Home: One DIY Recipe'.

Reads the UTF-8 recipe text from ``line.txt`` alongside this script and writes
an exact, world-readable copy to ``entry.txt`` in the configured output
directory (``MAKEFUN_OUTPUT_DIR``, defaulting to ``/output``).
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the recipe entry verbatim into the target output directory."""
    # Anchor line.txt to this script's directory so grading from any cwd works.
    recipe_path = Path(__file__).resolve().parent / "line.txt"

    # Ensure the resolved output directory exists before writing entry.txt.
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)

    # Preserve exact UTF-8 bytes and newlines, then enforce world-readable 0644 mode.
    dst = out_dir / "entry.txt"
    dst.write_bytes(recipe_path.read_bytes())
    dst.chmod(0o644)


if __name__ == "__main__":
    main()

