"""ข้อ 41 — X = 3, 4, 5: pork 11.7, 12.3, 13.0 and beef 11.56, 12.44, 13.4, so pork is ahead only in 2529.

``check`` computes both amounts."""
from math import sqrt

PARAMS = {'years': (3, 4, 5)}
ANSWER = '4'
VARIANTS = [{'years': (4, 5)}]


def solve(years=(3, 4, 5)):
    d = sqrt(0.35 ** 2 - 4 * 0.01 * 1.1)        # Y₁ − Y₂ = 0.01X² − 0.35X + 1.1
    lo, hi = (0.35 - d) / 0.02, (0.35 + d) / 0.02
    n = sum(x < lo or x > hi for x in years)
    return '1' if n == len(years) else '4' if n else '2'


def check(years=(3, 4, 5)):
    d = [round(0.05 * x * x + 0.25 * x + 10.5 - (0.04 * x * x + 0.6 * x + 9.4), 9) for x in years]
    t = (all(v > 0 for v in d), all(v < 0 for v in d), any(v == 0 for v in d), any(v > 0 for v in d))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
