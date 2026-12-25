"""ข้อ 28 — g(0) = 0, so g(x) = x⁴ + 3x³ + 2x and f(x) = x³ + 3x² + 2: maximum f(−2) = 6 (ก), minimum f(0) = 2 (ข);
f′(1) + g′(1) = 9 + 15 = 24, not 12 (ค is wrong).

g′(x) = 4x³ + 3px² + q and ``claims`` are 6, 2 and 12. ``check`` integrates g′ numerically and finds the turning points of
g(x)/x by search."""
from fractions import Fraction

PARAMS = {'p': 3, 'q': 2, 'claims': (6, 2, 12)}
ANSWER = 'กข'
VARIANTS = [{'claims': (6, 2, 24)}, {'q': 5, 'claims': (9, 2, 27)}, {'p': 6, 'claims': (34, 2, 24)}]


def solve(p, q, claims):
    facts = (Fraction(4 * p ** 3, 27) + q, q, 3 + 2 * p + 4 + 3 * p + q)
    return ''.join(n for n, f, c in zip('กขค', facts, claims) if f == c) or 'ไม่มี'


def check(p, q, claims):
    d = lambda x: 4 * x ** 3 + 3 * p * x * x + q
    g = lambda x: x * (d(0) + 4 * d(x / 2) + d(x)) / 6   # Simpson, exact for a cubic
    f = lambda x: g(x) / x
    xs = [-3 * p + 0.00013 + k * 4 * p / 2000 for k in range(2001)]
    turn = {}
    for a, b, c in zip(xs, xs[1:], xs[2:]):
        for sign in (1, -1):
            if sign * f(b) >= sign * f(a) and sign * f(b) > sign * f(c):
                u, v = a, c
                for _ in range(80):
                    m, n = u + (v - u) / 3, v - (v - u) / 3
                    u, v = (m, v) if sign * f(m) < sign * f(n) else (u, n)
                turn[sign] = f((u + v) / 2)
    h = 1e-5
    rate = (f(1 + h) + g(1 + h) - f(1 - h) - g(1 - h)) / (2 * h)
    return ''.join(n for n, v, c in zip('กขค', (turn[1], turn[-1], rate), claims) if abs(v - c) < 1e-6) or 'ไม่มี'
