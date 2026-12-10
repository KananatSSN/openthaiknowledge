"""ข้อ 12 — x²y³ − cot y + 4y² = 10: 2xy³ + 3x²y²y′ + csc²y · y′ + 8yy′ = 0, so y′ = −2xy³/(3x²y² + csc²y + 8y).

The answer is y′ at the curve's points with y = 1 and y = 1.2 (x > 0) for right-hand side c. ``check`` solves the curve for y near x
by Newton's method and differentiates numerically."""

PARAMS = {'c': 10.0}
VARIANTS = [{'c': 12.0}, {'c': 8.0}, {'c': 20.0}]
TOL = 1e-6


def solve(c=10.0):
    import math
    out = []
    for y in (1.0, 1.2):
        x = math.sqrt((c + 1 / math.tan(y) - 4 * y * y) / y ** 3)
        out.append(-2 * x * y ** 3 / (3 * x * x * y * y + 1 / math.sin(y) ** 2 + 8 * y))
    return tuple(out)


def check(c=10.0):
    import math
    G = lambda x, y: x * x * y ** 3 - 1 / math.tan(y) + 4 * y * y - c
    def yof(x, y):
        for _ in range(60):
            g = G(x, y)
            dg = (G(x, y + 1e-7) - G(x, y - 1e-7)) / 2e-7
            y -= g / dg
        return y
    out = []
    for y0 in (1.0, 1.2):
        x0 = math.sqrt((c + 1 / math.tan(y0) - 4 * y0 * y0) / y0 ** 3)
        h = 1e-4
        out.append((yof(x0 + h, y0) - yof(x0 - h, y0)) / (2 * h))
    return tuple(out)


ANSWER = solve()
