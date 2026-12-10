"""ข้อ 21 — the dolls cost 720, 760 and 684; all three (2164) are over 1500, and of the pairs bear + rabbit (1480) leaves the least change
(option 1).

The answer is the option. ``opts`` are the doll sets (0 bear, 1 rabbit, 2 elephant). ``check`` tries every set."""

from fractions import Fraction

PARAMS = {'tags': ((800, 10), (950, 20), (720, 5)), 'money': 1500}
ANSWER = 1
VARIANTS = [{'money': 1460}, {'money': 2200}, {'tags': ((800, 10), (950, 30), (720, 5))}]


def solve(tags=((800, 10), (950, 20), (720, 5)), money=1500):
    from itertools import combinations
    price = [Fraction(t * (100 - d), 100) for t, d in tags]
    opts = [(0, 1), (0, 2), (1, 2), (0, 1, 2)]
    ok = [o for o in opts if sum(price[i] for i in o) <= money]
    if not ok:
        return None
    k = max(len(o) for o in ok)
    best = min((o for o in ok if len(o) == k), key=lambda o: money - sum(price[i] for i in o))
    del combinations
    return opts.index(best) + 1


def check(tags=((800, 10), (950, 20), (720, 5)), money=1500):
    from itertools import combinations
    price = [t * (1 - d / 100) for t, d in tags]
    opts = [(0, 1), (0, 2), (1, 2), (0, 1, 2)]
    sets = [c for r in (2, 3) for c in combinations(range(3), r) if sum(price[i] for i in c) <= money + 1e-9]
    if not sets:
        return None
    best = sorted(sets, key=lambda c: (-len(c), money - sum(price[i] for i in c)))[0]
    return opts.index(best) + 1
