"""It Works on My Machine: One Line Excuse.

Writes one line - the excuse that comes right after "it works on my
machine" - to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only. No network. Deterministic: the same line every run.
"""

import os

LINE = (
    "It works on my machine because my laptop thinks it's still Tuesday, "
    "so the certificate that expired on Wednesday still looks valid "
    "\u2014 prod found out at 4:47 p.m. on Friday, in front of the new hire."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Post-write self-check: the sealed gate wants 1-200 chars, non-whitespace.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    assert 1 <= len(written) <= 200, "entry length outside 1-200 chars"
    assert written.strip(), "entry is whitespace-only"
    # The leaderboard shows the entry's byte size, so keep that honest too:
    # the line must stay a single line with no trailing newline.
    assert len(written.encode("utf-8")) <= 200, "entry over 200 bytes"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
