"""ข้อ 1 — n(A), n(B), n(C) = 6t, 3t, 2t. The three differences give the overlaps 6t − 8, 3t − 4, 6t − 9, and
15 = 11t − (15t − 21) + 2 gives t = 2. n((A ∪ B) − C) = 15 − 4 = 11.

``diff`` are n(A − B), n(B − C), n(A − C); ``total`` is the union and ``three`` the triple overlap. ``check`` tries every way
to fill the diagram."""
from fractions import Fraction

PARAMS = {'diff': (8, 4, 9), 'total': 15, 'three': 2}
ANSWER = 11
VARIANTS = [{'diff': (9, 4, 10), 'total': 17}, {'diff': (7, 3, 9), 'total': 13}, {'diff': (4, 2, 5), 'total': 8, 'three': 1}]


def solve(diff, total, three):
    return total - Fraction(sum(diff) + three - total, 2)


def check(diff, total, three):
    found = set()
    for t in range(1, 10):
        a, b, c = 6 * t, 3 * t, 2 * t
        for ab in range(b - three + 1):                  # in A and B only
            for ac in range(c - three + 1):
                for bc in range(min(b - three - ab, c - three - ac) + 1):
                    ao, bo, co = a - three - ab - ac, b - three - ab - bc, c - three - ac - bc
                    if min(ao, bo, co) < 0 or ao + bo + co + ab + ac + bc + three != total:
                        continue
                    if (ao + ac, bo + ab, ao + ab) == tuple(diff):
                        found.add(ao + bo + ab)
    return found.pop() if len(found) == 1 else None
