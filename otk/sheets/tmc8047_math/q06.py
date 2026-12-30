"""ข้อ 6 — The sides are 9, b and b + 1, so 81 = 2b + 1 and b = 40.

``check`` tries every base; digit is the 9."""
PARAMS = {'digit': 9}
ANSWER = 40
VARIANTS = [{'digit': 7}]


def solve(digit=9):
    return (digit * digit - 1) // 2


def check(digit=9):
    for b in range(digit + 1, 200):
        if digit ** 2 + b ** 2 == (b + 1) ** 2:
            return b

