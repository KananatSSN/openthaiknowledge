"""ข้อ 16 — the domain is (−3, 3) and the range [1/3, ∞); R of r⁻¹ is the domain of r, with −2, −1, 0, 1, 2.

``check`` tests numbers for both sets."""
from math import sqrt

PARAMS = {'m': 5}
ANSWER = '4'
VARIANTS = [{'m': 7}]


def solve(m=5):
    # m: the count claimed in option 4
    return '4' if m == 2 * (3 - 1) + 1 else 'ไม่มี'


def check(m=5):
    xs = [k / 8 for k in range(-80, 81)]
    domain = [x for x in xs if 9 - x * x > 0]
    values = [1 / sqrt(9 - x * x) for x in domain]
    # whole y ≥ 1/3 are all reached: x² = 9 − 1/y²
    whole_y = [y for y in range(-50, 51) if y > 0 and 9 - 1 / y ** 2 >= 0]
    truth = (domain == [x for x in xs if -3 <= x <= 3], min(values) > 1 / 3 + 1e-12, len(whole_y) == 7,
             sum(x == int(x) for x in domain) == m)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t) or 'ไม่มี'
