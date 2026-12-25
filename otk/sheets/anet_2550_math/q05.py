"""ข้อ 5 — g(t) = 0 for t = g⁻¹(0) = −1, so f⁻¹(a) = −1, a = f(−1) = −5 and a² = 25, in [10, 40].

``k`` and ``c`` are the 1 of x² − 1 and the 3. ``check`` finds a by bisection."""
PARAMS = {'k': 1, 'c': 3}
ANSWER = 25
VARIANTS = [{'c': 0}, {'k': 2}, {'k': 0, 'c': 4}]


def solve(k, c):
    return ((-k - 1) ** 3 + c) ** 2


def check(k, c):
    # g(t) = √(t + k) is 0 where f⁻¹(a) + k = 0
    root = lambda v: abs(v) ** (1 / 3) * (1 if v >= 0 else -1)
    lo, hi = -500.0, 500.0
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if 1 + root(a - c) + k < 0 else (lo, a)
    return lo * lo
