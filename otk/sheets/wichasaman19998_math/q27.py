"""ข้อ 27 — with 24 values the k-th percentile sits at position 25k/100: P₁₂ is x₃ = 12 and P₈₀ is x₂₀ = 20.5,
so d = 8.5/17 = 1/2, x₁ = 11 and the median (x₁₂ + x₁₃)/2 = 11 + 11.5 · 1/2 = 16.75.

The answer is the median. ``check`` builds the data and reads all three statistics by interpolating
position (n + 1)p/100, confirming both percentiles."""

from fractions import Fraction

PARAMS = {'n': 24, 'p1': 12, 'v1': 12, 'p2': 80, 'v2': Fraction(41, 2)}
ANSWER = Fraction(67, 4)
VARIANTS = [{'v2': 29}, {'n': 19, 'p1': 25, 'v1': 8, 'p2': 75, 'v2': 18}, {'p1': 20, 'v1': 10}]


def solve(n=24, p1=12, v1=12, p2=80, v2=Fraction(41, 2)):
    i, j = Fraction((n + 1) * p1, 100), Fraction((n + 1) * p2, 100)
    d = (v2 - v1) / (j - i)
    first = v1 - (i - 1) * d
    return first + Fraction(n - 1, 2) * d


def _at(data, pos):
    k = int(pos)
    frac = pos - k
    return data[k - 1] + frac * (data[k] - data[k - 1]) if frac else data[k - 1]


def check(n=24, p1=12, v1=12, p2=80, v2=Fraction(41, 2)):
    i, j = Fraction((n + 1) * p1, 100), Fraction((n + 1) * p2, 100)
    # x_k = x1 + (k − 1)d: two linear conditions, solved by substitution
    d = (v2 - v1) / (j - i)
    x1 = v1 - (i - 1) * d
    data = [x1 + k * d for k in range(n)]
    assert _at(data, i) == v1 and _at(data, j) == v2
    return _at(data, Fraction(n + 1, 2))
