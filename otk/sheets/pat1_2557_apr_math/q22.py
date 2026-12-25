"""ข้อ 22 — x̄ = 1.5, ȳ = 0.8, a = −0.6/5 = −0.12 and b = 0.98 = a + 1.1 (ก); y(8) = 0.98 − 0.96 = 0.02 (ข): both are right.

``ys`` are in tenths and ``claims`` are the 1.1 and 0.02. ``check`` minimises the squared errors by nested search."""
from fractions import Fraction

PARAMS = {'ys': (10, 8, 8, 6), 'claims': ('1.1', '0.02')}
ANSWER = 'กข'
VARIANTS = [{'claims': ('1.1', '0.2')}, {'claims': ('0.86', '0.02')}, {'ys': (12, 9, 7, 4)}]


def solve(ys, claims):
    a = Fraction(-3 * ys[0] - ys[1] + ys[2] + 3 * ys[3], 100)
    b = Fraction(sum(ys), 40) - a * Fraction(3, 2)
    facts = (b - a, 8 * a + b)
    return ''.join(n for n, f, c in zip('กข', facts, claims) if f == Fraction(c)) or 'ไม่มี'


def check(ys, claims):
    def least(h, lo, hi):
        for _ in range(80):
            p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (lo, q) if h(p) < h(q) else (p, hi)
        return (lo + hi) / 2
    error = lambda a, b: sum((y / 10 - a * x - b) ** 2 for x, y in enumerate(ys))
    best = lambda a: least(lambda b: error(a, b), -10.0, 10.0)
    a = least(lambda a: error(a, best(a)), -5.0, 5.0)
    facts = (best(a) - a, 8 * a + best(a))
    return ''.join(n for n, f, c in zip('กข', facts, claims) if abs(f - float(c)) < 1e-5) or 'ไม่มี'
