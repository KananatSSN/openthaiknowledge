"""ข้อ 4 — (4xy + 3y² − x) + (x² + 2xy)y′ = 0 แม่นตรงหรือไม่: M_y = 4x + 6y, N_x = 2x + 2y, not exact.

The answer is False. ``solve`` compares the symbolic partials (shared ``odes``); ``check`` compares finite differences
at sample points.
"""

from otk.sheets._shared.odes import d_dx, d_dy, value

from ._eq4 import terms

PARAMS = {"p": 4.0, "q": 3.0}
ANSWER = False
VARIANTS = [{"p": 2.0, "q": 1.0}, {"q": 1.0}, {"p": 2.0}]


def solve(p=4.0, q=3.0):
    m, n = terms(p, q)
    return d_dy(m) == d_dx(n)


def check(p=4.0, q=3.0):
    m, n = terms(p, q)
    h = 1e-6
    for x, y in ((0.7, 0.3), (1.3, -0.8), (-0.4, 1.1)):
        my = (value(m, x, y + h) - value(m, x, y - h)) / (2 * h)
        nx = (value(n, x + h, y) - value(n, x - h, y)) / (2 * h)
        if abs(my - nx) > 1e-6:
            return False
    return True
