"""ข้อ 6 — g′(3) = (10 · 1 − 6f(3))/100 = −1/2.

``check`` tries halves for f(3) with a straight line for f."""
from fractions import Fraction as F

PARAMS = {'df': 1, 'dg': F(-1, 2)}
ANSWER = 10
VARIANTS = [{'df': 7}, {'dg': F(1, 10)}]


def solve(df=1, dg=F(-1, 2)):
    return (10 * df - 100 * F(dg)) / 6


def check(df=1, dg=F(-1, 2)):
    h = F(1, 10 ** 6)
    for k in range(-200, 201):
        v = F(k, 2)
        slope = ((v + df * h) / ((3 + h) ** 2 + 1) - (v - df * h) / ((3 - h) ** 2 + 1)) / (2 * h)
        if abs(slope - dg) < F(1, 10 ** 6):
            return v
