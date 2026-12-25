"""ข้อ 5 — |x − a| − |x − b| is the difference of the distances to a and b; it equals b − a exactly when x is at b or beyond: [b, ∞).

The stem keeps a < b general; the solver takes a = 2, b = 5. The right side is k(b − a), k = 1 as printed. The answer is the
two ends of the solution set, None for no end. ``check`` tests a grid."""
from fractions import Fraction

PARAMS = {'a': 2, 'b': 5, 'k': 1}
ANSWER = (5, None)
VARIANTS = [{'a': 1, 'b': 8}, {'k': -1}, {'k': 0}]


def solve(a, b, k):
    if k == 1:
        return b, None
    if k == -1:
        return None, a
    x = Fraction(a + b + k * (b - a), 2)
    return x, x


def check(a, b, k):
    xs = [Fraction(j, 4) for j in range(-200, 201)]
    good = [x for x in xs if abs(x - a) - abs(x - b) == k * (b - a)]
    assert len(good) == 4 * (good[-1] - good[0]) + 1
    return (None if good[0] == xs[0] else good[0]), (None if good[-1] == xs[-1] else good[-1])
