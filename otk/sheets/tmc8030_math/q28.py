"""ข้อ 28 — d(1/81 − 1/90) = 1/60 h, so d = 810/60 = 13.5 km = 13500 m.

``check`` solves for the slow speed and tests both delays; late is the 26 minutes."""
from fractions import Fraction

PARAMS = {'late': 26}
ANSWER = 13500
VARIANTS = [{'late': 25}]


def solve(late=26):
    return 1000 * (27 - late) * 810 // 60


def check(late=26):
    found = []
    for half in range(1, 200):
        d = Fraction(half, 2)
        slow = d / (d / 81 + Fraction(late, 60))
        if d / slow - d / 90 == Fraction(27, 60):
            found.append(int(1000 * d))
    assert len(found) == 1
    return found[0]
