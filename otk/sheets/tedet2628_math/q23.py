"""ข้อ 23 — A is less than half of B, so C is more than half. The answer is the option number.

``check`` tries sizes; h tells whether A stays under the half and o lists the options."""
from fractions import Fraction

PARAMS = {'h': True, 'o': ('BAC', 'BCA', 'CAB', 'CBA', 'ABC')}
ANSWER = 2
VARIANTS = [{'h': False, 'o': ('BAC', 'BCA', 'CAB', 'CBA', 'ABC')}]


def solve(h=True, o=('BAC', 'BCA', 'CAB', 'CBA', 'ABC')):
    b = Fraction(1)
    a = Fraction(2, 5) if h else Fraction(3, 5)
    size = {'A': a, 'B': b, 'C': b - a}
    return o.index(''.join(sorted('ABC', key=size.get, reverse=True))) + 1


def check(h=True, o=('BAC', 'BCA', 'CAB', 'CBA', 'ABC')):
    found = set()
    for b in range(3, 40):
        for a in range(1, b):
            if 2 * a != b and (2 * a < b) == h:
                c = b - a
                found |= {k for k, w in enumerate(o, 1) if {'A': a, 'B': b, 'C': c}[w[0]] > {'A': a, 'B': b, 'C': c}[w[1]] > {'A': a, 'B': b, 'C': c}[w[2]]}
    return found.pop() if len(found) == 1 else None

