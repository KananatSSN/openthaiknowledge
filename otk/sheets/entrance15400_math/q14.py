"""ข้อ 14 — |x³| + 2x² + 3|x| + 4 ≤ 27 + 18 + 9 + 4 = 58, and x = −3 reaches it.

``check`` finds the greatest value on the interval."""
PARAMS = {'low': -3}                            # the interval [low, 2]
ANSWER = 58
VARIANTS = [{'low': -2}]


def solve(low=-3):
    m = max(abs(low), 2)
    return m ** 3 + 2 * m * m + 3 * m + 4


def check(low=-3):
    n = 1000
    X = [low + (2 - low) * k / n for k in range(n + 1)]
    return max(abs(x ** 3 - 2 * x * x + 3 * x - 4) for x in X)
