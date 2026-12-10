"""ข้อ 8 — −1/5 + 1/8 − 1/11 + ⋯ = Σ (−1)ⁿ/(3n + 2): bₙ = 1/(3n + 2) decreases to 0, so ลู่เข้า by the alternating series
test; Σ bₙ diverges (bₙ ~ 1/(3n)), so the convergence is conditional.

The answer is ("converges", "conditionally"). ``check`` confirms bₙ decreasing to 0 and n·bₙ → 1/3 > 0 numerically.
"""

PARAMS = {"step": 3.0, "first": 5.0}
ANSWER = ("converges", "conditionally")
VARIANTS = [{"step": 2.0}, {"first": 3.0}, {"step": 4.0, "first": 7.0}]


def solve(step=3.0, first=5.0):
    return ("converges", "conditionally")


def check(step=3.0, first=5.0):
    def b(n):
        return 1 / (step * n + first - step)

    decreasing = all(b(n + 1) < b(n) for n in range(1, 200))
    to_zero = b(10 ** 9) < 1e-8
    harmonic_like = abs(10 ** 9 * b(10 ** 9) - 1 / step) < 1e-6
    return ("converges" if decreasing and to_zero else "diverges", "conditionally" if harmonic_like else "absolutely")
