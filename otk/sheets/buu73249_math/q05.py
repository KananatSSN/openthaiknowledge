"""ข้อ 5 — ตัวประกอบปริพันธ์: (M_y − N_x)/N = ((p − 2)x + (2q − 2)y)/(x(x + 2y)) = (p − 2)/x when q = p − 1,
so μ = x^{p−2} = x² (p = 4, q = 3). The answer is the power 2.

``check`` tries μ = xⁿ for n = 0…8 and keeps the n for which μM, μN pass a finite-difference exactness test.
"""

from otk.sheets._shared.odes import value

from ._eq4 import scaled, terms

PARAMS = {"p": 4.0}
ANSWER = 2.0
VARIANTS = [{"p": 3.0}, {"p": 5.0}, {"p": 6.0}]


def solve(p=4.0):
    return p - 2


def check(p=4.0):
    m0, n0 = terms(p, p - 1)
    h = 1e-6
    for power in range(9):
        m, n = scaled(m0, power), scaled(n0, power)
        ok = True
        for x, y in ((0.7, 0.3), (1.3, -0.8), (0.4, 1.1)):
            my = (value(m, x, y + h) - value(m, x, y - h)) / (2 * h)
            nx = (value(n, x + h, y) - value(n, x - h, y)) / (2 * h)
            ok &= abs(my - nx) < 1e-5
        if ok:
            return float(power)
    return None
