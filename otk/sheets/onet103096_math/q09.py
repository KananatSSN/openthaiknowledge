"""ข้อ 9 — f(6) = |1| − 5 = −4, not −6; the other four values are right.

``k`` is the 5 of f. The answer lists the wrong options. ``check`` uses the two pieces of f."""

PARAMS = {'k': 5}
ANSWER = '5'
VARIANTS = [{'k': 6}, {'k': 0}]
SAID = ((-6, 6), (-5, 5), (0, 0), (5, -5), (6, -6))


def solve(k=5):
    return ', '.join(str(i) for i, (x, y) in enumerate(SAID, 1) if abs(x - k) - k != y)


def check(k=5):
    # x − 2k to the right of k, −x to the left
    return ', '.join(str(i) for i, (x, y) in enumerate(SAID, 1) if (x - 2 * k if x >= k else -x) != y)
