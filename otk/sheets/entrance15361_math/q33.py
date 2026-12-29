"""ข้อ 33 — 55 is one deviation above 50, so s = 5; the combined mean gives 60 for the other room, whose s is 6; both coefficients are 0.1.

``check`` builds two rooms with those means and spreads and measures them."""
from fractions import Fraction as F

PARAMS = {'mean': 54, 'na': 30, 'nb': 20, 'ma': 50, 'xa': 55, 'xb': 66}
ANSWER = 'ก'
VARIANTS = [{'xb': 63}, {'xa': 54}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(mean=54, na=30, nb=20, ma=50, xa=55, xb=66):
    mb = F(mean * (na + nb) - na * ma, nb)
    return _label((xa - ma) ** 2 == 25, F(xa - ma, ma) > (xb - mb) / mb)


def check(mean=54, na=30, nb=20, ma=50, xa=55, xb=66):
    a = [xa] * (na // 2) + [2 * ma - xa] * (na // 2)
    mb = next(m for m in range(1, 200) if sum(a) + nb * m == mean * (na + nb))
    b = [xb] * (nb // 2) + [2 * mb - xb] * (nb // 2)

    def var(d):
        return F(sum(v * v for v in d), len(d)) - F(sum(d), len(d)) ** 2
    return _label(var(a) == 25, var(a) / ma ** 2 > var(b) / mb ** 2)
