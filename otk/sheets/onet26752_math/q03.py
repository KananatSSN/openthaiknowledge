"""ข้อ 3 — 16 girls are 4/9 of the class, so 36 pupils and 20 boys.

``check`` tries the sizes of the class; g is the 8."""
PARAMS = {'g': 8}
ANSWER = 20
VARIANTS = [{'g': 10}]


def solve(g=8):
    return 2 * g * 5 // 4


def check(g=8):
    return next(n * 5 // 9 for n in range(9, 1000, 9) if (n - n * 5 // 9) / 2 == g)

