"""ข้อ 18 — (1 − x) + (2x + 2/x) + (1/x − x) = 3/x + 1. The answer is the option number.

``check`` tests the options with numbers; order lists the options."""
from math import sqrt

PARAMS = {'order': ('A', 'B', 'C', 'D', 'E')}
ANSWER = 1
VARIANTS = [{'order': ('B', 'C', 'A', 'D', 'E')}]


def solve(order=('A', 'B', 'C', 'D', 'E')):
    return order.index('A') + 1


def check(order=('A', 'B', 'C', 'D', 'E')):
    f = {'A': lambda x: 3 / x + 1, 'B': lambda x: 2 * x + 1 / x + 1, 'C': lambda x: 2 * x + 3 / x - 1, 'D': lambda x: 4 * x + 1 / x - 1, 'E': lambda x: -4 * x - 1 / (x + 1)}

    def v(x):
        return sqrt(x * x - 2 * x + 1) + sqrt((2 * x - 2 / x) ** 2 + 16) + sqrt((x + 1 / x) ** 2 - 4)
    ok = [k for k, s in enumerate(order, 1) if all(abs(f[s](x) - v(x)) < 1e-9 for x in (0.2, 0.5, 0.9))]
    return ok[0] if len(ok) == 1 else None

