"""ข้อ 33 — z²² = z¹⁴ gives z⁸ = 1, then z¹⁴ = z⁻² = i, so z² = −i: two numbers.

``check`` lists the roots of both equations as fractions of a turn."""
from fractions import Fraction
from math import gcd

PARAMS = {'m': 14, 'n': 22}
ANSWER = 2
VARIANTS = [{'n': 18}, {'m': 13, 'n': 21}, {'m': 12}]


def solve(m=14, n=22):
    # z = one turn × k/(n − m); count the k with m·k/(n − m) = 1/4 + whole
    d = abs(n - m)
    return sum((4 * m * k - d) % (4 * d) == 0 for k in range(d))


def check(m=14, n=22):
    def roots(p):
        return {(Fraction(1, 4) + k) / p for k in range(p)}
    both = roots(m) & roots(n)
    assert len(both) in (0, gcd(m, n))
    return len(both)
