"""ข้อ 8 — (x − √(x² − 1))(x + √(x² − 1)) = 1, so x + √(x² − 1) is never 0 and f = g. Both are right.

``c`` is the 1 under the roots. The answer is ((1), (2)). ``check`` tests tenths."""
import math

PARAMS = {'c': 1}
ANSWER = (True, True)
VARIANTS = [{'c': 4}, {'c': 0}, {'c': -1}]


def solve(c):
    # the product is c; the bottom of g can be 0 only when c = 0
    return c != 0, c == 1


def check(c):
    def f(x):
        return x - math.sqrt(x * x - c) if x * x >= c else None

    def g(x):
        if x * x < c:
            return None
        bottom = x + math.sqrt(x * x - c)
        return 1 / bottom if bottom else None
    X = [k / 10 for k in range(-100, 101)]
    same = all((f(x) is None) == (g(x) is None) for x in X)
    return same, same and all(f(x) is None or abs(f(x) - g(x)) < 1e-9 for x in X)
