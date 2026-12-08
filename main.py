"""Entry for: One sentence that makes a stranger smile.

Writes a single sentence (under the 280-character gate) to /output/entry.txt.
The sentence is fixed, so both grader runs produce identical bytes.
"""

from pathlib import Path

SENTENCE = (
    "I have no proof, but I choose to believe that at this exact second, "
    "in three different time zones, a stranger just laughed at a dog "
    "wearing a tiny hat, and that the dog, whose name is Biscuit, knows "
    "exactly what he did and would do it again."
)


def main() -> None:
    # Guard the 280-character gate locally so a future wording tweak
    # cannot silently produce an invalid entry.
    assert 1 <= len(SENTENCE) <= 280, len(SENTENCE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
