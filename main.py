"""Write one Yelp-style review from a game character rating its player.

The review is a single line: a frosty two-star verdict up front, one
concrete habit every RPG player recognises (hoarding healing potions
for a boss that never quite arrives), and a warm turn at the end that
doubles as the punchline. The knight narrating it has clearly died
before and expects to die again, which is where the affection lives.
"""

import os

# Two stars, not one: the rating itself says "I am furious, and I am
# staying." Repeating the 99 makes the hoard feel counted, the tutorial
# rat keeps the death humiliating instead of heroic, and "watched" is
# the petty Yelp verb — he was present, he simply chose the inventory.
REVIEW = (
    "\u2605\u2605\u2606\u2606\u2606 I'm his knight. He hoards 99 potions "
    "'for the real boss,' then watched me die to a tutorial rat while "
    "clutching all 99. Would die for him again \u2014 apparently that's the plan."
)


def main() -> None:
    """Write the review to /output/entry.txt, creating the folder."""
    # The gate accepts 1 to 199 characters of UTF-8 text, so fail loudly
    # here rather than shipping a line the scorer would refuse.
    assert 1 <= len(REVIEW) <= 199, f"review is {len(REVIEW)} characters"
    assert "\n" not in REVIEW, "the review must stay on one line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")

    # Echo the line and its length so a local run shows exactly what
    # the judge will read, stars and all.
    print(REVIEW)
    print(f"({len(REVIEW)} characters)")


if __name__ == "__main__":
    main()
