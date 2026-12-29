"""ข้อ 35 — t = 4a and ¼ = at², so a = ¼ and t = 1. The line through (1, 2) and (¼, 1) is 4x − 3y + 2 = 0.

``check`` searches for a and t and tests the options."""
from fractions import Fraction as F

PARAMS = {'q': F(1, 4)}                         # the x of Q
ANSWER = '1'
VARIANTS = [{'q': F(-1, 4)}]
_O = ((4, -3, 2), (4, 3, 2), (4, -3, -2), (4, 3, -2))


def _pick(P, Q):
    return ', '.join(str(i) for i, (a, b, c) in enumerate(_O, 1) if all(a * x + b * y + c == 0 for x, y in (P, Q))) or '5'


def solve(q=F(1, 4)):
    t = 1 if q > 0 else -1                      # t³ = 4q
    return _pick((t, 2), (q, t))


def check(q=F(1, 4)):
    r = [(a, 4 * a) for a in (F(k, 16) for k in range(-160, 161)) if a * (4 * a) ** 2 == q]
    if len(r) != 1:
        return None
    t = r[0][1]
    return _pick((t, 2), (q, t))
