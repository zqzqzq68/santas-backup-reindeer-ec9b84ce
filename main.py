"""Santa's Backup Reindeer: The One-Line Naming Contest entry.

Writes the single naming line to /output/entry.txt, as the harness expects.
The joke, in one breath: Rudolph owns the spotlight with his famous glowing
nose, so his understudy cannot compete on brightness. Dimothy (dim + Timothy)
is the second-string reindeer whose modest night-light glow is still just
enough to get Santa to the driveway when the star's nose goes out.
"""

import os

LINE = (
    "Santa's backup reindeer is Dimothy: when Rudolph's nose goes out, "
    "his night-light glow finds the driveway."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
