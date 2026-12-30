"""ข้อ 1 — Ten pairs with the sum 2.

``check`` adds the numbers; m is the last number 39."""
PARAMS = {'m': 39}
ANSWER = 20
VARIANTS = [{'m': 47}]


def solve(m=39):
    return (m + 1) // 4 * 2


def check(m=39):
    total, sign = 0, -1
    for v in range(1, m + 1, 2):
        total += sign * v
        sign = -sign
    return total

