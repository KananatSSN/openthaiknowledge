"""ข้อ 35 — triangles: ∫|x − 1| = (4² + 2²)/2 = 10 and ∫|x + 2| = (1² + 5²)/2 = 13; total 23.

f(x) = |x − a| + |x − b| on [lo, hi]. ``check`` adds trapezia with corners at the breaks."""
from fractions import Fraction

PARAMS = {'a': 1, 'b': -2, 'lo': -3, 'hi': 3}
ANSWER = 23
VARIANTS = [{'hi': 5}, {'a': 2, 'b': 0}, {'a': -1, 'lo': -4, 'hi': 1}]


def solve(a, b, lo, hi):
    return sum(Fraction((t - lo) ** 2 + (hi - t) ** 2, 2) for t in (a, b))


def check(a, b, lo, hi):
    f = lambda x: abs(x - a) + abs(x - b)
    xs = [Fraction(k, 2) for k in range(2 * lo, 2 * hi + 1)]
    return sum((q - p) * (f(p) + f(q)) / 2 for p, q in zip(xs, xs[1:]))
