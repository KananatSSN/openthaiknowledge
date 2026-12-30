"""ข้อ 22 — Each line is 54 ÷ 3.

``check`` tries the orders of the other numbers; t lists the shown numbers: two above, one on the right, one below."""
from itertools import permutations

PARAMS = {'t': [10, 5, 4, 2]}
ANSWER = 1
VARIANTS = [{'t': [10, 6, 4, 3]}]


def solve(t=[10, 5, 4, 2]):
    p, r, s, m = t
    a, c, e = 18 - p - r, 18 - p - m, 18 - r - s
    b, d = 18 - c - s, 18 - m - e
    return b - d if a + b + d == 18 else None


def check(t=[10, 5, 4, 2]):
    p, r, s, m = t
    rest = [x for x in range(2, 11) if x not in t]
    fits = {b - d for a, b, c, d, e in permutations(rest) if len({a + p + r, b + c + s, d + m + e, a + b + d, p + c + m, r + s + e}) == 1}
    return fits.pop() if len(fits) == 1 else None

