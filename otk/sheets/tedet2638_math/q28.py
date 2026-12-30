"""ข้อ 28 — Six rooms hold 56 pictures, so a seventh is needed.

``check`` hangs the pictures room by room; p is the 60."""
PARAMS = {'p': 60}
ANSWER = 7
VARIANTS = [{'p': 90}]


def solve(p=60):
    return next(n for n in range(1, 100) if n * (n + 1) * (n + 2) // 6 >= p)


def check(p=60):
    left, rooms, size = p, 0, 0
    while left > 0:
        rooms += 1
        size += rooms
        left -= size
    return rooms

