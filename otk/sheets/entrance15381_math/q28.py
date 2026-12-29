"""ข้อ 28 — g′(x) = 80(2x + a)³, so a³ = −1 and g′(−1) = 80 · (−3)³.

``check`` takes exact differences of f for whole a."""
from fractions import Fraction as F

PARAMS = {'value': -80}
ANSWER = -2160
VARIANTS = [{'value': 640}, {'value': 80}]


def solve(value=-80):
    return 27 * value                           # (2a + a)³ = 27a³


def check(value=-80):
    def second(x, a):
        # second derivative of (2x + a)⁵ from differences at two steps, exact for a quintic
        def f(t):
            return (2 * t + a) ** 5

        def d(h):
            return (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2
        return (4 * d(F(1, 2)) - d(F(1))) / 3
    a = next(a for a in range(-20, 21) if second(F(0), a) == value)
    return second(F(a), a)
