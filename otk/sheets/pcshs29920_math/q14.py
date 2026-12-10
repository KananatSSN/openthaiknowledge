"""ข้อ 2.4 — among a < b < c with abc = 60, only (2, 3, 10) gives 1/2 + 2/3 + 3/10 = 22/15: a + b + c = 15.

The answer is a + b + c. ``solve`` runs over divisor pairs; ``check`` over all triples up to the product."""

from fractions import Fraction

PARAMS = {'prod': 60, 't': (22, 15)}
ANSWER = 15
VARIANTS = [{'t': (43, 30)}, {'t': (7, 5)}, {'prod': 24, 't': (2, 1)}]


def solve(prod=60, t=(22, 15)):
    out = set()
    for a in range(1, prod + 1):
        if prod % a:
            continue
        for b in range(a + 1, prod + 1):
            if (prod // a) % b == 0:
                c = prod // a // b
                if c > b and Fraction(1, a) + Fraction(2, b) + Fraction(3, c) == Fraction(*t):
                    out.add(a + b + c)
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(prod=60, t=(22, 15)):
    out = set()
    for a in range(1, prod + 1):
        for b in range(a + 1, prod + 1):
            for c in range(b + 1, prod + 1):
                if a * b * c == prod and 15 * t[1] * (b * c + 2 * a * c + 3 * a * b) == 15 * t[0] * a * b * c:
                    out.add(a + b + c)
    return out.pop() if len(out) == 1 else tuple(sorted(out))
