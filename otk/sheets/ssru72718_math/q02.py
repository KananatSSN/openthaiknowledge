"""ข้อ 2 — f = 3x + 1 (x > 1), 3x − 1 (x ≤ 1): lim_{x→1⁺} f + lim_{x→1⁻} f = 4 + 2 = 6.

The answer is the sum. ``check`` evaluates f just right and left of a = 1 (Richardson-extrapolated one-sided values).
"""

PARAMS = {"a": 1.0}
ANSWER = 6.0
VARIANTS = [{"a": 0.0}, {"a": 2.0}, {"a": -1.5}]
TOL = 1e-8


def f(x, a):
    return 3 * x + 1 if x > a else 3 * x - 1


def solve(a=1.0):
    return (3 * a + 1) + (3 * a - 1)


def check(a=1.0):
    def side(s):
        h = 1e-4
        return 2 * f(a + s * h / 2, a) - f(a + s * h, a)

    return side(1) + side(-1)
