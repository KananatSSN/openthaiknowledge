"""ข้อ 47 — the figure is two rows and two columns of five boxes that cross in 1, 5, x and 13. The four equal sums add to 136 + 1 + 5 + 13 + x, a
multiple of 4, so x is 1, 5, 9 or 13; only 9 is free.

``given`` are the 1, 5 and 13. ``check`` looks for a real filling."""
from itertools import combinations

PARAMS = {'given': (1, 5, 13)}
ANSWER = 9
VARIANTS = [{'given': (2, 6, 14)}, {'given': (3, 7, 15)}, {'given': (4, 8, 12)}]


def solve(given):
    fits = [x for x in range(1, 17) if x not in given and (136 + sum(given) + x) % 4 == 0]
    return fits[0] if len(fits) == 1 else None


def check(given):
    a, b, d = given                                       # row 1 has a, b; row 2 has x, d

    def fill(left, sums):
        if not sums:
            return True
        return any(sum(c) == sums[0] and fill([v for v in left if v not in c], sums[1:]) for c in combinations(left, 3))
    out = []
    for x in range(1, 17):
        whole, rest = divmod(136 + a + b + d + x, 4)
        if x in given or rest:
            continue
        left = [v for v in range(1, 17) if v not in (a, b, d, x)]
        if fill(left, [whole - a - b, whole - x - d, whole - a - x, whole - b - d]):
            out.append(x)
    return out[0] if len(out) == 1 else None
