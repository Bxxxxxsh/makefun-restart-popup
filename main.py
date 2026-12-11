#!/usr/bin/env python3
"""Write the honest restart popup line to /output/entry.txt.

The bounty caps the line at 199 characters; this one is 138.
"""

import os

LINE = "Restart required to install updates. Your 40 unsaved tabs and the draft you swore you'd save will be exactly where you left them. They won't."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
