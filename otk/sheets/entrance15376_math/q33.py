"""ข้อ 33 — 65.5 and 75.5 are class boundaries: 4 + x = n/4 and 4 + x + y = n/2 with 20 above the middle, so n = 40, x = 6; Q₃ is at 85.5.

``check`` tries x and y and reads the quartiles from the table."""
from fractions import Fraction as F

PARAMS = {'f1': 4, 'top': (10, 7, 3), 'q1': 65.5, 'med': 75.5}
ANSWER = 10
VARIANTS = [{'top': (5, 10, 5)}, {'top': (12, 6, 2)}]


def solve(f1=4, top=(10, 7, 3), q1=65.5, med=75.5):
    n = 2 * sum(top)
    need, i = F(n, 4), 0                # a quarter of n lies between the median and Q₃
    while need > top[i]:
        need -= top[i]
        i += 1
    return (med + 10 * i + 10 * need / top[i] - q1) / 2


def check(f1=4, top=(10, 7, 3), q1=65.5, med=75.5):
    def place(freq, part):
        need, at = sum(freq) * part, 45.5
        for f in freq:
            if need <= f:
                return at + 10 * need / f
            need, at = need - f, at + 10
    for x in range(1, 60):
        for y in range(1, 60):
            freq = (f1, x, y, *top)
            if place(freq, 0.25) == q1 and place(freq, 0.5) == med:
                return (place(freq, 0.75) - q1) / 2
