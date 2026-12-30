"""ข้อ 25 — x³ − 1 = 1 and y³ + 1 = −1, so y = −x with x³ = 2; then x² − xy + y² = 3x² = ∛(27 · 4) = ∛108.

``check`` solves both equations numerically; n is the number on top of the fractions."""
PARAMS = {'n': 1}
ANSWER = 108
VARIANTS = [{'n': 2}]


def solve(n=1):
    return 27 * (n + 1) ** 2


def check(n=1):
    def zero(f, lo, hi):
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) < 0 else (lo, m)
        return m
    x = zero(lambda v: (v * v + v + 1) * (v - 1) - n, 1.0, 9.0)
    y = zero(lambda v: (v * v - v + 1) * (v + 1) + n, -9.0, -1.0)
    k = (x * x - x * y + y * y) ** 3
    assert abs(k - round(k)) < 1e-6
    return round(k)

