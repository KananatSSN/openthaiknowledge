"""ข้อ 20 — 2ᵃ = 4 gives a = 2; (x + 2)² < 16(x − 1) gives (2, 10).

``check`` finds a, then tests fine steps of x."""
from math import log

PARAMS = {'top': 4}
ANSWER = '(2, 10)'
VARIANTS = [{'top': 5}]


def solve(top=4):
    k = 2 ** top
    # x² + (4 − k)x + 4 + k < 0
    d = ((k - 4) ** 2 - 4 * (4 + k)) ** 0.5
    return f'({round((k - 4 - d) / 2, 1):g}, {round((k - 4 + d) / 2, 1):g})'


def check(top=4):
    a = next(k / 4 for k in range(1, 100) if abs(4 ** (k / 4) - 9 * 2 ** (k / 4 - 1) + 2) < 1e-9)
    n = 200
    xs = [x for x in (1 + k / n for k in range(1, 60 * n)) if 2 * log(x + 2) / log(a) - log(x - 1) / log(a) < top - 1e-12]
    return f'({round(xs[0] - 1 / n, 1):g}, {round(xs[-1] + 1 / n, 1):g})'
