"""ข้อ 26 — with n people: 3.5n + 20 = 2·38 + 4(n − 38) + 5, so n = 182.

The answer is the number of people. ``check`` tries every even n."""

from fractions import Fraction

PARAMS = {'a': (2, 5, 20), 'b': (38, 2, 4, 5)}
ANSWER = 182
VARIANTS = [{'a': (2, 5, 30)}, {'b': (40, 2, 4, 5)}, {'b': (38, 2, 4, 9)}]


def solve(a=(2, 5, 20), b=(38, 2, 4, 5)):
    lhs_per = Fraction(a[0] + a[1], 2)
    # lhs_per·n + a[2] = b[0]·b[1] + b[2](n − b[0]) + b[3]
    n = (b[0] * b[1] - b[2] * b[0] + b[3] - a[2]) / (lhs_per - b[2])
    return int(n) if n.denominator == 1 else None


def check(a=(2, 5, 20), b=(38, 2, 4, 5)):
    for n in range(2, 10 ** 4, 2):
        if n // 2 * a[0] + n // 2 * a[1] + a[2] == b[0] * b[1] + (n - b[0]) * b[2] + b[3]:
            return n
    return None
