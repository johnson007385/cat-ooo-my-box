"""Cat's Out-of-Office entry.

Why this line works:
- Setup is instant and on-subject: an auto-reply, a human on vacation,
  and the suitcase they took with them.
- The feline logic is the joke: to a cat, any box-shaped container is
  legally its property, and the vacation is really a box theft.
- "Emotionally unavailable" twists the usual out-of-office wording
  without a stock cat pun, and the final "both" quietly upgrades the
  human to returnable property too, so the punchline lands last.
"""

import os

ENTRY = (
    "Auto-reply: my human is on vacation and took the suitcase, which is "
    "legally my box. I am emotionally unavailable until both are returned."
)


def main() -> None:
    # Validate against the sealed gate before writing: exactly one line
    # of 1-200 characters, so a stray edit to ENTRY fails loudly here
    # instead of producing a silently invalid submission file.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be blank or whitespace-only"
    assert ENTRY == ENTRY.strip(), "entry must not have edge whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
