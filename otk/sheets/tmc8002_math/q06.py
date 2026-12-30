"""ข้อ 6 — z³ = −198 + 10i, so the sum is −198 + 10i + 3 − 5i + 198 = 3 + 5i.

``check`` multiplies step by step; y is the imaginary part of z."""
PARAMS = {'y': 5}
ANSWER = (3, 5)
VARIANTS = [{'y': 2}]


def solve(y=5):
    return 27 - 9 * y * y + 3 + 198, 27 * y - y ** 3 - y


def check(y=5):
    a, b = 1, 0
    for _ in range(3):
        a, b = 3 * a - y * b, y * a + 3 * b
    return a + 3 + 198, b - y
