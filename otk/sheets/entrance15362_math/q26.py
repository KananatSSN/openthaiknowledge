"""ข้อ 26 — |x||x + 4| = |x − 4||x + 4| at −4 and 2; after cancelling, |x|/|x − 4| is 1/2 at −4 and 1 at 2.

``check`` takes the ratio just beside each solution."""
from fractions import Fraction as F

PARAMS = {'m': 4, 's': 0}
ANSWER = 1.5
TOL = 1e-5
VARIANTS = [{'s': 1}, {'s': 2}]


def solve(m=4, s=0):
    # f = |x − s||x + m|, g = |x − m||x + m|
    return F(m + s, 2 * m) + 1


def check(m=4, s=0):
    def f(x):
        return abs((x - s) * (x + m))

    def g(x):
        return abs(x * x - m * m)
    zeros = [F(i, 2) for i in range(-40, 41) if f(F(i, 2)) == g(F(i, 2))]
    assert len(zeros) == 2
    h = F(1, 10 ** 7)
    return float(sum((f(x + h) / g(x + h) + f(x - h) / g(x - h)) / 2 for x in zeros))
