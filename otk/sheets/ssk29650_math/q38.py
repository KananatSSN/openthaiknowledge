"""ข้อ 2.3 — an apple is 4 ขีด, a mango 8, a pomelo 24 and a watermelon 30: 12 watermelons weigh 360 ขีด = 36 kg of apples.

The answer is the kilograms. ``check`` balances fruit by fruit in ขีด."""

from fractions import Fraction

PARAMS = {'apple': 4, 'r1': (3, 1), 'r2': (4, 2), 'r3': (5, 4), 'n': 12}
ANSWER = 36
VARIANTS = [{'n': 8}, {'apple': 5}, {'r3': (5, 3)}]


def solve(apple=4, r1=(3, 1), r2=(4, 2), r3=(5, 4), n=12):
    mango = Fraction(r2[0] * apple, r2[1])
    pomelo = r1[0] * mango / r1[1]
    melon = r3[0] * pomelo / r3[1]
    v = n * melon / 10
    return int(v) if v.denominator == 1 else float(v)


def check(apple=4, r1=(3, 1), r2=(4, 2), r3=(5, 4), n=12):
    m = apple * r2[0] / r2[1]
    p = m * r1[0] / r1[1]
    w = p * r3[0] / r3[1]
    apples = n * w / apple
    v = apples * apple / 10
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
