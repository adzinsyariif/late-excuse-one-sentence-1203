"""One-sentence late excuse for the make.fun bounty.

Writes the final entry line to (MAKEFUN_OUTPUT_DIR or /output)/entry.txt.
Deterministic, no network, no cwd-relative reads.
"""

import os

ENTRY_TEXT = "Sorry I'm late, a goose stole my shoe at the crosswalk and I had to negotiate its return with half my breakfast sandwich."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
