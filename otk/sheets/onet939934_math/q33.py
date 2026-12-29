"""ข้อ 33 — 35 play something, so 25 + 14 − 35 = 4 play both and 25 − 4 = 21 only the guitar.

``check`` tries the number who play both."""
PARAMS = {'none': 15}
ANSWER = 21
VARIANTS = [{'none': 20}]


def solve(none=15):
    return 50 - none - 14


def check(none=15):
    for both in range(15):
        if (25 - both) + both + (14 - both) + none == 50:
            return 25 - both
