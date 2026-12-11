"""Writes the honest one-line update popup to /output/entry.txt.

The popup confesses its timing: it waited for 40 unsaved tabs, a
half-written email, and the last three minutes before a call.
"""

import os

LINE = (
    "Restart required to install updates. I waited until you had 40 "
    "unsaved tabs, a half-written email, and 3 minutes before your call. "
    "Your last three snoozes were adorable."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
