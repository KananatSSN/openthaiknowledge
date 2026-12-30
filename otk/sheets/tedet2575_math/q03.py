"""ข้อ 3 — 15, 14.4, 11.7 and 4.5 metres. The answer is the option number.

``check`` sorts the lengths; p is the 60 percent."""
from fractions import Fraction

PARAMS = {'p': 60}
ANSWER = 3
VARIANTS = [{'p': 80}]


def solve(p=60):
    C = 15.0
    D = 4.5
    A = p * (C + D) / 100
    B = 2 * (A - D)
    order = ''.join(sorted('ABCD', key=lambda s: -{'A': A, 'B': B, 'C': C, 'D': D}[s]))
    return {'ABCD': 1, 'BACD': 2, 'CBAD': 3, 'CBDA': 4, 'BCAD': 5}.get(order)


def check(p=60):
    C = Fraction(250 * 6, 100)
    D = C * 3 / 10
    A = (C + D) * p / 100
    L = {'A': A, 'B': abs(A + A - D - D), 'C': C, 'D': D}
    ok = [k for k, o in enumerate(('ABCD', 'BACD', 'CBAD', 'CBDA', 'BCAD'), 1) if all(L[x] > L[y] for x, y in zip(o, o[1:]))]
    return ok[0] if len(ok) == 1 else None

