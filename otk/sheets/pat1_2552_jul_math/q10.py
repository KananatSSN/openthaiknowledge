"""ข้อ 10 — r⁻¹ is x = y² with −1 ≤ y ≤ 1, that is y = ±√x on [0, 1]: right. The graphs meet at (0, 0) and (1, 1): right.

``lo`` is the left end −1 and ``count`` the 2. The answer is (ก, ข). ``check`` uses points of the grid of eighths."""
from fractions import Fraction

PARAMS = {'lo': -1, 'count': 2}
ANSWER = (True, True)
VARIANTS = [{'lo': 0}, {'lo': Fraction(1, 2)}, {'count': 3}]


def solve(lo, count):
    # ± needs both signs of x; the common points are 0 (if lo ≤ 0) and 1
    return lo == -1, count == 1 + (lo <= 0)


def check(lo, count):
    X = [Fraction(k, 8) for k in range(-8, 9)]
    r = {(x, x * x) for x in X if x >= lo}
    back = {(y, x) for x, y in r}
    said = {(x * x, x) for x in X}                        # y = ±√x for x = 0, 1/64, …, 1
    return back == said, len(r & back) == count
