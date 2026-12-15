"""Entry for make.fun bounty: The Fridge Texts at 3AM.

Writes the entry text to /output/entry.txt (UTF-8, 1-160 characters).
ENTRY_OUT overrides the path for local testing only.
"""

import os

ENTRY = (
    "it's 3am. fourth visit. the cheese hasn't changed, "
    "and neither has the answer you're hoping to find in here."
)


def main() -> None:
    # Guard the bounty limit locally so a future edit cannot silently
    # push the text past 160 characters and fail grading.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
