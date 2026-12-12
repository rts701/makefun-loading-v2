#!/usr/bin/env python3
"""Write my loading-screen tip for adult life to entry.txt.

The whole entry is one line: a fake-helpful game tutorial tip about
checking your bank balance, where Monday is the loading screen.
This program just saves that line where the harness reads it.
"""

import os
from pathlib import Path

# Save first, look second: no respawn in adult life, just fees
# and a loading screen that returns every week.
TIP = (
    "Tip: Save before checking your bank balance; adult life has no "
    "respawn, only overdraft fees and a loading screen called Monday."
)


def show_tip(folder: Path) -> Path:
    """Write TIP to entry.txt inside folder, mode 0644."""
    # Bounty gate: one line of 1-160 characters, max 25 words.
    assert 1 <= len(TIP) <= 160, "line must be 1-160 characters"
    assert TIP.strip(), "line must not be whitespace only"
    assert "\n" not in TIP and "\r" not in TIP, "line must be a single line"
    assert len(TIP.split()) <= 25, "tip must be at most 25 words"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(TIP, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the fallback so
    # running this by hand still lands the tip where judges look.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    show_tip(out_dir)


if __name__ == "__main__":
    main()
