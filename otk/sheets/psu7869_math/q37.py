"""ข้อ 37 — the three pair sums add to twice the total: 56; the weights are 56 − 39, 56 − 37, 56 − 36, so the heaviest is 20 kg.

The answer is the heaviest. ``check`` searches whole weights."""

from fractions import Fraction

PARAMS = {'sums': (36, 37, 39)}
ANSWER = 20
VARIANTS = [{'sums': (30, 32, 34)}, {'sums': (10, 15, 17)}, {'sums': (40, 41, 45)}]


def solve(sums=(36, 37, 39)):
    t = Fraction(sum(sums), 2)
    v = t - min(sums)
    return int(v) if v.denominator == 1 else float(v)


def check(sums=(36, 37, 39)):
    for a in range(0, 100):
        for b in range(a, 100):
            for c in range(b, 100):
                if sorted((a + b, a + c, b + c)) == sorted(sums):
                    return c
    return None
