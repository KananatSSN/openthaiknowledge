"""ข้อ 22 — 2ⁿ + 1 divides 2²¹⁰ − 1 when 2n divides 210: n = 1, 3, 5, 7, 15, 21, 35, 105, and the last four add up to 176.

``check`` divides the numbers; e is the exponent 210."""
PARAMS = {'e': 210}
ANSWER = 176
VARIANTS = [{'e': 330}]


def solve(e=210):
    return sum(n for n in range(8, e // 2 + 1) if e % (2 * n) == 0)


def check(e=210):
    big = 2 ** e - 1
    return sum(n for n in range(8, e) if big % (2 ** n + 1) == 0)

