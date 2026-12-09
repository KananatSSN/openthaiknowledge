"""ข้อ 11 — 2xy dx + (2x² − e^y)dy = 0: M_y = 2x ≠ N_x = 4x, ไม่แม่นตรง; (N_x − M_y)/M = 1/y depends on y alone, so μ = y
and x²y² − (y − 1)e^y = C. The answer is (exact, n in μ = yⁿ) = (False, 1).

``solve`` uses (N_x − M_y)/M = (2a − 2)x/(2xy) for N = a x² − e^y (a = 2), so n = a − 1; ``check`` tests exactness by finite
differences, then tries μ = yⁿ for n = 0…6.
"""

import math

PARAMS = {"a": 2.0}
ANSWER = (False, 1.0)
VARIANTS = [{"a": 3.0}, {"a": 4.0}, {"a": 5.0}]
POINTS = ((0.7, 0.3), (1.3, 0.8), (0.4, 1.1))


def _exact(m, n):
    h = 1e-6
    return all(abs((m(x, y + h) - m(x, y - h)) / (2 * h) - (n(x + h, y) - n(x - h, y)) / (2 * h)) < 1e-5 for x, y in POINTS)


def solve(a=2.0):
    return (a == 1.0, a - 1)


def check(a=2.0):
    exact = _exact(lambda x, y: 2 * x * y, lambda x, y: a * x * x - math.exp(y))
    for n in range(7):
        if _exact(lambda x, y, n=n: y ** n * 2 * x * y, lambda x, y, n=n: y ** n * (a * x * x - math.exp(y))):
            return (exact, float(n))
    return (exact, None)
