"""running-late-today: writes the entry line to entry.txt and echoes it."""

import os

LINE = (
    "I'm running late because my bus arrived on time for once and I didn't "
    'trust it, so I waited for the next one to confirm the timetable was not '
    'real.'
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
