"""ข้อ 36 — the right side is √x, so (2x)^(log x) = 4^(log 8); with L = log x, ℓ = log 2: L² + ℓL − 6ℓ² = 0,
x = 4 or 1/8, and the product is 1/2.

8 is ``n``; the two values of L always add to −log 2. ``check`` finds the roots of the printed equation numerically."""
import math

PARAMS = {'n': 8}
ANSWER = 0.5
TOL = 1e-7
VARIANTS = [{'n': 3}, {'n': 5}, {'n': 20}]


def solve(n):
    d = math.sqrt(math.log10(2) ** 2 + 8 * math.log10(2) * math.log10(n))
    roots = [10 ** ((-math.log10(2) + s * d) / 2) for s in (1, -1)]
    return roots[0] * roots[1]


def check(n):
    def g(x):
        inside = 2 ** math.sqrt(x) + (2 * x) ** math.log10(x) - 4 ** math.log10(n)
        return (math.log2(inside) if inside > 0 else -99.0) - math.sqrt(2) ** math.log2(x)
    xs = [10 ** (-3 + i / 100 + 0.0003) for i in range(500)]
    product, count = 1.0, 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(100):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            product, count = product * a, count + 1
    return product if count == 2 else None
