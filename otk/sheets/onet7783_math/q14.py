"""ข้อ 14 — Of 17 values Q₁ = 0 and Q₃ = 3.5; without the six zeros Q₁ = 1 and Q₃ = 4: 3.5 − 3 = 0.5.

Quartiles stand at r(n + 1)/4. ``check`` uses the statistics module."""
import statistics
from fractions import Fraction

DATA = (0, 0, 1, 5, 1, 0, 2, 4, 0, 6, 1, 0, 2, 0, 1, 4, 3)
PARAMS = {'data': DATA}
ANSWER = 0.5
VARIANTS = [{'data': (*DATA, 0, 0)}, {'data': (*DATA[:9], 9, *DATA[10:], 8)}, {'data': (*DATA, 7, 7, 8)}]


def solve(data=DATA):
    def iqr(d):
        s = sorted(d)

        def quartile(r):
            place = Fraction(r * (len(s) + 1), 4)
            k = int(place)
            return s[k - 1] + (place - k) * (s[k] - s[k - 1]) if place != k else s[k - 1]
        return quartile(3) - quartile(1)
    return iqr(data) - iqr([x for x in data if x])


def check(data=DATA):
    a, b = (statistics.quantiles([Fraction(x) for x in d], n=4) for d in (data, [x for x in data if x]))
    return a[2] - a[0] - b[2] + b[0]
