"""ข้อ 7 — 4% of 37.1 is about 1.5. The answer is the option number.

``check`` works in thousandths of the total; o lists the statements."""
from fractions import Fraction

PARAMS = {'o': ['largest', 'asia', 'three', 'africa', 'four']}
ANSWER = 4
VARIANTS = [{'o': ['asia', 'three', 'africa', 'four', 'largest']}]


def solve(o=['largest', 'asia', 'three', 'africa', 'four']):
    p = {'asia': 58, 'north': 16, 'europe': 14, 'africa': 4, 'south': 3, 'oceania': 1, 'central': 1, 'other': 3}
    say = {'largest': max(p, key=p.get) == 'asia', 'asia': round(Fraction(371 * p['asia'], 100)) == 215,
           'three': p['europe'] + p['north'] + p['asia'] == 88, 'africa': round(Fraction(371 * p['africa'], 100)) == 18,
           'four': p['africa'] + p['south'] + p['oceania'] + p['central'] == 9}
    return next(k for k, s in enumerate(o, 1) if not say[s])


def check(o=['largest', 'asia', 'three', 'africa', 'four']):
    share = [58, 16, 14, 4, 3, 1, 1, 3]
    assert sum(share) == 100
    wrong = []
    for name, claim, true in (('largest', 58, max(share)), ('asia', 21.5, 37.1 * 0.58), ('three', 88, sum(share[:3])), ('africa', 1.8, 37.1 * 0.04), ('four', 9, sum(share[3:7]))):
        if abs(claim - true) > 0.05:
            wrong.append(name)
    assert len(wrong) == 1
    return o.index(wrong[0]) + 1

