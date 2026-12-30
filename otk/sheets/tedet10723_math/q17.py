"""ข้อ 17 — 16(j + 12) + 84 · j/3 = 100(j − 30) gives 56j = 3192.

``check`` tries the marks; d is the 30."""
PARAMS = {'d': 30}
ANSWER = 57
VARIANTS = [{'d': 16}]


def solve(d=30):
    return round((100 * d + 192) / 56, 9)


def check(d=30):
    return next(j for j in range(1, 300) if abs(16 * (j + 12) + 84 * j / 3 - 100 * (j - d)) < 1e-6)

