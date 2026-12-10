"""ข้อ 1.34 — the top is (a − b)(a + 2) and the bottom (a − b)(a + 3), so the quotient is (a + 2)/(a + 3) (option 1).

The answer is the option. ``a``, ``b`` are sample values. ``check`` evaluates every option."""

from fractions import Fraction

PARAMS = {'a': 5, 'b': 2}
ANSWER = 1
VARIANTS = [{'a': 7}, {'b': -3}, {'a': 11, 'b': 4}]


def solve(a=5, b=2):
    v = Fraction(a + 2, a + 3)
    opts = [Fraction(a + 2, a + 3), Fraction(a - 2, a + 3), Fraction(a + 2, a - 3), Fraction(a - 2, a - 3)]
    hit = [i + 1 for i, o in enumerate(opts) if o == v]
    return hit[0] if len(hit) == 1 else tuple(hit)


def check(a=5, b=2):
    v = Fraction(a * a - a * b - 2 * b + 2 * a, a * a + 3 * a - a * b - 3 * b)
    opts = [Fraction(a + 2, a + 3), Fraction(a - 2, a + 3), Fraction(a + 2, a - 3), Fraction(a - 2, a - 3)]
    hit = [i + 1 for i, o in enumerate(opts) if o == v]
    return hit[0] if len(hit) == 1 else tuple(hit)
