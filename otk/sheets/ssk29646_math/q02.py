"""ข้อ 1.2 — x − (k − 2y)/3 < 5 is 3x + 2y < 15 + k, which gives 3x + 2y < 13 for every such x, y exactly when 15 + k ≤ 13: k = −2.

The answer is the largest k. ``check`` tries integers k."""

PARAMS = {'c': 5, 't': 13}
ANSWER = -2
VARIANTS = [{'t': 20}, {'c': 2}, {'t': 9}]


def solve(c=5, t=13):
    return t - 3 * c


def check(c=5, t=13):
    return max(k for k in range(-100, 100) if 3 * c + k <= t)
