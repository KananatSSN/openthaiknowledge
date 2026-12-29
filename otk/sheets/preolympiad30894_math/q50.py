"""ข้อ 50 — The digits add to 12 and differ by 36/9 = 4: 4 and 8, so a = 48.

``check`` tries two-digit numbers."""

PARAMS = {'s': 12, 'd': 36}
ANSWER = 48
VARIANTS = [{'d': 18}, {'s': 9, 'd': 27}, {'s': 10, 'd': 54}]


def solve(s=12, d=36):
    tens = (s - d // 9) // 2
    return 10 * tens + s - tens


def check(s=12, d=36):
    return next(a for a in range(10, 100) if a // 10 + a % 10 == s and int(str(a)[::-1]) - a == d)
