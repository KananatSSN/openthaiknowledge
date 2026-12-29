"""ข้อ 27 — 2565/11 = 233.1818…; even places hold 8, and 2022 is even.

``check`` does the long division."""

PARAMS = {'num': 2565, 'den': 11, 'place': 2022}
ANSWER = 8
VARIANTS = [{'place': 2021}, {'num': 100, 'den': 7}, {'num': 5, 'den': 13, 'place': 100}]


def solve(num=2565, den=11, place=2022):
    return pow(10, place - 1, den) * num % den * 10 // den


def check(num=2565, den=11, place=2022):
    r = num % den
    for _ in range(place):
        digit, r = divmod(10 * r, den)
    return digit
