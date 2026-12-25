"""Q110: which arrangement is like Mendel's second law? Two red and two blue pens put into two
boxes so that each box holds both colours (ข). The pair of each colour separates, and each box
gets one from each pair. ก has only one pair, which is the first law.

ง asks only for two pens a box, which allows two reds together, so the pairs may not separate."""

from otk.sets._support.mendel_diagrams import PEN_BOXES

BOXES = {"law 2": "one_of_each",
         "law 1 only": "single_pair",
         "pairs did not part": "pairs_together",
         "unequal shares": "uneven"}
# boxes: (colours in all, equal numbers in both boxes?, same colours in both boxes?)
FACTS = {name: (len({*one, *two}), len(one) == len(two), set(one) == set(two)) for name, (one, two) in PEN_BOXES.items()}


def solve(case="law 2", parts=("one_of_each", "single_pair", "pairs_together", "uneven")):
    return "ABCD"[parts.index(BOXES[case])]


def check(case="law 2", parts=("one_of_each", "single_pair", "pairs_together", "uneven")):
    wanted = {"law 2": lambda f: f == (2, True, True),
              "law 1 only": lambda f: f == (1, True, True),
              "pairs did not part": lambda f: not f[2],
              "unequal shares": lambda f: not f[1]}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "law 2", "parts": ("one_of_each", "single_pair", "pairs_together", "uneven")}
VARIANTS = [{"case": c, "parts": ("pairs_together", "one_of_each", "uneven", "single_pair")}
            for c in BOXES if c != "law 2"]
ANSWER = solve(**PARAMS)
