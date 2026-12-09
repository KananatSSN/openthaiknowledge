"""ข้อ 17 — the domain is x > 2; the logs combine to log((√(x + 3) + 1)/(x − 2)) = 0, so √(x + 3) = x − 3, x² − 7x + 6 = 0 and
x = 6 (x = 1 fails): the sum is 6.

The answer is the sum of the solutions. ``k`` is the 3 in √(x + k). ``solve`` solves the quadratic; ``check`` scans the original equation
for sign changes and bisects."""

PARAMS = {'k': 3}
ANSWER = 6
VARIANTS = [{'k': 9}, {'k': 7}, {'k': 13}]
TOL = 1e-6


def solve(k=3):
    import math
    roots = [(7 + s * math.sqrt(49 - 4 * (9 - k))) / 2 for s in (1, -1)]
    v = sum(x for x in roots if x >= 3 and x > 2)
    return round(v) if abs(v - round(v)) < 1e-9 else v


def check(k=3):
    import math

    def F(x):
        return (math.log10(math.sqrt(x + k) + 1) + 2 * math.log10(math.sqrt(x + 1)) + 3 * math.log10((x + 2) ** (1 / 3))
                - 5 * math.log10(((x + 1) * (x * x - 4)) ** 0.2))

    xs = [2 + 1e-6 + i * 0.01 for i in range(5000)]
    out = []
    for a, b in zip(xs, xs[1:]):
        if (F(a) > 0) != (F(b) > 0):
            for _ in range(100):
                m = (a + b) / 2
                a, b = (m, b) if (F(m) > 0) == (F(a) > 0) else (a, m)
            out.append(a)
    v = sum(out)
    return round(v) if abs(v - round(v)) < 1e-6 else v
