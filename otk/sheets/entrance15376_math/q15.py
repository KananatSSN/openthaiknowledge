"""ข้อ 15 — ก holds exactly on {−1, 0, 1, 3} and ข needs 2 or −2, so look for a universe with an outsider but without ±2.

``check`` puts every member into both statements."""
from math import sqrt

PARAMS = {'want': (False, False)}
ANSWER = '3'
VARIANTS = [{'want': (True, False)}, {'want': (False, True)}]
_U = ((-2, 0, 1, 2), (-1, 0, 1, 3), (-3, -1, 0, 1), (-1, 0, 2, 3))


def solve(want=(False, False)):
    return ', '.join(str(i) for i, u in enumerate(_U, 1)
                     if (set(u) <= {-1, 0, 1, 3}, bool({2, -2} & set(u))) == want) or 'ไม่มี'


def check(want=(False, False)):
    out = []
    for i, u in enumerate(_U, 1):
        first = all((x * x - 1) * (x * x - 3 * x) == 0 for x in u)
        second = any(sqrt(abs(x) + 2) == 2 for x in u)
        out += [str(i)] * ((first, second) == want)
    return ', '.join(out) or 'ไม่มี'
