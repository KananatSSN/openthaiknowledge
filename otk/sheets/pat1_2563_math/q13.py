"""ข้อ 13 — D₇ is at position 0.7 · 7 = 4.9: b + 0.9(11 − b) = 10.8 gives b = 9; c − a = 8 and a + c = 16 give 4 and 12.
a² + b² + c² = 241.

``d7`` is the seventh decile. ``check`` searches ordered data on a grid of quarters."""
from fractions import Fraction

PARAMS = {'d7': Fraction(54, 5)}
ANSWER = 241
VARIANTS = [{'d7': Fraction(107, 10)}, {'d7': Fraction(109, 10)}, {'d7': Fraction(53, 5)}]


def solve(d7):
    b = 10 * (d7 - Fraction(99, 10))
    s = 48 - 23 - b
    a, c = (s - 8) / 2, (s + 8) / 2
    return a * a + b * b + c * c if a <= 5 and 7 <= b <= 11 <= c else None


def check(d7):
    found = set()
    for i in range(1, 21):
        a = Fraction(i, 4)
        c = a + 8
        for j in range(28, 45):
            data = [a, 5, 7, Fraction(j, 4), 11, c]
            pos = Fraction(7 * (len(data) + 1), 10)
            k = int(pos)
            if data == sorted(data) and sum(data) == 48 and data[k - 1] + (pos - k) * (data[k] - data[k - 1]) == d7:
                found.add(a * a + data[3] ** 2 + c * c)
    return found.pop() if len(found) == 1 else None
