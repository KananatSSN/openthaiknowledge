"""ข้อ 13 — P(−2) = 2 gives b = 2a − 4. A rational root divides 2; with a, b > 0 only −1 can work, and
P(−1) = 0 gives a − b = −1, so a = 5, b = 6 and a + b = 11.

The answer is a + b (None unless one pair fits). ``solve`` pairs the remainder condition with each
candidate root; ``check`` searches a and b."""

from fractions import Fraction

PARAMS = {'const': 2, 'div': -2, 'rem': 2}
ANSWER = 11
VARIANTS = [{'rem': 6}, {'div': -3, 'rem': 5}, {'const': 4, 'rem': -10}]


def solve(const=2, div=-2, rem=2):
    found = set()
    roots = [s * d for d in range(1, abs(const) + 1) if const % d == 0 for s in (1, -1)]
    for r in roots:
        # a r² + b r = −r³ − const  and  a div² + b div = rem − div³ − const
        m = [[r * r, r, -r ** 3 - const], [div * div, div, rem - div ** 3 - const]]
        det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
        if det == 0:
            continue
        a = Fraction(m[0][2] * m[1][1] - m[0][1] * m[1][2], det)
        b = Fraction(m[0][0] * m[1][2] - m[0][2] * m[1][0], det)
        if a.denominator == b.denominator == 1 and a > 0 and b > 0:
            found.add(int(a + b))
    return found.pop() if len(found) == 1 else None


def check(const=2, div=-2, rem=2):
    found = set()
    roots = [s * d for d in range(1, abs(const) + 1) if const % d == 0 for s in (1, -1)]
    for a in range(1, 200):
        for b in range(1, 200):
            P = lambda x: x ** 3 + a * x * x + b * x + const
            if P(div) == rem and any(P(r) == 0 for r in roots):
                found.add(a + b)
    return found.pop() if len(found) == 1 else None
