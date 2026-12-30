"""ข้อ 24 — Computer, Thai and art need three periods, and three are enough.

``check`` tries all timetables; t lists the pupils of each subject."""
from itertools import product

PARAMS = {'t': ('AC', 'BC', 'AD', 'DE', 'DE')}
ANSWER = 3
VARIANTS = [{'t': ('AC', 'BC', 'AD', 'DE', 'E')}]


def solve(t=('AC', 'BC', 'AD', 'DE', 'DE')):
    def periods(rest):                           # give one period to subjects without a common pupil
        if not rest:
            return 0
        best = len(rest)
        first, others = rest[0], rest[1:]
        def grow(group, pool, out):
            nonlocal best
            if not pool:
                best = min(best, 1 + periods(out))
                return
            s = pool[0]
            if all(not set(s) & set(g) for g in group):
                grow(group + [s], pool[1:], out)
            grow(group, pool[1:], out + [s])
        grow([first], others, [])
        return best
    return periods(list(t))


def check(t=('AC', 'BC', 'AD', 'DE', 'DE')):
    n = len(t)
    for k in range(1, n + 1):
        for plan in product(range(k), repeat=n):
            if all(plan[i] != plan[j] or not set(t[i]) & set(t[j]) for i in range(n) for j in range(i)):
                return k
    return None

