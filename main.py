"""Write a dog's one-line Yelp review of its owner to /output/entry.txt.

One deterministic line, standard library only: the dog audits the owner
by smell — eight hours away, a stranger's spaniel on his clothes, 'work'
as the alibi — and settles the case for a toast crust. Four stars:
betrayal noted, forgiveness total, verdict in the last two words.
"""

import os

LINE = (
    "\u2605\u2605\u2605\u2605\u2606 He leaves for 8 hours, comes home "
    "smelling of a stranger's spaniel, calls it 'work' \u2014 then shares "
    "his toast crust like that settles it. It does."
)


def main() -> None:
    # Gate: one UTF-8 line of 1 to 199 characters, not only whitespace.
    assert 1 <= len(LINE) <= 199
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
