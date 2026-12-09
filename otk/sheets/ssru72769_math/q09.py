"""ข้อ 6.2 — the Riemann sums of f(x) = xᵖ (p = 1/2) on P = {j²/n²} converge to I(f) = ∫₀¹ xᵖ dx = 1/(p + 1) = 2/3.

The answer is I(f). ``check`` forms the right-end-point sum on that partition with n = 10⁵.
"""

PARAMS = {"p": 0.5}
ANSWER = 2 / 3
VARIANTS = [{"p": 1.0}, {"p": 2.0}, {"p": 0.25}]
TOL = 1e-4


def solve(p=0.5):
    return 1 / (p + 1)


def check(p=0.5):
    n = 10 ** 5
    return sum((j * j / (n * n)) ** p * (2 * j - 1) / (n * n) for j in range(1, n + 1))
