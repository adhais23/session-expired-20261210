"""Your Session Has Expired: The One-Line Version That Hurts.

The "your session has expired, please log in again" notice, rewritten
as one funny, painful line. This program writes that line to
/output/entry.txt and prints it to stdout.

Standard library only. No network, no input files, no secrets.
"""

import os

LINE = (
    "Your session has expired. "
    "Your unsaved work is now just a rumor."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
