"""ข้อ 3.3 — (x − 2)/(x + 1)² at −1: the numerator tends to −3 and the square to 0⁺, so −∞.

The answer is "-inf" or "inf". ``check`` evaluates close to −1 on both sides."""

PARAMS = {'c': 2}
ANSWER = "-inf"
VARIANTS = [{'c': -3}, {'c': 5}, {'c': -6}]


def solve(c=2):
    return "-inf" if -1 - c < 0 else "inf"


def check(c=2):
    f = lambda x: (x - c) / (x + 1) ** 2
    a, b = f(-1 - 1e-6), f(-1 + 1e-6)
    assert abs(a) > 1e9 and a * b > 0
    return "-inf" if a < 0 else "inf"
