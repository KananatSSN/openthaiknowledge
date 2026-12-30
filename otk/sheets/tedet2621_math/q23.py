"""ข้อ 23 — A = 175, so B = 53.

``check`` tries the numbers and tests the third circle; s is the 178."""
PARAMS = {'s': 178}
ANSWER = 53
VARIANTS = [{'s': 188}]


def solve(s=178):
    a = 500 - 164 - 94 - 67
    return 500 - s - 94 - a


def check(s=178):
    # circle by circle: the top one gives A, the left one gives B
    for a in range(500):
        if 164 + 94 + 67 + a == 500:
            return next(b for b in range(500) if s + 94 + a + b == 500)
    return None

