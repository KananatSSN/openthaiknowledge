"""ข้อ 34 — Q₁ stands at place (n + 1)/4 = 6.5, so 5.5 steps make 31 − 20; the distances from the middle term average 2d(1 + … + 12)/25.

``check`` writes the 25 numbers out."""
from fractions import Fraction as F

PARAMS = {'first': 20, 'q1': 31, 'n': 25}
ANSWER = 12.48
VARIANTS = [{'q1': 42}, {'n': 21, 'q1': 29}]


def solve(first=20, q1=31, n=25):
    d = (q1 - first) / (F(n + 1, 4) - 1)
    h = (n - 1) // 2
    return d * h * (h + 1) / n


def check(first=20, q1=31, n=25):
    for k in range(1, 400):
        data = [first + F(k * i, 4) for i in range(n)]
        place = F(n + 1, 4) - 1
        i = place.numerator // place.denominator
        if data[i] + (place - i) * (data[i + 1] - data[i]) == q1:
            m = sum(data) / n
            return sum(abs(x - m) for x in data) / n
