"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt.
The line is meant to be read by a complete stranger and make them smile:
a small, specific compliment about the energy they carry into the street.
"""

import os

LINE = (
    "You walk like someone whose coffee just kicked in and whose playlist "
    "just hit the perfect song — and honestly, the whole street looks "
    "better for it."
)


def main():
    if not 1 <= len(LINE) <= 280:
        raise ValueError(
            f"entry must be 1-280 characters, got {len(LINE)}"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
