"""ข้อ 24 — Only 3 and 4.

``check`` tests the digits; a is the 24."""
PARAMS = {'a': 24}
ANSWER = 7
VARIANTS = [{'a': 14}]


def solve(a=24):
    return sum(d for d in range(a // 10 if a % 10 < 2 else a // 10 + 1, 10) if d < 5)


def check(a=24):
    return sum(d for d in range(1, 10) if a < int(f'{d}2') and int(f'7{d}') < 78 and 54 < int(f'6{d}') and 35 > int(f'3{d}'))

