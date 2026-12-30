"""ข้อ 3 — The digits 1 to 5.

``check`` tries the digits; a is the 253."""
PARAMS = {'a': 253}
ANSWER = 5
VARIANTS = [{'a': 283}]


def solve(a=253):
    return min((a - 203) // 10, 9)


def check(a=253):
    return sum(a > int(f'2{d}2') for d in range(1, 10))

