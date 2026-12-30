"""ข้อ 13 — China beat Iran 1–0 and lost 0–2 to Thailand, and Iran drew 0–0 with Thailand.

``check`` tries the winner over which China won; g is the number of goals of Iran."""
from itertools import product

PARAMS = {'g': 0}
ANSWER = 2
VARIANTS = [{'g': 1}]


def solve(g=0):
    found = set()
    for ic, ci, it, ti, ct, tc in product(range(5), repeat=6):      # goals of the first team against the second
        if (ic == ci) + (it == ti) == 1 and ic + it == g and (ci > ic) + (ct > tc) == 1 and ci + ct == 1 and ic + tc == 2:
            found.add((ci + ti, (ci == ic) + (ct == tc), (ti > it) + (tc > ct)))
    return sum(found.pop()) if len(found) == 1 else None


def check(g=0):
    # China scored one goal in all, so it won 1-0 and lost the other match 0-2
    sums = []
    for beaten in ('Iran', 'Thailand'):
        if beaten == 'Iran':
            goals = g                         # Iran's draw was against Thailand, g to g
            sums.append(1 + goals + 0 + 1)
        elif g >= 2:                          # Iran beat China 2-0 and drew with Thailand
            sums.append(g - 2 + 0 + 0)
    return sums[0] if len(sums) == 1 else None

