"""ข้อ 20 — √(x − 1) = x − 7 needs x ≥ 7; squaring, x² − 15x + 50 = 0 gives 10 or 5, and only x = 10 is left: the sum is 10.

The answer is the sum of the solutions. ``solve`` squares and keeps x ≥ c; ``check`` scans the equation itself."""

PARAMS = {'c': 7}
ANSWER = 10
VARIANTS = [{'c': 3}, {'c': 13}, {'c': 5}]
TOL = 1e-6


def solve(c=7):
    import math
    b, k = 2 * c + 1, c * c + 1                    # x² − (2c + 1)x + c² + 1 = 0
    d = math.sqrt(b * b - 4 * k)
    v = sum(x for x in ((b + d) / 2, (b - d) / 2) if x >= c)
    return round(v) if abs(v - round(v)) < 1e-9 else v


def check(c=7):
    import math
    f = lambda x: x - math.sqrt(x - 1) - c
    xs = [1 + i * 0.001 for i in range(100000)]
    out = []
    for a, b in zip(xs, xs[1:]):
        if (f(a) > 0) != (f(b) > 0):
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if (f(m) > 0) == (f(a) > 0) else (a, m)
            out.append(a)
    v = sum(out)
    return round(v) if abs(v - round(v)) < 1e-6 else v
