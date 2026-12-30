"""ข้อ 3 — In ninetieths: 75, 100, 210 and 186, so สมพงษ์ is third.

``check`` counts who trained less; p is the 1 in 2 1/15."""
from fractions import Fraction

PARAMS = {'p': 1}
ANSWER = 'สมพงษ์'
VARIANTS = [{'p': 7}]


def solve(p=1):
    t = {'สมหญิง': 75, 'สมศรี': 100, 'สมพร': 210, 'สมพงษ์': 180 + 6 * p}
    return sorted(t, key=t.get)[2]


def check(p=1):
    t = {'สมหญิง': Fraction(5, 6), 'สมศรี': Fraction(10, 9), 'สมพร': Fraction(7, 3), 'สมพงษ์': 2 + Fraction(p, 15)}
    return next(a for a in t if sum(x < t[a] for x in t.values()) == 2)

