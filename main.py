#!/usr/bin/env python3
"""One Percent, One Last Line.

Writes the dying phone's single last line to /output/entry.txt
(override the destination with the ENTRY_OUTPUT environment variable,
which is handy for local testing).
"""

import os
from pathlib import Path

# Final line, chosen after two draft batches and pairwise judging
# (see candidates.md). The irony is the joke: the phone's last percent
# is being spent as a flashlight to hunt for the lost charger, so the
# search itself is what kills it. Punch lands on the final word.
LINE = "Stop using my last 1% as a flashlight to find the charger you lost."


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: keep the file as small as the line itself,
    # since smaller text wins the final tie-break.
    output.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
