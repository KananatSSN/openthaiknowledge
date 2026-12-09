"""ข้อ 6.2 — I(f) = ∫₀¹ (mx + q) dx = m/2 + q = 2 for f(x) = 2x + 1.

The answer is I(f). ``check`` takes the upper and lower sums on 10⁵ equal parts (f is monotone) and their mean.
"""

PARAMS = {"m": 2.0, "q": 1.0}
ANSWER = 2.0
VARIANTS = [{"m": -3.0}, {"q": 0.0}, {"m": 0.5, "q": -2.0}]
TOL = 1e-6


def solve(m=2.0, q=1.0):
    return m / 2 + q


def check(m=2.0, q=1.0):
    n = 10 ** 5
    left = sum(m * j / n + q for j in range(n)) / n
    right = sum(m * j / n + q for j in range(1, n + 1)) / n
    return (left + right) / 2
