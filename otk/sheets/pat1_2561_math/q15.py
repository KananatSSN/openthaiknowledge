"""ข้อ 15 — f′(1) = f′(4) = 0 give a = 1/4, b = −3/2, so f(x) = x²/4 − x√x + x + 1, f(4) = 1 and f(f(4)) = f(1) = 1.25.

f′(x) = 2ax + b√x + 1 vanishes at 1 and q, and f(0) = c0. ``check`` integrates f′ by Simpson's rule in t = √x,
where the integrand is a cubic."""
import math

PARAMS = {'q': 4, 'c0': 1}
ANSWER = 1.25
VARIANTS = [{'c0': 2}, {'c0': 4}, {'q': 9, 'c0': 3}]


def solve(q, c0):
    r = math.sqrt(q)
    a = (r - 1) / (2 * (q - r))                      # from 2a + b = −1 and 2aq + br = −1
    b = -1 - 2 * a
    f = lambda x: a * x * x + 2 * b / 3 * x * math.sqrt(x) + x + c0
    return f(f(q))


def check(q, c0):
    r = math.sqrt(q)
    det = 2 * r - 2 * q
    a, b = (-r + 1) / det, (-2 + 2 * q) / det
    slope = lambda x: 2 * a * x + b * math.sqrt(x) + 1
    assert abs(slope(1)) < 1e-12 and abs(slope(q)) < 1e-12

    def f(x):
        T = math.sqrt(x)
        g = lambda t: slope(t * t) * 2 * t
        return c0 + T / 6 * (g(0) + 4 * g(T / 2) + g(T))
    return f(f(q))
