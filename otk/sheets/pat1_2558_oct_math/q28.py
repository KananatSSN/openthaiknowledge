"""ข้อ 28 — subtracting neighbours: a = c + 9, e = c + 3, b = c + 10, d = c + 14. c + e < b + d (ก); e < b, so ข is wrong;
a + d = 2c + 23 > b + c (ค is wrong): only ก.

``add`` are the numbers added to the five sums. ``check`` solves for the five unknowns for several common values."""
from fractions import Fraction

PARAMS = {'add': (-4, 5, 1, -2, 3)}
ANSWER = 'ก'
VARIANTS = [{'add': (0, 0, 0, 0, 0)}, {'add': (-3, 1, 5, 2, 6)}, {'add': (9, 1, 2, 3, 7)}]


def solve(add):
    p, q, r, s, t = add
    a, c, e = q - p, 0, r - s                            # everything measured from c
    b = e + t - p
    d = a + t - s
    return ('ก' if c + e < b + d else '') + ('ข' if c < b < e < d else '') + ('ค' if a + d < b + c else '') or 'ไม่มี'


def check(add):
    seen = set()
    for k in (60, 75, 100):
        ab, bc, cd, de, ea = (Fraction(k - v) for v in add)
        a = (ab - bc + cd - de + ea) / 2
        b, e = ab - a, ea - a
        c = bc - b
        d = cd - c
        assert d + e == de and min(a, b, c, d, e) > 0
        facts = (c + e < b + d, c < b < e < d, a + d < b + c)
        seen.add(''.join(n for n, f in zip('กขค', facts) if f) or 'ไม่มี')
    return seen.pop() if len(seen) == 1 else None
