"""ข้อ 15 — Q₃ − Q₁ = 179 − 175 = 4; the squared deviations from 177 add to 56, so σ = √(56/11); the variance is not 2σ: ก and ข.

ข holds for the population deviation, as the answer sheet takes it (the eleven athletes are the whole group).
``check`` uses the statistics module."""
import statistics

HEIGHTS = (173, 175, 175, 175, 176, 177, 178, 179, 179, 180, 180)
PARAMS = {'heights': HEIGHTS}
ANSWER = 'ก, ข'
VARIANTS = [{'heights': (172, 175, 175, 175, 176, 177, 178, 179, 179, 180, 181)},
            {'heights': (174, 174, 175, 175, 176, 177, 178, 179, 180, 180, 179)},
            {'heights': (173, 174, 174, 176, 177, 177, 177, 178, 180, 180, 181)}]


def solve(heights=HEIGHTS):
    s = sorted(heights)
    mean = sum(s) / 11
    squares = sum((x - mean) ** 2 for x in s)
    true = {'ก': s[8] - s[2] == 4, 'ข': abs(squares - 56) < 1e-9, 'ค': abs(squares / 11 - 4) < 1e-9}
    return ', '.join(k for k, t in true.items() if t) or 'ไม่มี'


def check(heights=HEIGHTS):
    q = statistics.quantiles(heights, n=4)
    sd = statistics.pstdev(heights)
    out = [k for k, t in (('ก', q[2] - q[0] == 4), ('ข', abs(sd - (56 / 11) ** 0.5) < 1e-9),
                          ('ค', abs(statistics.pvariance(heights) - 2 * sd) < 1e-9)) if t]
    return ', '.join(out) or 'ไม่มี'
