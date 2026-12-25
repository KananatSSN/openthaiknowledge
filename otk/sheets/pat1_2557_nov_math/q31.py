"""ข้อ 31 — n(A) = 8, n(B) = 11, n(C) = 5. 19 − 2n(A ∩ B) = 11 and 16 − 2n(B ∩ C) = 12 give 4 and 2, so A − B and C − B have 4 and
3 members, none in common: 7.

The parameters are n(𝒰), the three complements and the two symmetric differences. ``check`` tries every way to fill the
diagram."""
from itertools import product

PARAMS = {'u': 20, 'out': (12, 9, 15), 'ab': 11, 'bc': 12}
ANSWER = 7
VARIANTS = [{'ab': 13}, {'bc': 10}, {'u': 25, 'out': (15, 13, 18), 'ab': 14, 'bc': 11}]


def solve(u, out, ab, bc):
    a, b, c = (u - v for v in out)
    return a - (a + b - ab) // 2 + c - (b + c - bc) // 2


def check(u, out, ab, bc):
    a, b, c = (u - v for v in out)
    found = set()
    # A ∩ C = ∅ leaves: A only, A ∩ B, B only, B ∩ C, C only
    for x, y in product(range(a + 1), range(c + 1)):
        ao, bo, co = a - x, b - x - y, c - y
        if min(ao, bo, co) >= 0 and ao + bo + y == ab and x + bo + co == bc and ao + bo + x + y + co <= u:
            found.add(ao + co)
    return found.pop() if len(found) == 1 else None
