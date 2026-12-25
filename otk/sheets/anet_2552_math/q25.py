"""ข้อ 25 — group 1: (7 − 3.6)/2 = 1.7. Group 2: Q₁ = 3.5 and Q₃ = (a + 8)/2 = 6.9, so a = 5.8, between 5.5 and 6.0.

``second`` is the 3.6. ``check`` tries a in tenths."""
from fractions import Fraction

PARAMS = {'second': Fraction(18, 5)}
ANSWER = Fraction(29, 5)
VARIANTS = [{'second': 3}, {'second': Fraction(16, 5)}, {'second': Fraction(17, 5)}]


def solve(second):
    return 2 * (Fraction(7, 2) + 7 - second) - 8


def check(second):
    def spread(data):
        def at(place):
            k = int(place)
            return data[k - 1] + (place - k) * (data[k] - data[k - 1])
        n = len(data) + 1
        return at(Fraction(3 * n, 4)) - at(Fraction(n, 4))
    H = Fraction(1, 2)
    want = spread([2, second, 9 * H, 11 * H, 6, 7, 8])
    out = [a for a in (Fraction(k, 10) for k in range(54, 81)) if spread([2, 5, Fraction(27, 5), a, 8]) == want]
    return out[0] if len(out) == 1 else None
