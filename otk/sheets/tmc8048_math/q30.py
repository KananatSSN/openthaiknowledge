"""ข้อ 30 — 0.142857…, 0.235664…, 0.245653…, 0.345542…, … ends in 0.222222… = 2/9 after a few steps: 9999 · 2/9 = 2222.

``check`` works on the repeating block until it no longer changes; d is the 7 in 1/7."""
from fractions import Fraction

PARAMS = {'d': 7}
ANSWER = 2222
VARIANTS = [{'d': 11}]


def solve(d=7):
    # digits of 1/d, long division; the mean of neighbours never raises the largest digit
    digits, r = [], 1
    for _ in range(60):
        r *= 10
        digits.append(r // d)
        r %= d
    while len(set(digits)) > 1:
        digits = [(a + b) // 2 for a, b in zip(digits, digits[1:])]
    return 1111 * digits[0]


def check(d=7):
    block, r = [], 1
    while True:
        r *= 10
        block.append(r // d)
        r %= d
        if r == 1:
            break
    for _ in range(9998):
        new = [(a + b) // 2 for a, b in zip(block, block[1:] + block[:1])]
        if new == block:
            break
        block = new
    value = Fraction(int(''.join(map(str, block))), 10 ** len(block) - 1)
    return int(9999 * value)
