"""ข้อ 20 — 97,541 and 86,320. The answer is the option number.

``check`` tries every share of the cards; o lists the differences."""
from itertools import combinations, permutations

PARAMS = {'o': [11229, 11227, 11225, 11223, 11221]}
ANSWER = 5
VARIANTS = [{'o': [11227, 11225, 11223, 11221, 11229]}]


def solve(o=[11229, 11227, 11225, 11223, 11221]):
    a = sorted(set('9754') | set('1457'), reverse=True)
    b = sorted(set('0123456789') - set(a), reverse=True)
    return o.index(int(''.join(a)) - int(''.join(b))) + 1


def check(o=[11229, 11227, 11225, 11223, 11221]):
    gaps = set()
    for c in combinations(range(10), 5):
        four = [1000 * p + 100 * q + 10 * r + s for p, q, r, s in permutations(c, 4) if p]
        if max(four) == 9754 and min(four) == 1457:
            rest = [x for x in range(10) if x not in c]
            gaps.add(sum((x - y) * 10 ** k for k, (x, y) in enumerate(zip(c, rest))))
    return next(k for k, x in enumerate(o, 1) if x in gaps) if len(gaps) == 1 else None

