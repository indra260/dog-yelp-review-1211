"""Write a dog's one-line Yelp review of its owner to /output/entry.txt.

One deterministic line, standard library only. The dog catches the owner
breaking his own house rule — crisps over the sink at 2 a.m. — and sells
its silence for exactly one crisp. Four stars; the withheld fifth is
hush money, so the rating itself is the punchline and the joke lands in
the first clause instead of waiting for a final twist.
"""

import os

LINE = (
    "\u2605\u2605\u2605\u2605\u2606 'We don't beg,' he said, eating crisps "
    "over the sink at 2 a.m. My silence cost one crisp. Four stars; "
    "the fifth is hush money."
)


EXPECTED_CHARS = 132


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
