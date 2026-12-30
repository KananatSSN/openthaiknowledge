"""ข้อ 18 — 2 less than a multiple of 60.

``check`` looks for the number; r is the last remainder."""
PARAMS = {'r': 28}
ANSWER = 118
VARIANTS = [{'r': 13}]


def solve(r=28):
    return next((n for n in range(100, 1000) if n % 15 == 13 and n % 30 == r and (n % 20 == 18 or r != 28)), None)


def check(r=28):
    if r == 28:
        return next(k - 2 for k in range(60, 1000, 60) if k - 2 >= 100)
    return min(set(range(100, 1000)) & set(range(13, 1000, 15)) & set(range(r, 1000, 30)))

