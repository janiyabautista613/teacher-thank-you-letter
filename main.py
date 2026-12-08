"""Write one short, sincere thank-you letter to a teacher.

Reads nothing from the environment; the letter is written below and
emitted to $MAKEFUN_OUTPUT_DIR/entry.txt (default ./output).
"""

import os

LETTER = (
    "Dear Mrs. Reyes,\n"
    "\n"
    "Thank you for staying late to walk me through "
    "fractions until they finally clicked. You never made me feel slow for "
    "asking twice — you just found another way to explain "
    "it, with a smile.\n"
    "\n"
    "I still borrow that patience whenever something feels hard. Thank you "
    "for believing in me before I believed in myself. May your classroom "
    "stay as kind as you made it.\n"
    "\n"
    "Gratefully,\n"
    "Mara\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
