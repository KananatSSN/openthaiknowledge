"""ข้อ 12 — m² = m + 1 makes 2 − m = 1/m², so ma + b = m⁴(m + 65) = (3m + 2)(m + 65) = 200m + 133: a + b = 333.

The answer is a + b (a, b rational). ``solve`` works in ℚ(m) with m² = m + 1; ``check`` searches integer a in floats."""

PARAMS = {'k': 65}
ANSWER = 333
VARIANTS = [{'k': 1}, {'k': 10}, {'k': 100}]


def solve(k=65):
    def mul(x, y):  # (x0 + x1 m)(y0 + y1 m) with m^2 = m + 1
        return (x[0] * y[0] + x[1] * y[1], x[0] * y[1] + x[1] * y[0] + x[1] * y[1])
    m2 = mul((0, 1), (0, 1))
    m4 = mul(m2, m2)
    b, a = mul(m4, (k, 1))
    return a + b


def check(k=65):
    import math
    m = (math.sqrt(5) + 1) / 2
    T = (m + k) / (2 - m) ** 2
    for a in range(-10 ** 4, 10 ** 4):
        b = T - m * a
        if abs(b - round(b)) < 1e-6:
            return a + round(b)
    return None
