"""ข้อ 14 — The five turns add up to 180°.

``check`` takes several figures; n is the number of corners 5."""
from fractions import Fraction

PARAMS = {'n': 5}
ANSWER = 720
VARIANTS = [{'n': 4}]


def solve(n=5):
    return 180 * n - 180


def check(n=5):
    out = set()
    for k in range(1, 6):
        weights = [k + (3 * i) % 5 for i in range(n)]
        turns = [Fraction(180 * w, sum(weights)) for w in weights]
        way, total = Fraction(0), Fraction(0)
        for t in turns:
            way -= t
            total += 180 - t
        assert way == -180                       # the last part runs back parallel to the first
        out.add(total)
    return out.pop() if len(out) == 1 else None

