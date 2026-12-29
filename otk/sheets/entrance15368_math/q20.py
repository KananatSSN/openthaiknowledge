"""ข้อ 20 — the step is 7.5, so a = 555; the ratio is −2, so b = −160.

``check`` writes the terms out."""
from fractions import Fraction as F

PARAMS = {'third': 20, 'n': 12}
ANSWER = 395
VARIANTS = [{'third': 45}, {'n': 8}]


def solve(third=20, n=12):
    d = F(third - 5, 2)
    r = -round((third / 5) ** 0.5)
    return F(n, 2) * (10 + (n - 1) * d) + 5 * r ** 5


def check(third=20, n=12):
    x = F(5 + third, 2)
    y = next(y for y in range(-1, -200, -1) if y * y == 5 * third)
    terms = [F(5), x]
    while len(terms) < n:
        terms.append(2 * terms[-1] - terms[-2])
    geo = [F(5), F(y)]
    while len(geo) < 6:
        geo.append(geo[-1] ** 2 / geo[-2])
    return sum(terms) + geo[-1]
