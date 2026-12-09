"""ข้อ 32 — each top is left × right − 2: x = (148 + 2)/15 = 10 and y = 12·11 − 2 = 130; the difference is 120.

The answer is |x − y|. ``check`` finds the rule's constant from the known figures first."""

from fractions import Fraction

PARAMS = {'known': ((100, 17, 6), (126, 16, 8), (141, 11, 13)), 'fx': (148, 15), 'fy': (12, 11)}
ANSWER = 120
VARIANTS = [{'fx': (168, 17)}, {'fy': (13, 11)}, {'known': ((101, 17, 6), (127, 16, 8), (142, 11, 13)), 'fx': (149, 15)}]


def solve(known=((100, 17, 6), (126, 16, 8), (141, 11, 13)), fx=(148, 15), fy=(12, 11)):
    c = known[0][1] * known[0][2] - known[0][0]
    x = Fraction(fx[0] + c, fx[1])
    y = fy[0] * fy[1] - c
    v = abs(x - y)
    return int(v) if v.denominator == 1 else float(v)


def check(known=((100, 17, 6), (126, 16, 8), (141, 11, 13)), fx=(148, 15), fy=(12, 11)):
    cs = {l_ * r - t for t, l_, r in known}
    assert len(cs) == 1
    c = cs.pop()
    x = next(x for x in range(0, 1000) if fx[1] * x - c == fx[0])
    y = fy[0] * fy[1] - c
    return abs(x - y)
