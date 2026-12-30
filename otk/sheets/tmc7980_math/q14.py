"""ข้อ 14 — With t = ⁶√3: a = tb and b = (t⁶ − 1)/(t² − 1) = 2/(t² − 1), so 1/(a + b) = (t − 1)/2 and 2/(a − b) = t + 1. The sum is
(3t + 1)/2 = 2.30…, which is none of the options; option D has 4 under the line.

``check`` computes the roots; k is the numerator 2."""
PARAMS = {'k': 2}
ANSWER = (3 * 3 ** (1 / 6) + 1) / 2
VARIANTS = [{'k': 1}]


def solve(k=2):
    t = 3 ** (1 / 6)
    return (t - 1) / 2 + k * (t + 1) / 2


def check(k=2):
    a = 243 ** (1 / 6) + 27 ** (1 / 6) + 3 ** (1 / 6)
    b = 81 ** (1 / 6) + 9 ** (1 / 6) + 1
    return 1 / (a + b) + k / (a - b)
