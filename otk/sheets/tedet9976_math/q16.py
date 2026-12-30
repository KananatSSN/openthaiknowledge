"""ข้อ 16 — England has 99 and Thailand 70. The answer is the option number.

``check`` tries the numbers; o lists the countries."""
from fractions import Fraction

PARAMS = {'o': ['Italy', 'Korea', 'Thailand', 'England', 'Brazil']}
ANSWER = 2
VARIANTS = [{'o': ['Korea', 'Thailand', 'England', 'Brazil', 'Italy']}]


def solve(o=['Italy', 'Korea', 'Thailand', 'England', 'Brazil']):
    kg = {'Italy': 56, 'Korea': 88, 'Brazil': 52}
    rest = 365 - sum(kg.values())
    kg['England'] = Fraction(rest + 29, 2)
    kg['Thailand'] = rest - kg['England']
    return o.index(sorted(kg, key=kg.get)[-2]) + 1


def check(o=['Italy', 'Korea', 'Thailand', 'England', 'Brazil']):
    for thailand in range(366):
        kg = {'Italy': 56, 'Korea': 88, 'Thailand': thailand, 'England': thailand + 29, 'Brazil': 52}
        if sum(kg.values()) == 365:
            return next(k for k, c in enumerate(o, 1) if sum(x > kg[c] for x in kg.values()) == 1)

