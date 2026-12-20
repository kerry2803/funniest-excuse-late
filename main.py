#!/usr/bin/env python3
"""Funniest one-line excuse for being late to work."""
import os

ENTRY = "Rina's cat sat on my laptop, sent my boss 'sorry, he's mine now,' and he replied 'keep him.'"


def main() -> None:
    assert len(ENTRY) <= 160, "entry exceeds brief cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
