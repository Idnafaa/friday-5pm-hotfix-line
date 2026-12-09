"""Friday 5 PM hotfix: write the one commit line to entry.txt.

The line names what broke (the checkout crash) and that it is
patched, then lets the late-Friday hour carry the joke: pray,
log off, hope nobody notices before Monday.
"""

import os
from pathlib import Path

# Gate for this bounty: /output/entry.txt, UTF-8, 1 to 100 chars.
LINE = (
    "fix: patch the checkout crash, pray to the deploy gods, "
    "log off before anyone notices"
)
MAX_CHARS = 100


def output_dir() -> Path:
    """Resolve where the grader expects the entry file."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    # Self-check against the gate before writing anything.
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE, "a commit subject is exactly one line"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is the line, byte for byte.
    (target / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
