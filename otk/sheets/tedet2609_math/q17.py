"""ข้อ 17 — 44 things give 8 stickers.

``check`` hands in five at a time; p is the 13 plastic things."""
PARAMS = {'p': 13}
ANSWER = 8
VARIANTS = [{'p': 20}]


def solve(p=13):
    return (p + 9 + 15 + 7) // 5


def check(p=13):
    left, stickers = p + 9 + 15 + 7, 0
    while left >= 5:
        left -= 5
        stickers += 1
    return stickers

