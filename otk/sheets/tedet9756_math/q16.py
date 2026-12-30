"""ข้อ 16 — Every three moves add 1 − 2 + 6 = 5: 1 + 26 · 5 + 1.

``check`` makes the moves one by one; n is the 79."""
PARAMS = {'n': 79}
ANSWER = 132
VARIANTS = [{'n': 50}]


def solve(n=79):
    return 1 + n // 3 * 5 + (0, 1, -1)[n % 3]


def check(n=79):
    place, r = 1, 14
    for k in range(1, n + 1):
        r *= 10
        digit = r // 111
        r %= 111
        place += -digit if k % 3 == 2 else digit
    return place

