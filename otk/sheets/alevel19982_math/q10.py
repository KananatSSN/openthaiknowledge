"""ข้อ 10 — The series telescopes to 1 + 1/2 = 3/2.

``check`` extrapolates two long partial sums, hence ``TOL``."""
from fractions import Fraction

PARAMS = {'gap': 2}
ANSWER = Fraction(3, 2)
VARIANTS = [{'gap': 1}, {'gap': 3}, {'gap': 4}]
TOL = 1e-5


def solve(gap=2):
    return sum(Fraction(1, n) for n in range(1, gap + 1))


def check(gap=2):
    def partial(m):
        return sum(1 / n - 1 / (n + gap) for n in range(1, m + 1))
    return 2 * partial(8000) - partial(4000)
