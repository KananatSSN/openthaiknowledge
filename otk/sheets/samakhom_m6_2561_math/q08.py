"""ข้อ 8 — over ordered pairs the squares add to 2n·Σ(x − x̄)², so the value is 2Σ(x − x̄)²/(n − 1) = 2s²: choice 4.

``n`` is the 2018, and the sum is divided by n·``den``. The answer lists the equal choices. ``check`` uses real data."""
from fractions import Fraction

PARAMS = {'n': 2018, 'den': 2017}
ANSWER = (4,)
VARIANTS = [{'n': 5, 'den': 5}, {'n': 5, 'den': 10}, {'n': 6, 'den': 5}]


def solve(n, den):
    # in units of Σ(x − x̄)²
    value = Fraction(2, den)
    choices = (Fraction(n - 1, n * n), Fraction(1, n), Fraction(2, n), Fraction(2, n - 1))
    return tuple(i for i, c in enumerate(choices, 1) if c == value)


def check(n, den):
    X = [k * k % 23 for k in range(n)]
    count = [X.count(v) for v in range(23)]
    pairs = sum(count[a] * count[b] * (a - b) ** 2 for a in range(23) for b in range(23))
    mean = Fraction(sum(X), n)
    total = sum(c * (v - mean) ** 2 for v, c in enumerate(count))
    var, s2, part = total / n, total / (n - 1), Fraction(n - 1, n)
    return tuple(i for i, c in enumerate((part * var, part * s2, 2 * var, 2 * s2), 1) if c == Fraction(pairs, n * den))
