"""ข้อ 16 — on [−3, 0], f⁻¹(a) = −3√(1 − a²/16); for a in [2, 2√2], f⁻¹(a)/3 runs over [−√3/2, −√2/2], so the arcsine lies in
[−π/3, −π/4].

The answer is the interval's ends. ``a2`` holds a² at the ends. ``solve`` inverts f by formula; ``check`` bisects f and scans the
interval."""

PARAMS = {'a2': (4, 8)}
ANSWER = (-3.141592653589793 / 3, -3.141592653589793 / 4)
VARIANTS = [{'a2': (0, 8)}, {'a2': (4, 12)}, {'a2': (8, 16)}]
TOL = 1e-6


def solve(a2=(4, 8)):
    import math
    g = lambda s: math.asin(-math.sqrt(1 - s / 16))
    return (g(a2[0]), g(a2[1]))


def check(a2=(4, 8)):
    import math
    f = lambda x: math.sqrt(16 - 16 * x * x / 9)

    def inv(a):
        lo, hi = -3.0, 0.0                            # f rises on [−3, 0]
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) < a else (lo, m)
        return lo

    vals = [math.asin(inv(math.sqrt(a2[0] + (a2[1] - a2[0]) * i / 200)) / 3) for i in range(201)]
    return (min(vals), max(vals))
