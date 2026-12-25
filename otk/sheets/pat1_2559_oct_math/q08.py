"""ข้อ 8 — f(1 − s) − f(1 + s) = 2s(3 − s²) > 0 for 0 < s < 1 (ก); x²(x − 3) < 0 for x < 0 (ข); f′(x) = 3x(x − 2) (ค).
All three hold.

f(x) = x³ − px² + c; ``top`` is the 4 in ข and ``at`` the 2 in ค. ``check`` samples f."""
from fractions import Fraction

PARAMS = {'p': 3, 'c': 4, 'top': 4, 'at': 2}
ANSWER = 'กขค'
VARIANTS = [{'top': 3}, {'p': -3}, {'at': 0}, {'p': Fraction(3, 2), 'at': 1}]


def solve(p, c, top, at):
    a = p >= 2                                           # f(1 − s) − f(1 + s) = 2s(2p − 3 − s²)
    b = c <= top if p >= 0 else c - Fraction(4 * p ** 3, 27) < top
    low = max(0, Fraction(2 * p) / 3)
    return ''.join(n for n, t in zip('กขค', (a, b, at == low)) if t) or 'ไม่มี'


def check(p, c, top, at):
    f = lambda x: x ** 3 - p * x * x + c
    a = all(f(Fraction(k, 60)) > f(2 - Fraction(k, 60)) for k in range(1, 60))
    b = all(f(Fraction(-k, 60)) < top for k in range(1, 600))
    h = Fraction(1, 1000)
    d = f(at + h) > f(at) < f(at - h)
    return ''.join(n for n, t in zip('กขค', (a, b, d)) if t) or 'ไม่มี'
