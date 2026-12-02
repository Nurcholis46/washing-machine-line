#!/usr/bin/env python3
"""Entry for The Funniest Thing Your Washing Machine Would Say on make.fun.

Writes one line in the washing machine's voice to /output/entry.txt.
The line opens at 1,200 rpm so it could only come from inside the drum,
then turns the machine into a smug interrogator of stains: the punch
is that the owner's "gym" shirt has been lying to both of them since
March. One sentence, no throat-clearing, attitude held to the last word.
"""

import os
import sys

LINE = (
    "At 1,200 rpm I interrogate every stain, and your 'gym' shirt "
    "has been lying to us both since March."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # Gate: UTF-8 text of 1 to 280 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"

    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)

    # Read back and verify an exact match, no trailing newline, and that
    # the collector (another user) can read the file at mode 0644.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "written entry does not match the line"
    assert not written.endswith("\n"), "entry must not end with a newline"
    assert (os.stat(path).st_mode & 0o777) == 0o644, "entry must be 0644"
    return 0


if __name__ == "__main__":
    sys.exit(main())
