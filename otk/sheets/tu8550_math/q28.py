"""ข้อ 28 — P(−2) = 0 and P(1) = 3 give 2a − b = 2 and a + b = −11, so a = −3, b = −8 and P(−3) = −45.

The answer is P(−3). ``check`` tries integer a and b."""

from fractions import Fraction

PARAMS = {'root': -2, 'at': 1, 'rem': 3, 'x': -3}
ANSWER = -45
VARIANTS = [{'rem': 0}, {'x': 2}, {'root': -1, 'rem': 6}]


def solve(root=-2, at=1, rem=3, x=-3):
    def lin(t):    # P(t) = 2t^3 + a t^2 + b t + 12 = (t^2) a + t b + (2t^3 + 12)
        return t * t, t, 2 * t ** 3 + 12
    p1, q1, r1 = lin(root)
    p2, q2, r2 = lin(at)
    det = Fraction(p1 * q2 - p2 * q1)
    a = ((-r1) * q2 - (rem - r2) * q1) / det
    b = (p1 * (rem - r2) - p2 * (-r1)) / det
    v = 2 * x ** 3 + a * x * x + b * x + 12
    return int(v) if v.denominator == 1 else float(v)


def check(root=-2, at=1, rem=3, x=-3):
    for a in range(-200, 201):
        for b in range(-200, 201):
            P = lambda t: 2 * t ** 3 + a * t * t + b * t + 12
            if P(root) == 0 and P(at) == rem:
                return P(x)
    return None
