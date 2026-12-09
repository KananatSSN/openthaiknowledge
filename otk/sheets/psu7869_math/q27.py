"""ข้อ 27 — 8 heads cost Supong 8 baht; t tails win him 2t: 2t − 8 = 26 gives t = 17, so 25 tosses.

The answer is the number of tosses. ``check`` tries every number of tails."""

from fractions import Fraction

PARAMS = {'heads': 8, 'net': 26, 'pay': (1, 2)}
ANSWER = 25
VARIANTS = [{'net': 10}, {'heads': 4}, {'pay': (2, 3), 'net': 14}]


def solve(heads=8, net=26, pay=(1, 2)):
    v = Fraction(net + heads * pay[0], pay[1])
    return heads + int(v) if v.denominator == 1 else None


def check(heads=8, net=26, pay=(1, 2)):
    for t in range(0, 1000):
        if t * pay[1] - heads * pay[0] == net:
            return heads + t
    return None
