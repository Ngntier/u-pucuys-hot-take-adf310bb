"""Hot Take entry: one unhedged sentence on AI coding agents.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, no network, deterministic.
"""

import os

# The line: names one concrete practice (rubber-stamping an agent's diff
# without reading it), states it as a single unhedged sentence, and lands
# the claim in plain words a colleague would repeat.
ENTRY = (
    "Rubber-stamping an agent's diff you never read is not code review, "
    "it is just scheduling the incident."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-199 characters.
    # Fail loudly here rather than shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-199")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
