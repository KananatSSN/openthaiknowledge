"""ข้อ 27 — opening downward with focus (3, 0): (x − 3)² = −4p(y − p); through (−5, −6) gives p² + 6p − 16 = 0, p = 2. So C = (3, 2)
and the x-axis crossings are −1 and 7: area ½·8·2 = 8.

The answer is the area. ``solve`` solves for p; ``check`` bisects p and the crossings."""

PARAMS = {'focus': (3, 0), 'through': (-5, -6)}
ANSWER = 8.0
VARIANTS = [{'through': (-3, -6)}, {'through': (7, -3)}, {'focus': (1, 0), 'through': (5, -1)}]
TOL = 1e-6


def solve(focus=(3, 0), through=(-5, -6)):
    import math
    h, k = focus
    x0, y0 = through
    # (x0 − h)² = −4p(y0 − k − p)  ->  4p² − 4p(y0 − k) − (x0 − h)² = 0
    a, b, c = 4, -4 * (y0 - k), -(x0 - h) ** 2
    p = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
    half = math.sqrt(4 * p * p)
    return half * p


def check(focus=(3, 0), through=(-5, -6)):
    h, k = focus
    x0, y0 = through
    g = lambda p: (x0 - h) ** 2 + 4 * p * (y0 - k - p)
    lo, hi = 1e-9, 1e4
    for _ in range(300):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if g(m) > 0 else (lo, m)
    p = lo
    y = lambda x: k + p - (x - h) ** 2 / (4 * p)
    a, b = h, h + 1e4
    for _ in range(300):
        m = (a + b) / 2
        a, b = (m, b) if y(m) > k else (a, m)
    return (a - h) * 2 * (k + p - k) / 2
