"""ข้อ 19 — A² = 5 + 2√6, so (A² − 5)² = 24 and A⁴ − 10A² + 1 = 0.

``solve`` works exactly with 1, √2, √3, √6; ``check`` puts the number in. p and q are the coefficients of √2 and √3."""
from math import sqrt

PARAMS = {'p': 1, 'q': 1}
ANSWER = 3
VARIANTS = [{'q': 0}]


def solve(p=1, q=1):
    def mul(u, v):
        a, b, c, d = u
        e, f, g, h = v
        return (a * e + 2 * b * f + 3 * c * g + 6 * d * h, a * f + b * e + 3 * c * h + 3 * d * g,
                a * g + c * e + 2 * b * h + 2 * d * f, a * h + d * e + b * g + c * f)

    def total(*terms):
        return tuple(map(sum, zip(*terms)))
    x = (0, p, q, 0)
    x2 = mul(x, x)
    x3, x4 = mul(x, x2), mul(x2, x2)
    values = (total(x2, mul((0, -1, -1, 0), x), (0, 0, 0, 1)),
              total(x3, mul((0, -1, -1, 0), x2), mul((0, -1, 1, 0), x), (0, 0, 0, -1)),
              total(x4, mul((-10, 0, 0, 0), x2), (1, 0, 0, 0)), total(x4, mul((10, 0, 0, 0), x2), (-1, 0, 0, 0)))
    hits = [i for i, v in enumerate(values, 1) if not any(v)]
    assert len(hits) == 1
    return hits[0]


def check(p=1, q=1):
    r, s = sqrt(2), sqrt(3)
    x = p * r + q * s
    values = (x * x - (r + s) * x + r * s, x ** 3 - (r + s) * x * x + (s - r) * x - r * s,
              x ** 4 - 10 * x * x + 1, x ** 4 + 10 * x * x - 1)
    return min(range(1, 5), key=lambda i: abs(values[i - 1]))
