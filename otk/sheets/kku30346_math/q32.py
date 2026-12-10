"""ข้อ 32 — opening upward with focus (2, 0): (x − 2)² = 4p(y + p); through (4, 0) gives p = 1, so V(2, −1), and A = (0, 0). Area of
VAF = ½·1·2 = 1.

The answer is the area. ``solve`` solves 4p² = (x₀ − h)²; ``check`` bisects p and uses the shoelace formula."""

PARAMS = {'focus': (2, 0), 'through': (4, 0)}
ANSWER = 1.0
VARIANTS = [{'through': (6, 0)}, {'focus': (3, 0), 'through': (7, 0)}, {'through': (8, 0)}]
TOL = 1e-6


def solve(focus=(2, 0), through=(4, 0)):
    h, k = focus
    x0, y0 = through
    p = abs(x0 - h) / 2 if y0 == k else None
    V = (h, k - p)
    A = (0, (0 - h) ** 2 / (4 * p) - p + k)
    return abs(A[0] - V[0]) * p / 2


def check(focus=(2, 0), through=(4, 0)):
    h, k = focus
    x0, y0 = through
    on = lambda p: (x0 - h) ** 2 - 4 * p * (y0 - k + p)
    lo, hi = 1e-9, 1e4
    for _ in range(300):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if on(m) > 0 else (lo, m)
    p = lo
    V, F_ = (h, k - p), (h, k)
    A = (0.0, k - p + h * h / (4 * p))
    return abs(V[0] * (A[1] - F_[1]) + A[0] * (F_[1] - V[1]) + F_[0] * (V[1] - A[1])) / 2
