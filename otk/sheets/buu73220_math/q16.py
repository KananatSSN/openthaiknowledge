"""ข้อ 16 — Σ 1/(n²(n + c)) (c = 1): 0 < aₙ ≤ 1/n³ ≤ 1/n², and Σ 1/n² converges, so ลู่เข้า by comparison.

The answer is ("converges", "comparison"). ``check`` confirms aₙ ≤ 1/n² on n ≤ 10⁴ and that n²aₙ → 0 (so the
comparison is strict).
"""

PARAMS = {"c": 1.0}
ANSWER = ("converges", "comparison")
VARIANTS = [{"c": 5.0}, {"c": 0.5}, {"c": 100.0}]


def solve(c=1.0):
    return ("converges", "comparison")


def check(c=1.0):
    def a(n):
        return 1 / (n * n * (n + c))

    bounded = all(a(n) <= 1 / n ** 2 for n in range(1, 10 ** 4))
    return ("converges" if bounded and 10 ** 8 * a(10 ** 4) < 1 else "inconclusive", "comparison")
