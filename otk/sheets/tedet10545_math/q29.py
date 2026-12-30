"""ข้อ 29 — Screen 5 is on in all 4 cases.

``check`` argues from the case that a screen is off; n is the number of screens that are on."""
from itertools import product
from itertools import combinations

PARAMS = {'n': 3}
ANSWER = 5
VARIANTS = [{'n': 4}]


def solve(n=3):
    states = []
    for s in product((0, 1), repeat=5):
        a, b, c, d, e = s
        if sum(s) == n and not (not a and b) and not ((a or c) and not e) and not (b and d + e != 1):
            states.append(s)
    always = [k + 1 for k in range(5) if states and all(s[k] for s in states)]
    return int(''.join(map(str, always)))


def check(n=3):
    on = []
    for k in range(1, 6):
        off = 0
        for s in combinations(range(1, 6), n):
            good = (1 in s or 2 not in s) and (5 in s or not {1, 3} & set(s)) and (2 not in s or len({4, 5} & set(s)) == 1)
            off += good and k not in s
        if not off:
            on.append(k)
    return sum(d * 10 ** i for i, d in enumerate(reversed(on)))

