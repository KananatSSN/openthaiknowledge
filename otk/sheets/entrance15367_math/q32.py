"""ข้อ 32 — ก two rows of 5 give 5!5!; ข the tables differ, so 2 · 5!5!.

``check`` builds up smaller groups the same way: the rule is counted for 3 and 3, 4 and 4."""
from itertools import permutations
from math import factorial

PARAMS = {'times': 1}                           # ข claims times · 5!5!
ANSWER = 'ก'
VARIANTS = [{'times': 2}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(times=1):
    return _label(True, times == 2)


def check(times=1):
    first = second = True
    for n in (3, 4):
        rows = sum(1 for _ in permutations(range(n))) ** 2
        first = first and rows == factorial(n) ** 2
        # seats at two marked tables; seatings that differ by a turn of a table are one
        seen = set()
        for table in (0, 1):
            for p in permutations(range(n)):
                for q in permutations(range(n)):
                    i, j = p.index(0), q.index(0)
                    seen.add((table, p[i:] + p[:i], q[j:] + q[:j]))
        second = second and len(seen) == times * factorial(n - 1) ** 2
    return _label(first, second)
