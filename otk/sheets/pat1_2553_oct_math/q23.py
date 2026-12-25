"""ข้อ 23 — ก: x + 75 + (x + 25) = 240 gives x = 70: right. ข: x₅ equals the mean, so the squares add to the same: b²/a² = 5/4, right.

``low`` is the 70 and ``ratio2`` is (b/a)². The answer is (ก, ข). ``check`` tries marks and a sample."""
from fractions import Fraction

PARAMS = {'low': 70, 'ratio2': Fraction(5, 4)}
ANSWER = (True, True)
VARIANTS = [{'low': 65}, {'ratio2': Fraction(4, 5)}, {'low': 75, 'ratio2': Fraction(25, 16)}]


def solve(low, ratio2):
    return 2 * low == 3 * 80 - 75 - 25, ratio2 == Fraction(5, 4)


def check(low, ratio2):
    lows = [a for a in range(0, 76) if a + 25 >= 75 and a + 75 + a + 25 == 240]

    def var(v):
        m = Fraction(sum(v), len(v))
        return sum((x - m) ** 2 for x in v) / len(v)
    four = [1, 2, 3, 6]
    return lows == [low], var(four) / var(four + [3]) == ratio2
