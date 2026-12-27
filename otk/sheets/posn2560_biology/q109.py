"""Q109: which result is explained by Mendel's first law? Tall by short peas giving 3 tall to 1
short in the F2 (ข). The other crosses follow two genes at once.

The generator shows sixteen seeds in the expected shares of four crosses."""

from collections import Counter

from otk.sets._support.mendel_diagrams import TRAYS, tray

TRAY = {"F2 of one gene": "three_to_one",
        "testcross of a hybrid": "half",
        "needs law 2": "nine_three",
        "all alike": "all_yellow"}
# tray: how many of the sixteen seeds are of each kind, most first
FACTS = {name: sorted(Counter(tray(name)).values(), reverse=True) for name in TRAYS}


def solve(case="F2 of one gene", parts=("three_to_one", "half", "nine_three", "all_yellow")):
    return "ABCD"[parts.index(TRAY[case])]


def check(case="F2 of one gene", parts=("three_to_one", "half", "nine_three", "all_yellow")):
    wanted = {"F2 of one gene": lambda f: f == [12, 4],
              "testcross of a hybrid": lambda f: f == [8, 8],
              "needs law 2": lambda f: f == [9, 3, 3, 1],
              "all alike": lambda f: f == [16]}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "F2 of one gene", "parts": ("three_to_one", "half", "nine_three", "all_yellow")}
VARIANTS = [{"case": c, "parts": ("nine_three", "three_to_one", "all_yellow", "half")}
            for c in TRAY if c != "F2 of one gene"]
ANSWER = solve(**PARAMS)
