"""ข้อ 17 — 82 · 65 and 26 · 58. The answer is the option number.

``check`` multiplies place by place; o lists the options."""
from itertools import permutations

PARAMS = {'o': [3762, 3822, 3925, 4328, 4532]}
ANSWER = 2
VARIANTS = [{'o': [3822, 3925, 4328, 4532, 3762]}]


def solve(o=[3762, 3822, 3925, 4328, 4532]):
    p = [(10 * a + b) * (10 * c + d) for a, b, c, d in permutations((8, 5, 2, 6))]
    return o.index(max(p) - min(p)) + 1


def check(o=[3762, 3822, 3925, 4328, 4532]):
    values = set()
    for x in range(10, 100):
        for y in range(x, 100):
            if sorted(f'{x}{y}') == ['2', '5', '6', '8']:
                values.add(x * y)
    high, low = max(values), min(values)
    return next(k for k, x in enumerate(o, 1) if low + x == high)

