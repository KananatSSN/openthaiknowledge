"""ข้อ 29 — the six rotations of 123456 add to 21 × 111111 = 2,333,331, whose digits sum to 18.

The answer is the digit sum. ``check`` adds the rotations."""

PARAMS = {'digits': '123456'}
ANSWER = 18
VARIANTS = [{'digits': '12'}, {'digits': '1234'}, {'digits': '98765'}]


def solve(digits='123456'):
    total = sum(map(int, digits)) * int("1" * len(digits))
    return sum(map(int, str(total)))


def check(digits='123456'):
    rots = [int(digits[i:] + digits[:i]) for i in range(len(digits))]
    return sum(map(int, str(sum(rots))))
