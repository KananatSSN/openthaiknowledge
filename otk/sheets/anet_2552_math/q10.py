"""ข้อ 10 — ∛(x² − 1) is log a · log b, not log(a + b): ก is wrong. x² = 2ˣ has three solutions (−0.77, 2 and 4): ข is wrong.

``left`` is the left side in ก ('sum' for log(a + b), 'product' for log a · log b) and ``count`` the number in ข. The answer is (ก, ข).
``check`` puts numbers in and counts sign changes."""
import math

PARAMS = {'left': 'sum', 'count': 2}
ANSWER = (False, False)
VARIANTS = [{'left': 'product'}, {'count': 3}, {'left': 'product', 'count': 3}]


def solve(left, count):
    # for x > 0 the two curves meet where ln x / x = ln 2 / 2, twice; for x < 0 once
    return left == 'product', count == 2 + 1


def check(left, count):
    ok = True
    for x in (2, 3, 9):
        p, q = (x - 1) ** (1 / 3), (x + 1) ** (1 / 3)
        value = p * q if left == 'product' else math.log10(10 ** p + 10 ** q)
        ok &= abs(value - (x * x - 1) ** (1 / 3)) < 1e-9
    g = lambda x: x * x - 2 ** x
    xs = [-10.003 + k / 50 for k in range(1500)]
    return ok, sum(g(a) * g(b) < 0 for a, b in zip(xs, xs[1:])) == count
