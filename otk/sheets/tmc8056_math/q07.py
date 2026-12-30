"""ข้อ 7 — x + y = 43 and 2x − y = 1 give x = 44/3, y = 85/3; the two middle numbers are 18 and 21: 19.5.

``check`` searches x in thirds; mean is the mean 20."""
from fractions import Fraction

PARAMS = {'mean': 20}
ANSWER = 19.5
VARIANTS = [{'mean': 23}]


def solve(mean=20):
    x = Fraction(10 * mean - 157 + 1, 3)
    data = sorted([11, 17, 22, 22, 11, 21, 18, 35, x, 2 * x - 1])
    return float((data[4] + data[5]) / 2)


def check(mean=20):
    for k in range(-300, 301):
        x = Fraction(k, 3)
        data = [11, 17, 22, x, 22, 11, 2 * x - 1, 21, 18, 35]
        if sum(data) == 10 * mean:
            # middle values by counting how many are smaller
            low = max(v for v in data if sum(w < v for w in data) <= 4)
            high = min(v for v in data if sum(w > v for w in data) <= 4)
            return float((low + high) / 2)
    return None
