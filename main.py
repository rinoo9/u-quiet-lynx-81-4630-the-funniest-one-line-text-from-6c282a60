"""The Funniest One-Line Text From Your Cat at 3 A.M.

Writes the cat's 3 A.M. text as a single line to entry.txt in the
output directory the grader provides.
"""

import os

# The whole entry: one line, the way a cat would actually text it --
# a fake apology, a confession, and a justification that makes it worse.
CAT_TEXT = (
    "sorry, threw up on the good rug. the cheap one was right there, "
    "but this felt like it needed to matter"
)


def main():
    assert "\n" not in CAT_TEXT and len(CAT_TEXT) <= 120
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CAT_TEXT + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
