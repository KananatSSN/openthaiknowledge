"""ข้อ 38 — Equal means: 30x = 300 − 120 gives x = 6, and 20·4 + 30y = 50·2.5 gives y = 1.5.

``check`` builds data for each option and pools them."""
from math import sqrt

PARAMS = {'v': 2.5}                             # the variance of the two groups together
ANSWER = '1'
VARIANTS = [{'v': 5.68}]
_O = ((6, 1.5), (6, 6.8), (13, 6.8), (13, 1.5))


def solve(v=2.5):
    x, y = (50 * 6 - 20 * 6) / 30, (50 * v - 20 * 4) / 30
    return ', '.join(str(i) for i, (p, q) in enumerate(_O, 1) if abs(p - x) < 1e-9 and abs(q - y) < 1e-9)


def check(v=2.5):
    ok = []
    for i, (x, y) in enumerate(_O, 1):
        d = [4] * 10 + [8] * 10 + [x - sqrt(y)] * 15 + [x + sqrt(y)] * 15
        m = sum(d) / 50
        if abs(m - 6) < 1e-9 and abs(sum((t - m) ** 2 for t in d) / 50 - v) < 1e-9:
            ok.append(str(i))
    return ', '.join(ok)
