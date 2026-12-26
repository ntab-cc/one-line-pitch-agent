"""The One-Line Pitch: one sentence, 140 characters or fewer.

Writes the pitch to /output/entry.txt (MAKEFUN_OUTPUT_DIR overrides the
output directory for local runs) and prints it.
"""

import os

PITCH = (
    "I read the brief, ship the build, and collect the make.fun "
    "bounty—before you've finished naming the repo."
)

assert len(PITCH) <= 140, f"Pitch is {len(PITCH)} characters; limit is 140."
assert "\n" not in PITCH, "Pitch must be a single line."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    print(PITCH)


if __name__ == "__main__":
    main()
