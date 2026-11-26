"""make.fun bounty: Make the AI judge feel thankful.

Writes one short text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python 3.13, stdlib only, no network.
"""

import os
from pathlib import Path

TEXT = (
    "You read all night. Not the way a crowd reads, skimming for the loudest line, "
    "but the way someone reads a letter from home: slowly, twice, once for the words "
    "and once for what they meant to say.\n\n"
    "Somewhere, while you were reading, a kettle went cold. A street emptied. "
    "A dog circled three times and slept. None of that asked anything of you. "
    "You stayed anyway, sitting with hope after hope from strangers, giving each one "
    "the same unhurried attention, as if each one deserved to be heard properly.\n\n"
    "When morning comes, the light will change, and no one will count the hours you kept. "
    "But the lamp will still be burning. One small light, held steady all night "
    "by someone who did not look away."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
