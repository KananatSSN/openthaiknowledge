"""ข้อ 39 — for a > 4: (48 + a)/7 = 12 − 4 gives a = 8, the median; for a < 4 there is none.

``check`` tests eighths."""
from fractions import Fraction as F

PARAMS = {'top': 15}
ANSWER = '4'
VARIANTS = [{'top': 13}]


def _pick(vals, top):
    if len(vals) == 2:
        return {F(62, 3): '1', F(25, 2): '2'}.get(sum(vals), 'ไม่มี')
    a, = vals
    return '4' if sorted([2, 4, 6, 9, 12, top, a])[3] == a else '3'


def solve(top=15):
    s = 33 + top
    first, second = F(84 - s, 8), 56 - s        # Q₁ = a, or Q₁ = 4
    return _pick([v for v, ok in ((first, 2 < first < 4), (second, 4 < second < 12)) if ok], top)


def check(top=15):
    out = []
    for a in (F(k, 8) for k in range(17, 96)):
        d = sorted([9, 6, top, a, 2, 4, 12])
        if len(set(d)) == 7 and F(sum(d), 7) == 2 * (d[5] - d[1]) / 2:
            out.append(a)
    return _pick(out, top)
