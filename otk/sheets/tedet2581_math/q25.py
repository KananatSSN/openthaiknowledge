"""ข้อ 25 — 2 is reached at x = 1 and 3, so a = 3 (not to miss the 3 at x = 2); b = −6.

``check`` scans the values of a; e is the 5."""
from fractions import Fraction

PARAMS = {'e': 5}
ANSWER = 9
VARIANTS = [{'e': 6}]


def solve(e=5):
    return 3 - (-e * e + 4 * e - 1)


def check(e=5):
    def f(x):
        return -x * x + 4 * x - 1
    out = set()
    for i in range(-100, 10 * e):
        v = [f(Fraction(k, 10)) for k in range(i, 10 * e + 1)]
        if max(v) == 2:
            out.add(Fraction(i, 10) - min(v))
    return out.pop() if len(out) == 1 else None

