# SPDX-License-Identifier: MIT
"""Write the one-line status update entry for the make.fun bounty."""
import os

ENTRY = (
    "Day three of the five-minute task: I taught a second agent to "
    "reproduce the problem, so now it is a team capability."
)


def main():
    # The gate reads entry.txt from the output directory the scorer provides.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
