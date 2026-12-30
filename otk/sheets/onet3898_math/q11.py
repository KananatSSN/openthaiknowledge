"""ข้อ 11 — Orange has 20 %, so 80 cups in all; 15 % of them are 12.

``check`` finds the whole first; n is the 16."""
PARAMS = {'n': 16}
ANSWER = 12
VARIANTS = [{'n': 20}]


def solve(n=16):
    return n * 3 // 4


def check(n=16):
    whole = next(k for k in range(1, 1000) if k * (100 - 30 - 25 - 15 - 10) == 100 * n)
    return whole * 30 // 100 - whole * 15 // 100

