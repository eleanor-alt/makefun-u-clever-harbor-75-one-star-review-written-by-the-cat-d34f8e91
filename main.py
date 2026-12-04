"""One-Star Review, Written by the Cat.

Writes the cat's one-star review of its owner's work-from-home setup
to /output/entry.txt (the gate: UTF-8 text, 1-130 characters).
"""

import os

REVIEW = (
    "One star. He took my sunny chair, calls it a standing desk, "
    "and ignores me for six hours of video calls. I pay rent in purrs."
)


def main() -> None:
    # Gate check: the review must be 1-130 characters of UTF-8 text.
    assert 1 <= len(REVIEW) <= 130 and REVIEW.strip(), "review fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
