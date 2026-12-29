"""ข้อ 12 — The product is log₂₅ x = 3, so x = 25³ = 5⁶.

``check`` chooses y and z and bisects for log x."""
from math import log

PARAMS = {'e': 3}                               # log₅ of 5ᵉ on the right
ANSWER = '2'
VARIANTS = [{'e': 1.5}]


def solve(e=3):
    return {3: '1', 6: '2'}.get(2 * e, '4')


def check(e=3):
    y, z = 7, 11
    lo, hi = 0.0, 50.0                          # ln x
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m / log(y) * (log(y) / log(z)) * (log(z) / log(25)) < e else (lo, m)
    opts = (3 * log(5), 6 * log(5), 5 * log(6))
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if abs(o - lo) < 1e-9) or '4'
