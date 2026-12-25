"""ข้อ 21 — 24√5 = √2880 and 75 = √5625, while (4n)³ = 64n³ and (5n)³ = 125n³: n³ = 45 fits both, and there is only one n.

``base`` and ``arg`` are the 75 and 24√5. ``solve`` works with logarithms; ``check`` uses bisection."""
import math

PARAMS = {'base': 75, 'arg': 24 * math.sqrt(5)}
ANSWER = 45
TOL = 1e-6
VARIANTS = [{'arg': 50}, {'arg': 40}, {'base': 80}]


def solve(base, arg):
    c = math.log(arg) / math.log(base)
    return math.exp(3 * (c * math.log(5) - math.log(4)) / (1 - c))


def check(base, arg):
    goal = math.log(arg, base)
    lo, hi = 0.2 + 1e-12, 1000.0                          # rising for 5n > 1; for 5n < 1 the logarithm is above 1
    for _ in range(200):
        n = (lo + hi) / 2
        lo, hi = (n, hi) if math.log(4 * n, 5 * n) < goal else (lo, n)
    return lo ** 3
