"""One cold brew concentrate recipe, written for the make.fun bounty."""

import os

RECIPE = (
    "80g coarse coffee + 800g cold water in a jar; stir, steep 16h in "
    "fridge, strain via paper, dilute 1:1. Secret: never squeeze grounds "
    "— pressing forces out bitter fines."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
