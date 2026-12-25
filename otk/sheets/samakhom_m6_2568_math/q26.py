"""ข้อ 26 — by Taylor Q(x) = (P(x + 1) + P(x − 1))/2, so the difference is (P(2) − P(−2))/2 = 2^(5050 + 100)/2 = 2⁵¹⁴⁹: 5150 factors.

``m`` is the 100. ``check`` takes the derivatives for small m and then works the number out."""
from fractions import Fraction
from math import factorial

PARAMS = {'m': 100}
ANSWER = 5150
VARIANTS = [{'m': 2}, {'m': 5}, {'m': 30}]


def solve(m):
    return m * (m + 1) // 2 + m


def check(m):
    def direct(n):                                        # Q(1) − Q(−1) from the definition
        poly = [1]
        for k in range(1, n + 1):
            out = [0] * (len(poly) + k)
            for i, c in enumerate(poly):
                out[i] += c * 2 ** k
                out[i + k] += c
            poly = out
        total, order = Fraction(0), 0
        while poly:
            total += Fraction(sum(poly) - sum(c * (-1) ** i for i, c in enumerate(poly)), factorial(order))
            for _ in range(2):
                poly = [i * c for i, c in enumerate(poly)][1:]
            order += 2
        return total

    def short(n):
        up = down = 1
        for k in range(1, n + 1):
            up, down = up * (2 ** k + 2 ** k), down * ((-2) ** k + 2 ** k)
        return (up - down) // 2
    assert all(direct(n) == short(n) for n in range(1, 7))
    value, count, p = short(m), 1, 2
    while value > 1:
        e = 0
        while value % p == 0:
            value, e = value // p, e + 1
        count *= e + 1
        p += 1
    return count
