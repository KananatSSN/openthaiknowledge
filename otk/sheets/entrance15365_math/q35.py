"""ข้อ 35 — the fifth case weighs 20 kg; the median is 15.2 and the squares of the distances add to 20.58.

``check`` uses the mean of the squares."""
from fractions import Fraction as F

PARAMS = {'four': (155, 148, 145, 152), 'mean': 16}     # tenths of a kilogram
ANSWER = '15.2, 4.116'
VARIANTS = [{'mean': 15}, {'four': (155, 150, 145, 154)}]


def solve(four=(155, 148, 145, 152), mean=16):
    data = sorted((*four, 50 * mean - sum(four)))
    return f'{data[2] / 10:g}, {float(F(sum((x - 10 * mean) ** 2 for x in data), 500)):g}'


def check(four=(155, 148, 145, 152), mean=16):
    fifth = next(k for k in range(1, 1000) if sum(four) + k == 50 * mean)
    data = [F(x, 10) for x in (*four, fifth)]
    middle, = [x for x in set(data) if sum(y < x for y in data) <= 2 and sum(y > x for y in data) <= 2]
    return f'{float(middle):g}, {float(sum(x * x for x in data) / 5 - mean ** 2):g}'
