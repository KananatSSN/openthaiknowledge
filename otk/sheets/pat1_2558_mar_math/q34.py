"""ข้อ 34 — set 1: ¾(x₁ + x₄) + ¼(x₂ + x₃) = 36 and x₂ + x₃ = 30, so the sum is 38 + 30 = 68. Set 2 is 12, 12, 15, 17, 20, sum 76.
(68 + 76)/9 = 16.

``mid`` is the mean of the quartiles of set 1 and ``med1`` its median; q3, med, mode, spread belong to set 2. ``check``
searches for data that have the given quartiles."""
from fractions import Fraction

PARAMS = {'mid': 18, 'med1': 15, 'q3': Fraction(37, 2), 'med': 15, 'mode': 12, 'spread': 8}
ANSWER = 16
VARIANTS = [{'mid': 21}, {'q3': 19}, {'q3': 20, 'spread': 10}]


def solve(mid, med1, q3, med, mode, spread):
    ends = Fraction(4, 3) * (2 * mid - Fraction(med1, 2))
    top = mode + spread
    return Fraction(ends + 2 * med1 + 2 * mode + med + (2 * q3 - top) + top) / 9


def check(mid, med1, q3, med, mode, spread):
    def quart(data, r):
        pos = Fraction(r * (len(data) + 1), 4)
        k = int(pos)
        return data[k - 1] + (pos - k) * (data[k] - data[k - 1]) if pos != k else data[k - 1]
    one = next(d for k in range(400) for d in [[med1 - 2, med1 - 1, med1 + 1, med1 + 1 + Fraction(k, 4)]]
               if quart(d, 1) + quart(d, 3) == 2 * mid)
    two = []
    for y4 in range(2 * med + 1, 2 * med + 40):
        for y5 in range(y4, 2 * med + 60):
            d = [mode, mode, med, Fraction(y4, 2), Fraction(y5, 2)]              # the mode is below the median
            if d[4] - d[0] == spread and quart(d, 3) == q3 and d[3] != d[4]:
                two.append(d)
    assert len(two) == 1
    return Fraction(sum(one) + sum(two[0])) / 9
