"""ข้อ 1.7 — a * b = ab/(a + b) and then (a * b) * c = abc/(ab + ac + bc) (option 3).

The answer is the option. ``a``, ``b``, ``c`` are sample values. ``check`` evaluates every option there."""

from fractions import Fraction

PARAMS = {'a': 2, 'b': 3, 'c': 5}
ANSWER = 3
VARIANTS = [{'a': 1}, {'c': 7}, {'a': 4, 'b': 6, 'c': 9}]


def solve(a=2, b=3, c=5):
    star = lambda x, y: Fraction(x * y) / (x + y)
    v = star(star(Fraction(a), Fraction(b)), Fraction(c))
    opts = [Fraction(a * b * c, a + b + c), Fraction(a * b * c, 2 * (a + b + c)), Fraction(a * b * c, a * b + a * c + b * c),
            Fraction(a * b * c, a * a * b + b * b * c + c * c * a)]
    hit = [i + 1 for i, o in enumerate(opts) if o == v]
    return hit[0] if len(hit) == 1 else tuple(hit)


def check(a=2, b=3, c=5):
    star = lambda x, y: x * y / (x + y)
    v = star(star(a, b), c)
    opts = [a * b * c / (a + b + c), a * b * c / (2 * a + 2 * b + 2 * c), a * b * c / (a * b + a * c + b * c), a * b * c / (a * a * b + b * b * c + c * c * a)]
    hit = [i + 1 for i, o in enumerate(opts) if abs(o - v) < 1e-12]
    return hit[0] if len(hit) == 1 else tuple(hit)
