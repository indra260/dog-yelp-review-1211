"""Write a dog's one-line Yelp review of its owner to /output/entry.txt.

One deterministic line, standard library only. The owner started
locking the bin, which taught the dog exactly where the chicken
bones live; the vault is noted and the guard snores by ten. The
joke lands in the first sentence, the reasoning stays animal
(a lock marks the food; a sleeping guard keeps a schedule), and
the star row opens the line so the review shape reads first.
"""

import os

LINE = (
    "★★★★☆ He started locking the bin, which taught me exactly "
    "where the chicken bones live. Four stars; the vault is noted "
    "and the guard snores by ten."
)


EXPECTED_CHARS = 147


def main() -> None:
    # Gate: one UTF-8 line of 1 to 199 characters, not only whitespace.
    # The exact-length assert pins the duel-winning text: any future
    # edit to LINE must re-run the duel, not slip in silently.
    assert len(LINE) == EXPECTED_CHARS
    assert 1 <= len(LINE) <= 199
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
