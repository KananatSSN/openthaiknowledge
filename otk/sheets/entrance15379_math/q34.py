"""ข้อ 34 — with 11 numbers Q₁ and Q₃ are the third and ninth: (a − 195)/(a + 195) = 1/4 gives a = 325, b = 65.

``check`` tries every a from 314 to 348."""
from fractions import Fraction as F

PARAMS = {'q1': 195, 'coef': F(1, 4)}
ANSWER = '325, 65'
VARIANTS = [{'coef': F(5, 18)}, {'q1': 200, 'coef': F(1, 4) + F(1, 268)}]


def solve(q1=195, coef=F(1, 4)):
    a = q1 * (1 + coef) / (1 - coef)
    return f'{a}, {(a - q1) / 2}'


def check(q1=195, coef=F(1, 4)):
    for a in range(314, 349):
        data = sorted((117, 154, q1, 211, 225, 248, 281, 314, a, 348, 397))
        low, high = data[(11 + 1) // 4 - 1], data[3 * (11 + 1) // 4 - 1]
        if F(high - low, high + low) == coef:
            return f'{a}, {F(high - low, 2)}'
