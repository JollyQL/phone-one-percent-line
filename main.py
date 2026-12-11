"""Write one joke about a phone dying at 1% to /output/entry.txt.

The judge weighs whether the line is really about that moment, whether
the panic feels lived-in, whether the turn surprises, and whether the
wording stays tight enough to land in one breath.
"""

import os

LINE = (
    "At 1%, my phone uses its last breath to ask if I want battery saver — "
    "a lifeguard offering swimming lessons to a drowning man."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
