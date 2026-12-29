"""ข้อ 19 — U is x < 0 or x > 2: 0 is outside it, so 1 and 4 fail; every x < 0 satisfies 3 and breaks 2.

``check`` tests the statements on quarters."""
from math import log2

PARAMS = {'r': 6}
ANSWER = '3'
VARIANTS = [{'r': 4}]


def solve(r=6):
    low = log2(10 - r) - 2                      # U is x < low or x > high
    return '1, 3, 4' if low > 0 else '3'


def check(r=6):
    U = [k / 4 for k in range(-40, 41) if abs(2 ** (k / 4 + 2) - 10) > r]
    t = (any(3 ** x == 3 ** -x for x in U), all(3 ** x > 3 ** -x for x in U),
         any(3 ** x < 3 ** -x for x in U), any(abs(3 ** x + 3 ** -x - 2) < 1e-12 for x in U))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
