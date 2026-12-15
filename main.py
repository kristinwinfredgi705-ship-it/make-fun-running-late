"""Write the one-line late excuse for the make.fun bounty.

Deterministic and offline: the same line is written on every run to
entry.txt inside the output directory (MAKEFUN_OUTPUT_DIR when set,
otherwise /output), creating the directory first if needed.
"""

import os

LINE = (
    "Sorry I'm late — my cat fell asleep on my only clean shirt, "
    "and the hostage negotiation cost me one slice of ham and most of my dignity."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
