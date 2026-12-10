"""ข้อ 2.1 (digest 11) — lim n(2n + 1)³/(n² + 1)² = 2³ = 8 (leading coefficients; with (an + 1)³, a³).

The answer is the limit. ``check`` evaluates at n = 10⁶, 2·10⁶ and takes one Richardson step in 1/n.
"""

PARAMS = {"a": 2.0}
ANSWER = 8.0
VARIANTS = [{"a": 1.0}, {"a": 3.0}, {"a": -1.0}]
TOL = 1e-8


def solve(a=2.0):
    return a ** 3


def check(a=2.0):
    def s(n):
        return n * (a * n + 1) ** 3 / (n * n + 1) ** 2

    return 2 * s(2e6) - s(1e6)
