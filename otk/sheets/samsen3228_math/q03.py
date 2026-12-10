"""ข้อ 3 — 1/A + 1/B = 1/8 means (A − 8)(B − 8) = 64: A + B is 81, 50 or 36 for A > B, and only 81 is a choice (option 1).

The answer is the option. ``check`` tries every B."""

from fractions import Fraction

PARAMS = {'n': 8, 'opts': (81, 76, 72, 69)}
ANSWER = 1
VARIANTS = [{'opts': (50, 76, 72, 69)}, {'n': 6, 'opts': (49, 76, 72, 69)}, {'n': 10, 'opts': (60, 121, 90, 69)}]


def solve(n=8, opts=(81, 76, 72, 69)):
    sums = set()
    m = n * n
    for d in range(1, m + 1):
        if m % d == 0 and d > m // d:
            sums.add(2 * n + d + m // d)
    hit = [i + 1 for i, o in enumerate(opts) if o in sums]
    return hit[0] if len(hit) == 1 else tuple(hit)


def check(n=8, opts=(81, 76, 72, 69)):
    sums = set()
    for B in range(n + 1, 2 * n + 1):
        r = Fraction(1, n) - Fraction(1, B)
        if r > 0 and r.numerator == 1 and r.denominator > B:
            sums.add(B + r.denominator)
    hit = [i + 1 for i, o in enumerate(opts) if o in sums]
    return hit[0] if len(hit) == 1 else tuple(hit)
