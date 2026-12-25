"""ข้อ 27 — a + b + 4 = 0 and 5a + b = 0, so a = 1, b = −5 and a − b = 6.

The 4 is ``c``. ``check`` divides by (x − 1)² twice."""
from fractions import Fraction

PARAMS = {'c': 4}
ANSWER = 6
VARIANTS = [{'c': 8}, {'c': 1}, {'c': -12}]


def solve(c):
    return Fraction(6 * c, 4)


def check(c):
    def rest(a, b):                                       # both remainders of synthetic division by x − 1
        row, out = [a, 0, 0, 0, b, c], []
        for _ in range(2):
            for i in range(1, len(row)):
                row[i] += row[i - 1]
            out.append(row.pop())
        return out
    zero, da, db = rest(0, 0), rest(1, 0), rest(0, 1)
    (p, q), (r, s) = [(da[i] - zero[i], db[i] - zero[i]) for i in (0, 1)]
    d = p * s - q * r
    a, b = Fraction(-zero[0] * s + q * zero[1], d), Fraction(-p * zero[1] + r * zero[0], d)
    assert rest(a, b) == [0, 0]
    return a - b
