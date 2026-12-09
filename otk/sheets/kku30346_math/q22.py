"""ข้อ 22 — 2a + d = 4 and 2a + 5d = 28 give d = 6, a = −1 (and 2a + 9d = 52 agrees): the sixth term is 29.

The answer is the sixth term. ``check`` searches a and d in halves."""

from fractions import Fraction

PARAMS = {'sums': (4, 28, 52)}
ANSWER = 29
VARIANTS = [{'sums': (2, 10, 18)}, {'sums': (0, 8, 16)}, {'sums': (10, 30, 50)}]


def solve(sums=(4, 28, 52)):
    d = Fraction(sums[1] - sums[0], 4)
    a = (sums[0] - d) / 2
    v = a + 5 * d
    return int(v) if v.denominator == 1 else float(v)


def check(sums=(4, 28, 52)):
    for i in range(-200, 201):
        for j in range(-200, 201):
            a, d = Fraction(i, 2), Fraction(j, 2)
            t = [a + k * d for k in range(6)]
            if (t[0] + t[1], t[2] + t[3], t[4] + t[5]) == sums:
                v = t[5]
                return int(v) if v.denominator == 1 else float(v)
    return None
