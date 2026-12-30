"""ข้อ 17 — Half of 210 kg.

``check`` finds the single weights; s lists the sums in grams."""
from fractions import Fraction

PARAMS = {'s': (72350, 68600, 69050)}
ANSWER = 105
VARIANTS = [{'s': (72350, 68600, 71050)}]


def solve(s=(72350, 68600, 69050)):
    return Fraction(sum(s), 2000)


def check(s=(72350, 68600, 69050)):
    ron_rose, rose_rick, ron_rick = s
    ron = (ron_rose + ron_rick - rose_rick) / 2
    rose, rick = ron_rose - ron, ron_rick - ron
    return (ron + rose + rick) / 1000

