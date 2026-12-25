"""ข้อ 45 — the item is flawed: the median and mode do not fix the mean. With the empirical rule mean − mode = 3(mean − median) room 1 has
the mean 63, and (70·60 − 40·63)/30 = 56, the key.

``median`` and ``mode`` are the 64 and 66. ``check`` tries the mean of room 1 in halves."""
from fractions import Fraction

PARAMS = {'median': 64, 'mode': 66}
ANSWER = 56
VARIANTS = [{'mode': 64}, {'median': 63}, {'median': 58, 'mode': 56}]


def solve(median, mode):
    first = Fraction(3 * median - mode, 2)
    return (70 * 60 - 40 * first) / 30


def check(median, mode):
    first = next(Fraction(k, 2) for k in range(400) if Fraction(k, 2) - mode == 3 * (Fraction(k, 2) - median))
    return 60 - (first - 60) * Fraction(40, 30)
