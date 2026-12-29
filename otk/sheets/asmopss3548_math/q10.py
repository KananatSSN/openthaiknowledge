"""ข้อ 10 — The number is a cube root of 1, so three terms in a row add to 0 and ω⁹ = 1 is left.

``check`` adds the powers."""
PARAMS = {'last': 9}
ANSWER = 1
VARIANTS = [{'last': 11}]


def solve(last=9):
    return {1: 1, 0: 0}[(last + 1) % 3]


def check(last=9):
    a, b, s, t = 1, 0, 0, 0                     # a + bω with ω² = −1 − ω
    for _ in range(last + 1):
        s, t = s + a, t + b
        a, b = -b, a - b
    assert t == 0
    return s
