"""ข้อ 22 — 17 coins; 66 g and 11 g are left.

``check`` makes the coins; c is the copper."""
PARAMS = {'c': 270}
ANSWER = 77
VARIANTS = [{'c': 170}]


def solve(c=270):
    n = min(c // 12, 385 // 22)
    return c - 12 * n + 385 - 22 * n


def check(c=270):
    nickel = 385
    while c >= 12 and nickel >= 22:
        c -= 12
        nickel -= 22
    return c + nickel

