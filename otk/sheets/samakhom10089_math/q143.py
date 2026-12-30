"""ข้อ 143 — With Nid at an end 2 · 4 · 5! = 960, elsewhere 5 · 4 · 3 · 4! = 1440: 2400/5040 = 10/21.

``check`` lists the seatings; n is the number of people."""
from itertools import permutations

PARAMS = {'n': 7}
ANSWER = 10 / 21
VARIANTS = [{'n': 6}]


def solve(n=7):
    # seats for the other two: at an end n − 2 seats are free of Nid, elsewhere n − 3
    good = 2 * (n - 2) * (n - 3) + (n - 2) * (n - 3) * (n - 4)
    return good / (n * (n - 1) * (n - 2))


def check(n=7):
    rows = list(permutations(range(n)))
    # 0 is Nid, 1 and 2 are Mai and Aew
    return sum(abs(r.index(0) - r.index(1)) > 1 and abs(r.index(0) - r.index(2)) > 1 for r in rows) / len(rows)
