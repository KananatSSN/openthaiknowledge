"""ข้อ 7 — lim_{x→∞}(−x⁴ − 3x + 1)/(x + 5): degree 4 over degree 1 with leading ratio −1, so −∞.

The answer is "-inf". ``check`` evaluates at x = 10⁶, 10⁸ and sees growth like x³.
"""

PARAMS = {"a": -1.0}
ANSWER = "-inf"
VARIANTS = [{"a": 1.0}, {"a": -3.0}, {"a": 0.5}]


def solve(a=-1.0):
    return "-inf" if a < 0 else "inf"


def check(a=-1.0):
    def f(x):
        return (a * x ** 4 - 3 * x + 1) / (x + 5)

    v1, v2 = f(1e6), f(1e8)
    if abs(v2 / v1 - 1e6) < 1e4:
        return "-inf" if v2 < 0 else "inf"
    return None
