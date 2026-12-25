"""ข้อ 22 — Q₁ is at position 5.25 and D₆ at 12.6, so 7.35d = 14.7 and d = 2. Q₃ − Q₁ spans 10.5 places: half of 21 is 10.50.

There are n values. ``check`` finds the first term and d from trial lists by reading positions."""
from fractions import Fraction

PARAMS = {'n': 20, 'q1': Fraction(47, 2), 'd6': Fraction(191, 5)}
ANSWER = Fraction(21, 2)
VARIANTS = [{'d6': 31}, {'n': 15}, {'n': 27, 'q1': 10, 'd6': 45}]


def solve(n, q1, d6):
    d = (d6 - q1) / ((n + 1) * Fraction(7, 20))          # 6/10 − 1/4
    return Fraction(n + 1, 4) * d


def check(n, q1, d6):
    def at(data, share):
        pos = share * (n + 1)
        k = int(pos)
        return data[k - 1] + (pos - k) * (data[k] - data[k - 1]) if pos != k else data[k - 1]
    row = lambda a, d: [a + i * d for i in range(n)]
    lo, up, top = Fraction(1, 4), Fraction(6, 10), Fraction(3, 4)
    base = row(0, 1)
    d = Fraction(d6 - q1) / (at(base, up) - at(base, lo))
    data = row(q1 - at(row(0, d), lo), d)
    assert at(data, lo) == q1 and at(data, up) == d6
    return (at(data, top) - at(data, lo)) / 2
