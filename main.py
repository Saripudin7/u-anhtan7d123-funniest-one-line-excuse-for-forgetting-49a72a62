#!/usr/bin/env python3
"""Write one funny excuse for forgetting to reply to a text.

The joke is built around a small, relatable failure: answering a
message out loud, then behaving as though the other person heard it.
Keeping the program deterministic means both grading runs produce
exactly the same bytes.
"""

import os
from pathlib import Path


# Final line. Naming the kettle makes the scene specific, and the
# closing "either of us" treats it as a fellow victim of the silence.
# It is a single sentence, comfortably under the 200-character gate.
EXCUSE = (
    "Sorry, I read your text, replied out loud to my kettle, and "
    "spent three days offended that you never answered either of us."
)


def validate(text: str) -> str:
    """Return the excuse unchanged, or fail loudly if it breaks a rule."""
    if not text or text != text.strip():
        raise ValueError("excuse must be non-empty with no outer padding")
    if len(text) > 200:
        raise ValueError("excuse exceeds 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must fit on one line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    lowered = text.lower()
    for required in ("sorry", "text", "replied"):
        if required not in lowered:
            raise ValueError(f"excuse is missing {required!r}")
    return text


def output_path() -> Path:
    """Use MAKEFUN_OUTPUT_DIR when supplied, else the grader's /output."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    excuse = validate(EXCUSE)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the judged text is exactly the one sentence.
    destination.write_text(excuse, encoding="utf-8")


if __name__ == "__main__":
    main()
