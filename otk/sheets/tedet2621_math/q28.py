"""ข้อ 28 — A = 23, B = 34, C = 31 and D = 17.

``check`` tries the numbers of village C; t is the 105."""
PARAMS = {'t': 105}
ANSWER = 57
VARIANTS = [{'t': 115}]


def solve(t=105):
    rest = t - 23 - 17
    return 23 + (rest + 3) // 2


def check(t=105):
    for c in range(t):
        b = c + 3
        if 23 + b + c + 17 == t:
            return 23 + b
    return None

