"""ข้อ 26 — S₅/S∞ = 1 − r⁵ = 211/243, so r = 2/3 and a₁ = 27 · (1/3) = 9. Σ|aᵢ − x| over 11 values is least at their median, the
6th term 9 · (2/3)⁵ = 32/27.

The answer is the minimising x. ``check`` scans x and keeps the least sum."""

from fractions import Fraction

PARAMS = {'s5': Fraction(211, 9), 'sinf': 27, 'n': 11}
ANSWER = Fraction(32, 27)
VARIANTS = [{'n': 7}, {'s5': Fraction(1023, 32), 'sinf': 32, 'n': 9}, {'s5': Fraction(781, 125), 'sinf': Fraction(25, 4), 'n': 5}]


def _terms(s5, sinf, n):
    q = 1 - Fraction(s5) / sinf                       # r⁵
    r = next(Fraction(p, t) for t in range(1, 50) for p in range(1, t) if Fraction(p, t) ** 5 == q)
    a = sinf * (1 - r)
    return [a * r ** i for i in range(n)]


def solve(s5=Fraction(211, 9), sinf=27, n=11):
    t = sorted(_terms(s5, sinf, n))
    return t[n // 2]


def check(s5=Fraction(211, 9), sinf=27, n=11):
    t = _terms(s5, sinf, n)
    cost = lambda x: sum(abs(v - x) for v in t)
    return min(t, key=cost)                           # piecewise linear: the minimum is at a data value
