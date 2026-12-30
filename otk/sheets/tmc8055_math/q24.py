"""ข้อ 24 — a(r − p) = b(q − r), so a : b = (q − r)/(r − p) = (r − q)/(p − r).

``check`` mixes the two pieces and tests each option; p, q and r are the percentages."""
from fractions import Fraction

PARAMS = {'p': 20, 'q': 70, 'r': 40}
ANSWER = Fraction(3, 2)
VARIANTS = [{'p': 10, 'q': 90, 'r': 30}]


def solve(p=20, q=70, r=40):
    return Fraction(r - q, p - r)


def check(p=20, q=70, r=40):
    for a in range(1, 100):
        for b in range(1, 100):
            if a * p + b * q == r * (a + b):
                return Fraction(a, b)

