"""ข้อ 1 — −1, −1/3, 110/7, 221/180 and 13. The answer is the option number.

``check`` checks each root in its equation; o is the order of the printed options."""
from fractions import Fraction

PARAMS = {'o': (0, 1, 2, 3, 4)}
ANSWER = 3
VARIANTS = [{'o': (0, 1, 4, 3, 2)}]


def solve(o=(0, 1, 2, 3, 4)):
    roots = (Fraction(2 - 7, 5), Fraction(1 - 2, 3), Fraction(110, 7), Fraction(17, 2) / (6 + Fraction(12, 13)), Fraction(13))
    return o.index(max(range(5), key=lambda k: roots[k])) + 1


def check(o=(0, 1, 2, 3, 4)):
    gaps = (lambda x: 7 - (2 - 5 * x), lambda t: 3 * t + 2 - 1, lambda k: 0.7 * k - 4 - 7, lambda a: 6 * a + 12 / 13 * a - 8.5, lambda h: (h - 5) / 2 - 4)
    def root(f):
        low, high = -100.0, 100.0
        for _ in range(100):
            mid = (low + high) / 2
            low, high = (mid, high) if f(mid) < 0 else (low, mid)
        return low
    values = [root(gaps[i]) for i in o]
    return values.index(max(values)) + 1

