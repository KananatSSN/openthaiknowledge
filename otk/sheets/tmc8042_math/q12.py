"""ข้อ 12 — 125, 125, 130, x, y with x + y = 264 and 130 < x < y: 131 and 133, so (125 + 133)/2 = 129.

``check`` searches the data; total is five times the mean."""
from itertools import combinations_with_replacement

PARAMS = {'total': 644}
ANSWER = 129
VARIANTS = [{'total': 646}]


def solve(total=644):
    rest = total - 380
    pairs = [(x, rest - x) for x in range(131, rest // 2 + 1) if x < rest - x]
    return (125 + pairs[0][1]) / 2 if len(pairs) == 1 else 'หาไม่ได้'


def check(total=644):
    found = set()
    for d in combinations_with_replacement(range(115, 141), 5):
        if d[2] == 130 and sum(d) == total:
            most = max(d.count(v) for v in d)
            if {v for v in d if d.count(v) == most} == {125}:
                found.add((d[0] + d[4]) / 2)
    return found.pop() if len(found) == 1 else 'หาไม่ได้'
