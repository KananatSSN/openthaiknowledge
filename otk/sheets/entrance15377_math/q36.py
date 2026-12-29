"""ข้อ 36 — real income is money over the index: 18,600/0.93 = 20,000, and 20,000 needs 20,000 · 1.03 = 20,600 in ภูเก็ต.

``check`` tries raises a hundred baht at a time."""
from fractions import Fraction as F

PARAMS = {'a': 18600, 'b': 20000, 'cpi_a': 93, 'cpi_b': 103, 'real': 20000, 'more': 600}
ANSWER = 'ก, ข'
VARIANTS = [{'more': 500}, {'real': 17298}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(a=18600, b=20000, cpi_a=93, cpi_b=103, real=20000, more=600):
    income = F(100 * a, cpi_a)
    return _label(income == real, income * cpi_b / 100 - b == more)


def check(a=18600, b=20000, cpi_a=93, cpi_b=103, real=20000, more=600):
    raise_ = next(r for r in range(0, 20000, 100) if (b + r) * cpi_a == a * cpi_b)
    return _label(real * cpi_a == 100 * a, raise_ == more)
