"""ข้อ 4 — ตัวประกอบปริพันธ์ของ k sin(y²) dx + xy cos(y²) dy = 0 (k = 2): M_y = 2k y cos y², N_x = y cos y², so
(M_y − N_x)/N = (2k − 1)/x and μ = x^{2k−1} = x³. The answer is the power 3.

``check`` tries μ = xⁿ, n = 0…8, with a finite-difference exactness test.
"""

import math

PARAMS = {"k": 2.0}
ANSWER = 3.0
VARIANTS = [{"k": 1.0}, {"k": 3.0}, {"k": 0.5}]


def solve(k=2.0):
    return 2 * k - 1


def check(k=2.0):
    h = 1e-6
    for p in range(9):
        def m(x, y, p=p):
            return x ** p * k * math.sin(y * y)

        def n(x, y, p=p):
            return x ** p * x * y * math.cos(y * y)

        if all(abs((m(x, y + h) - m(x, y - h)) / (2 * h) - (n(x + h, y) - n(x - h, y)) / (2 * h)) < 1e-5
               for x, y in ((0.7, 0.3), (1.3, -0.8), (0.4, 1.1))):
            return float(p)
    return None
