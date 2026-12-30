"""ข้อ 147 — f⁻¹(1) = ∛2 and g⁻¹(y) = y³ + 1, so the value is 3.

``check`` inverts both functions by bisection; v is the argument 1."""
PARAMS = {'v': 1}
ANSWER = 3
VARIANTS = [{'v': -4}]


def solve(v=1):
    if v >= 0:
        return v + 1 + 1
    return (1 - (-v) ** 0.5) ** 3 + 1


def check(v=1):
    def f(x):
        return x ** 3 - 1 if x >= 1 else -(x - 1) ** 2

    def g(x):
        return abs(x - 1) ** (1 / 3) * (1 if x >= 1 else -1)

    def inverse(h, y):
        lo, hi = -100.0, 100.0
        for _ in range(100):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if h(x) < y else (lo, x)
        return lo
    return round(inverse(g, inverse(f, v)), 9) + 0.0
