"""ข้อ 8 — Every product has the digit sum 9.

``check`` adds the digits of all products; m is the table 9."""
PARAMS = {'m': 9}
ANSWER = 81
VARIANTS = [{'m': 2}]


def solve(m=9):
    return sum(m * k // 10 + m * k % 10 for k in range(1, 10))


def check(m=9):
    return sum(int(ch) for k in range(1, 10) for ch in str(m * k))

