"""ข้อ 11 — (2k − 1)x² − 8x + 6 = 0 has discriminant 64 − 24(2k − 1) < 0 when k > 11/6, so k = 2.

``check`` tries the integers from −50 up."""
PARAMS = {'c': 6}
ANSWER = 2
VARIANTS = [{'c': 2}]


def solve(c=6):
    # 2k − 1 > 16/c
    return (16 // c + 1) // 2 + 1


def check(c=6):
    return next(k for k in range(-50, 50) if 8 * 8 - 4 * (2 * k - 1) * c < 0)
