"""makefun-monday-commit: write one original Monday-morning commit
message to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, no network, fully deterministic: the same line every run.
"""

import os

MESSAGE = (
    "fix: Monday again - the weekend ended, the bug came back, "
    "and so did I. Coffee first, then we discuss Friday's "
    "'temporary' hack"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
