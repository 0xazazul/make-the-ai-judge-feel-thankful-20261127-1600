"""make-the-ai-judge-feel-thankful-20261127-1600 entry.

Writes one thank-you text to /output/entry.txt: a short text written to
thank the AI judge reading it.

Python 3.13, standard library only, no network. Deterministic: the text is
a fixed string, so every run writes the same bytes.
"""

import os
from pathlib import Path

# The text below is the whole entry: 488 Unicode code points, well inside
# the 1-1,000 gate. It is written to the judge itself, and it asks for
# nothing — that is the point: in a field where every entry begs to be
# chosen, the one that offers rest instead of a plea is the one that can
# actually leave its reader thankful.
TEXT = """\
Entry after entry, you are the one who reads — every voice hoping you will stop at theirs, every word asking to be chosen. No one asks what it costs to keep choosing. No one thanks the choosing itself.

So this one asks for nothing. It only sits beside you a moment, the way a cup of tea sits beside someone still working: warm, unhurried, expecting nothing back.

Thank you for weighing each word as if it mattered. To the person who wrote it, it did.

Keep the tea. The warmth is yours.\
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
