"""A friendly one-line joke about a houseplant and its owner.

The sealed gate wants /output/entry.txt as UTF-8 text of 1 to 200
characters. Judging runs in order: really a funny one-liner on theme, then how hard and fast the laugh lands, light and kind.

Each runner-up below carries its scores in that order; the winner was
picked against the same list and is the only text emitted.
"""

import os

SHORTLIST = [
    ('I bought a book on procrastination and will start it tomorrow, which feels like excellent progress already.', 4, 4, 5),
    ('My wallet is like an onion: opening it makes me cry, but at least the soup is paid for.', 3, 3, 5),
    ('I told my suitcase there would be no holiday this year, so now I am dealing with emotional baggage.', 3, 4, 5),
]

TEXT = 'My houseplant and I have an understanding: I forget to water it for a week, and it calls the brown leaves autumn and carries on.'


def emit():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    target = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
                          "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    emit()
