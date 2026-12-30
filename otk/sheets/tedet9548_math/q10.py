"""ข้อ 10 — 10.243 is the smallest. The answer is the option number.

``check`` puts the cards in all orders; o lists the cards already used."""
from itertools import permutations

PARAMS = {'o': ['_2.___', '__._4_', '_1.___', '__.3__', '__._0_']}
ANSWER = 2
VARIANTS = [{'o': ['__._4_', '_1.___', '__.3__', '__._0_', '_2.___']}]


def solve(o=['_2.___', '__._4_', '_1.___', '__.3__', '__._0_']):
    fits = lambda s: min(p for p in permutations('01234') if p[0] != '0' and p[4] != '0' and all(c in ('_', d) for c, d in zip(s.replace('.', ''), p)))
    best = [fits(s) for s in o]
    return best.index(min(best)) + 1


def check(o=['_2.___', '__._4_', '_1.___', '__.3__', '__._0_']):
    for n in range(10000, 44000):
        d = str(n)
        if sorted(d) == list('01234') and d[4] != '0':
            for k, s in enumerate(o, 1):
                s = s.replace('.', '')
                if all(s[i] == '_' or s[i] == d[i] for i in range(5)):
                    return k

