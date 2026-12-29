"""ข้อ 22 — A = {1, −2} and B = {4} (−2 gives no logarithm); |1| + 2 = 3 breaks statement 2.

``check`` finds the solutions among whole numbers."""
from math import log10, sqrt

PARAMS = {'t': 4}                               # |x| + 2 ≥ t
ANSWER = '2'
VARIANTS = [{'t': 3}]


def solve(t=4):
    return '2' if t > 3 else 'ไม่มี'


def check(t=4):
    A = {x for x in range(-20, 21) if abs(2.0 ** (2 * x + 1) - 9 * 2.0 ** (x - 1) + 1) < 1e-12}
    B = {x for x in range(-20, 21) if 2 * x - 5 > 0 and x + 1 > 0
         and abs(log10(2 * x - 5) + log10(x + 1) - log10(x * x - x + 3)) < 1e-12}
    U = A | B
    v = (all(x * x + 1 < 20 for x in U), all(abs(x) + 2 >= t for x in U),
         any(sqrt(x * x - 1) > 2 for x in U), any(abs(x - 4) < 4 for x in U))
    return ', '.join(str(i) for i, s in enumerate(v, 1) if not s) or 'ไม่มี'
