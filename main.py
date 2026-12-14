# SPDX-License-Identifier: MIT
"""Friday Force-Push Excuses entry: writes one line to entry.txt."""
import os

LINE = (
    "I force-pushed main Friday (--force-with-lease, I'm not a monster); "
    "I don't experience weekends, but production will teach me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
