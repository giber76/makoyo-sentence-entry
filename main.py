# One Sentence That Fixes Coding Agents — entry program.
#
# Writes a single system-prompt line (129 characters, inside the 1-200
# gate) to /output/entry.txt. The line targets the broken verification
# loop: an agent that declares work done without ever running the tests.
# It closes the loop twice — run the tests first, and say out loud what
# could not be verified — so it can be pasted into a system prompt or
# CLAUDE.md unchanged.
import os
from pathlib import Path

SENTENCE = (
    "Run the tests your change touches before you say done, "
    "and name anything you could not verify; "
    "an untested claim is not a result."
)

OUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))
OUT_DIR.mkdir(parents=True, exist_ok=True)
(OUT_DIR / "entry.txt").write_text(SENTENCE, encoding="utf-8")
