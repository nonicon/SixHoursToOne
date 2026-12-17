"""SixHoursToOne: a reusable cold-email subject-line formula.

Writes one fill-in formula and one filled example to the output
directory (OUTPUT_DIR, default /output) as entry.txt.
"""

import os

ENTRY = (
    "Formula: [Name], cut [company]'s [costly task] from "
    "[current number] to [target] by [date]?\n"
    "Example: Maya, cut Acme's invoice chasing from 6 hours "
    "to 1 hour by Friday?"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear the contents only, since the output directory may be mounted.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
