"""ข้อ 15 — 15 birds and 9 insects. The answer is the option number.

``check`` tries the number of insects; o lists the options with B birds, M mammals, I insects, A amphibians."""
from fractions import Fraction

PARAMS = {'o': ['MBAI', 'MIBA', 'BIMA', 'BMIA', 'IBMA']}
ANSWER = 4
VARIANTS = [{'o': ['MIBA', 'BIMA', 'BMIA', 'IBMA', 'MBAI']}]


def solve(o=['MBAI', 'MIBA', 'BIMA', 'BMIA', 'IBMA']):
    insects = Fraction(39 - 14 - 1 - 6, 2)
    n = {'M': 14, 'A': 1, 'I': insects, 'B': insects + 6}
    return o.index(''.join(sorted(n, key=n.get, reverse=True))) + 1


def check(o=['MBAI', 'MIBA', 'BIMA', 'BMIA', 'IBMA']):
    i = next(x for x in range(40) if 14 + 1 + x + (x + 6) == 39)
    n = dict(M=14, A=1, I=i, B=i + 6)
    return next(k for k, t in enumerate(o, 1) if n[t[0]] > n[t[1]] > n[t[2]] > n[t[3]])

