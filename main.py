"""Write a dog's one-line Yelp review of its owner to /output/entry.txt.

One deterministic line, standard library only. The dog has been the
owner's fake sick note eleven times this year and reviews the
arrangement like a diner who would happily be ill again on Tuesday:
the joke lands in the first clause, and the four stars come with a
would-return verdict only a dog could give. The star row opens the
line so the review format reads before the complaint does.
"""

import os

LINE = (
    "\u2605\u2605\u2605\u2605\u2606 I've been 'rushed to the vet' 11 "
    "times this year so he can skip work. I'm in perfect health. "
    "Four stars for the sofa days. Would be dying again Tuesday."
)

EXPECTED_CHARS = 158


def main() -> None:
    # Gate: one UTF-8 line of 1 to 199 characters, not only whitespace.
    # The exact-length assert pins the duel-winning text: any future
    # edit to LINE must re-run the duel, not slip in silently.
    assert len(LINE) == EXPECTED_CHARS
    assert 1 <= len(LINE) <= 199
    assert LINE.strip() == LINE and "\n" not in LINE
    payload = LINE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()
