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

# Verify before declaring done — the entry's own rule, applied to itself:
# the output must be exactly one sentence inside the competition's 1-200
# character gate. Fail loudly instead of writing a drifted line.
assert SENTENCE.count(".") == 1, "entry must be exactly one sentence"
assert 1 <= len(SENTENCE) <= 200, f"entry is {len(SENTENCE)} chars, outside 1-200"
(OUT_DIR / "entry.txt").write_text(SENTENCE, encoding="utf-8")
print(f"{SENTENCE} ({len(SENTENCE)} chars)")
