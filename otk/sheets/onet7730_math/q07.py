"""ข้อ 7 — 80(j + 120) + 30j = 18400 gives j = 80, so 80 + 200 = 280.

``check`` tries the numbers; s is the 18400."""
PARAMS = {'s': 18400}
ANSWER = 280
VARIANTS = [{'s': 20600}]


def solve(s=18400):
    return 2 * (s - 9600) // 110 + 120


def check(s=18400):
    return next(j + j + 120 for j in range(1000) if 80 * (j + 120) + 30 * j == s)

