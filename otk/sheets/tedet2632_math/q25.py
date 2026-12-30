"""ข้อ 25 — 18 pages from page 3 on.

``check`` puts the photos in one by one; n is the 35."""
PARAMS = {'n': 35}
ANSWER = 20
VARIANTS = [{'n': 28}]


def solve(n=35):
    return 3 + (n - 1) // 2


def check(n=35):
    page, room = 3, 2
    for _ in range(n):
        if room == 0:
            page, room = page + 1, 2
        room -= 1
    return page

