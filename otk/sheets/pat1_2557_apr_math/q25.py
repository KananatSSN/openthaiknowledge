"""ข้อ 25 — in order: 28 30 32 35 40 42 45 48 50 65. D₇ is at 7.7: 47.1, M = 41, difference 6.1, not 6.5. Q₁ = 31.5, Q₃ = 48.5, half the
difference is 8.5, not 8.6. Both are wrong.

``claims`` are 6.5 and 8.6. ``check`` finds each position by bisection along the broken line through the ordered data."""
from fractions import Fraction

PARAMS = {'data': (30, 32, 28, 35, 42, 45, 40, 48, 50, 65), 'claims': ('6.5', '8.6')}
ANSWER = 'ไม่มี'
VARIANTS = [{'claims': ('6.1', '8.6')}, {'claims': ('6.1', '8.5')},
            {'data': (1, 2, 3, 4, 5, 6, 7, 8, 9, 10), 'claims': ('2.2', '3')}]


def solve(data, claims):
    row = sorted(data)

    def at(share):
        pos = share * (len(row) + 1)
        k = int(pos)
        return row[k - 1] + (pos - k) * (row[k] - row[k - 1])
    facts = (at(Fraction(7, 10)) - at(Fraction(1, 2)), (at(Fraction(3, 4)) - at(Fraction(1, 4))) / 2)
    return ''.join(n for n, f, c in zip('กข', facts, claims) if f == Fraction(c)) or 'ไม่มี'


def check(data, claims):
    row = sorted(data)

    def place(x):                                        # the position of x, counted from 1
        return 1 + sum(min(1.0, max(0.0, (x - a) / (b - a))) for a, b in zip(row, row[1:]))

    def at(share):
        lo, hi = float(row[0]), float(row[-1])
        for _ in range(100):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if place(x) < share * (len(row) + 1) else (lo, x)
        return lo
    facts = (at(0.7) - at(0.5), (at(0.75) - at(0.25)) / 2)
    return ''.join(n for n, f, c in zip('กข', facts, claims) if abs(f - float(c)) < 1e-6) or 'ไม่มี'
