"""ข้อ 1.17 — (35w + 50m)/(w + m) = 40 gives 5w = 10m: women : men = 2 : 1.

The answer is (women, men). ``check`` tries small staffs."""

from fractions import Fraction

PARAMS = {'avg': 40, 'w': 35, 'm': 50}
ANSWER = (2, 1)
VARIANTS = [{'avg': 45}, {'w': 30}, {'m': 60, 'avg': 42}]


def solve(avg=40, w=35, m=50):
    q = Fraction(m - avg, avg - w)
    return (q.numerator, q.denominator)


def check(avg=40, w=35, m=50):
    import math
    for s in range(2, 500):
        for a in range(1, s):
            b = s - a
            if math.gcd(a, b) == 1 and Fraction(w * a + m * b, s) == avg:
                return (a, b)
    return None
