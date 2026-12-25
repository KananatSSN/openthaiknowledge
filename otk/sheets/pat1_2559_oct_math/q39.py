"""ข้อ 39 — adding the last two sums, 21Σx = 525: Σx = 25, Σy = 250. m = (5·1575 − 25·250)/(5·175 − 25²) = 6.5, c = 17.5,
and ŷ(4) = 43.5.

``check`` solves the two normal equations for m and c by substitution."""
from fractions import Fraction

PARAMS = {'sxx': 175, 'sxy': 1575, 'plus': 275, 'minus': 250, 'ask': 4}
ANSWER = Fraction(87, 2)
VARIANTS = [{'ask': 10}, {'sxy': 1400}, {'sxx': 145, 'plus': 170, 'minus': 250, 'sxy': 900}]


def solve(sxx, sxy, plus, minus, ask):
    sx = Fraction(plus + minus, 21)
    sy = plus - sx
    m = (5 * sxy - sx * sy) / (5 * sxx - sx * sx)
    return sy / 5 + m * (ask - sx / 5)


def check(sxx, sxy, plus, minus, ask):
    sx = next(Fraction(k, 21) for k in range(1, 21 * 400) if 20 * k - 21 * plus + k == 21 * minus)
    sy = plus - sx
    miss = lambda m: (sy - m * sx) / 5 * sx + m * sxx - sxy
    m = miss(0) / (miss(0) - miss(1))
    c = (sy - m * sx) / 5
    assert sy == m * sx + 5 * c and sxy == m * sxx + c * sx
    return m * ask + c
