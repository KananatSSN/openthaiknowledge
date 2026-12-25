"""ข้อ 36 — 2 sin 2θ cos θ = sin 2θ gives θ = 60°. a = 2√3/1 and b = tan 4θ = tan 240° = √3: 144 + 9 = 153.

The equation is sin θ − k sin 2θ + sin 3θ = 0 and the powers asked are ``n``. ``check`` finds θ by bisection and evaluates the
printed fractions."""
import math

PARAMS = {'k': 1, 'n': 4}
ANSWER = 153
TOL = 1e-6
VARIANTS = [{'n': 2}, {'k': math.sqrt(3)}, {'k': 1.2, 'n': 2}]


def solve(k, n):
    c = k / 2                                            # cos θ
    t = math.sqrt(1 - c * c) / c
    t2 = 2 * t / (1 - t * t)
    t4 = 2 * t2 / (1 - t2 * t2)
    return ((t - t2) / (c - 2 * c * c + 1)) ** n + t4 ** n


def check(k, n):
    g = lambda x: math.sin(x) - k * math.sin(2 * x) + math.sin(3 * x)
    lo, hi = 1e-6, math.pi / 2 - 1e-6
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if g(x) > 0 else (lo, x)
    a = (math.tan(lo) - math.tan(2 * lo)) / (math.cos(lo) - math.cos(2 * lo))
    b = sum(math.sin(j * lo) for j in (3, 4, 5)) / sum(math.cos(j * lo) for j in (3, 4, 5))
    return a ** n + b ** n
