"""ข้อ 23 — r³ = 4/(−32) = −1/8, so r = −1/2 and the third term is −32/r³ = 256.

The answer is the third term. ``check`` tries ratios p/q and walks the terms."""

from fractions import Fraction

PARAMS = {'t6': -32, 't9': 4}
ANSWER = 256
VARIANTS = [{'t9': -4}, {'t6': 81, 't9': 3}, {'t6': 2, 't9': 16}]


def solve(t6=-32, t9=4):
    r3 = Fraction(t9, t6)
    v = t6 / r3
    return int(v) if v.denominator == 1 else float(v)


def check(t6=-32, t9=4):
    for q in range(1, 20):
        for p in range(-20, 21):
            if p == 0:
                continue
            r = Fraction(p, q)
            if t6 * r ** 3 == t9:
                t3 = Fraction(t6)
                for _ in range(3):
                    t3 /= r
                return int(t3) if t3.denominator == 1 else float(t3)
    return None
