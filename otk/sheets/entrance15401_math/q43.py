"""ข้อ 43 — 1 is what a frequency table is for. 2: the class "> 70" has no middle, so there is no mean; 3: the prices rise every year,
and 5.50 describes none of them; 4: 63 + 1 = 64; 5: the wider curve is the lower one.

``check`` tests 2, 4 and 5 by numbers and takes 1 and 3 from the textbook's rules."""
from math import exp, pi, sqrt

PARAMS = {'z': 0.1}                             # the standard mark in statement 4
ANSWER = '1'
VARIANTS = [{'z': 1.7}]


def solve(z=0.1):
    return '1, 4' if round(63 + 10 * z, 9) == 80 else '1'


def check(z=0.1):
    table = [(30.5, 40.5, 2), (40.5, 50.5, 3), (50.5, 60.5, 5), (60.5, 70.5, 4), (70.5, None, 1)]
    two = all(b is not None for a, b, f in table)
    four = abs((80 - 63) / 10 - z) < 1e-9

    def top(s):
        return max(exp(-(x / s) ** 2 / 2) / (s * sqrt(2 * pi)) for x in (k / 10 for k in range(-50, 51)))
    price = (4, 5, 6, 7)
    three = sorted(price) != list(price)        # a series that rises steadily is not summed up by its mean
    return ', '.join(str(i) for i, v in enumerate((True, two, three, four, top(3) > top(1)), 1) if v)
