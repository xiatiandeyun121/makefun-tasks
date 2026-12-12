#!/usr/bin/env python3
"""make.fun entry: Restart Required to Update: The Honest One-Line Popup.

Writes exactly one line (<= 199 characters) of plain UTF-8 text to
/output/entry.txt: a brutally honest 'Restart Required to Install Updates'
popup that interrupts someone mid-work.

Judging: wit 40%, comedic timing 30%, painful realism 30%.
The line names the exact loss: 40 unsaved tabs, the article meant to be
read, the form half-filled, and the tab opened in 2023. The joke lands on
the last words, [Cry later].

No network, no input files, no third-party packages, no randomness:
running it twice produces byte-identical output, as the grader requires.
"""

import os
import stat

# The formal entry line, version A (170 characters, one line, no trailing newline).
# Verified locally: 170 chars, 172 bytes, 1 line, no trailing newline.
# Why 40 tabs and the 2023 tab: both are specific enough to hurt, and both
# are losses a reader can picture in one second. The article and the
# half-filled form are the second and third losses, and the 2023 tab is
# the one nobody ever closes on purpose. The em dash sets up the list,
# the period after 2023 stops the warning, and the two bracketed buttons
# close the popup like a real dialog would.
ENTRY = (
    "Update ready! Restart now to lose all 40 unsaved tabs \u2014 the "
    "article you meant to read, the form you half-filled, and the tab "
    "you opened in 2023. [Restart now] [Cry later]"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY

    # The sandbox provides /output; OUTPUT_DIR only lets us test locally.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # The grader reads outputs as another user: files must be 0644.
    os.chmod(path, 0o644)
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644


if __name__ == "__main__":
    main()
