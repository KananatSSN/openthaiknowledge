"""ข้อ 8 — Σₙ≥₂ x²ⁿ/(n(ln n)^q) (q = 2): radius 1 (root test), and at x = ±1 the series Σ 1/(n(ln n)^q) converges for q > 1 (integral test),
so the interval is [−1, 1] (open for q ≤ 1).

The answer is (lower, upper, end points included?). ``solve`` uses the integral test; ``check`` finds the radius from |aₙ|^(1/2n) at
n = 10⁶ and decides the end points by Cauchy condensation, Σ 2ᵏa_{2ᵏ} = Σ 1/(k ln 2)^q, comparing its blocks 10³…10⁴ and 10⁴…10⁵.
"""

import math

PARAMS = {"q": 2.0}
ANSWER = (-1.0, 1.0, True)
VARIANTS = [{"q": 3.0}, {"q": 1.0}, {"q": 0.5}]


def solve(q=2.0):
    return (-1.0, 1.0, q > 1)


def check(q=2.0):
    n = 10 ** 6
    R = round(1 / (1 / (n * math.log(n) ** q)) ** (1 / (2 * n)), 3)

    def block(lo, hi):
        return sum(1 / (k * math.log(2)) ** q for k in range(lo, hi))

    return (-R, R, block(10 ** 4, 10 ** 5) < 0.5 * block(10 ** 3, 10 ** 4))
