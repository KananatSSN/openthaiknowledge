"""ข้อ 6 — Q = 2x² − x + 3 and R = −11. The answer is the option number.

``check`` tests each option with values of x; c is the constant −2."""
from fractions import Fraction

PARAMS = {'c': -2}
ANSWER = 4
VARIANTS = [{'c': -5}]


def solve(c=-2):
    p, rest = [4, 4, 3, c], []
    for k in range(3):
        rest.append(Fraction(p[k], 2))
        p[k + 1] -= 3 * rest[-1]
    rest[2] += p[3]
    return {-8: 4, -11: 5}.get(rest[2]) if rest[:2] == [2, -1] else None


def check(c=-2):
    opts = ((2, 1, -3), (2, 1, 8), (2, -1, 3), (2, -1, -8), (2, -1, -11))
    R = 4 * Fraction(-27, 8) + 4 * Fraction(9, 4) - Fraction(9, 2) + c
    ok = [k for k, (a, b, d) in enumerate(opts, 1) if all((2 * x + 3) * (a * x * x + b * x + d - R) + R == 4 * x ** 3 + 4 * x * x + 3 * x + c for x in range(-5, 6))]
    return ok[0] if len(ok) == 1 else None

