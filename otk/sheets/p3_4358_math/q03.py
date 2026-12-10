"""ข้อ 3 — options 1, 3 and 4 are 190.50 baht; option 2 is 200.50 baht (option 2).

Each option is a list of (face value, count). The answer is the 1-based option whose total differs from the rest. ``check`` counts, for each option, how many others match it in satang."""

from fractions import Fraction

PARAMS = {'opts': [[(100, 1), (20, 4), (10, 1), (0.5, 1)], [(50, 3), (20, 2), (5, 2), (0.25, 2)], [(50, 2), (20, 4), (10, 1), (0.5, 1)], [(100, 1), (50, 1), (20, 2), (0.25, 2)]]}
ANSWER = 2
VARIANTS = [{'opts': [[(50, 3), (20, 2), (5, 2), (0.25, 2)], [(100, 1), (20, 4), (10, 1), (0.5, 1)], [(50, 2), (20, 4), (10, 1), (0.5, 1)], [(100, 1), (50, 1), (20, 2), (0.25, 2)]]}, {'opts': [[(100, 1), (20, 4), (10, 1), (0.5, 1)], [(50, 2), (20, 4), (10, 1), (0.5, 1)], [(100, 1), (50, 1), (20, 2), (0.25, 2)], [(100, 1), (50, 1), (20, 2), (0.25, 6)]]}, {'opts': [[(10, 3)], [(5, 6)], [(20, 1), (10, 1)], [(1, 31)]]}]


def solve(opts=[[(100, 1), (20, 4), (10, 1), (0.5, 1)], [(50, 3), (20, 2), (5, 2), (0.25, 2)], [(50, 2), (20, 4), (10, 1), (0.5, 1)], [(100, 1), (50, 1), (20, 2), (0.25, 2)]]):
    def total(m):
        return sum(Fraction(str(v)) * k for v, k in m)
    vals = [total(o) for o in opts]
    odd = [i + 1 for i, v in enumerate(vals) if vals.count(v) == 1]
    return odd[0] if len(odd) == 1 else None


def check(opts=[[(100, 1), (20, 4), (10, 1), (0.5, 1)], [(50, 3), (20, 2), (5, 2), (0.25, 2)], [(50, 2), (20, 4), (10, 1), (0.5, 1)], [(100, 1), (50, 1), (20, 2), (0.25, 2)]]):
    def satang(m):
        t = 0
        for v, k in m:
            for _ in range(k):
                t += round(v * 100)
        return t
    s = [satang(o) for o in opts]
    for i, x in enumerate(s):
        if sum(1 for j, y in enumerate(s) if j != i and y == x) == 0:
            return i + 1
    return None
