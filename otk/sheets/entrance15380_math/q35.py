"""ข้อ 35 — ก 3/18 is below 2/11; ข the mean is 14.85 but the variance also counts the gap between the groups.

The stem says 30 students while the table holds 22 + 18; the table is used.
``check`` builds marks with these means and variances."""
from fractions import Fraction as F

PARAMS = {'men': (22, 18, 9), 'women': (18, 11, 4), 'said': 6.75}
ANSWER = 'ไม่มี'
VARIANTS = [{'men': (22, 18, 16)}, {'women': (18, 18, 4)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(men=(22, 18, 9), women=(18, 11, 4), said=6.75):
    (n, a, v), (m, b, w) = men, women
    mean = F(n * a + m * b, n + m)
    var = F(n * v + m * w, n + m) + F(n * m * (a - b) ** 2, (n + m) ** 2)
    return _label(v * b * b > w * a * a, (mean, var) == (F(297, 20), F(said)))


def check(men=(22, 18, 9), women=(18, 11, 4), said=6.75):
    def marks(n, a, v):                         # half above and half below by the deviation
        s = round(v ** 0.5)
        return [a - s] * (n // 2) + [a + s] * (n // 2)

    def spread(xs):
        m = F(sum(xs), len(xs))
        return m, sum((x - m) ** 2 for x in xs) / len(xs)
    one, two = marks(*men), marks(*women)
    (a, v), (b, w), (m, var) = spread(one), spread(two), spread(one + two)
    return _label(v / a ** 2 > w / b ** 2, m == F(297, 20) and var == F(said))
