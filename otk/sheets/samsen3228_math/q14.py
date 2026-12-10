"""ข้อ 14 — 3 cm dice fit 3 across 11, 8 along 24 and 6 up 18: 144.

The answer is the number of dice. ``check`` stacks them one row at a time."""

PARAMS = {'box': (11, 24, 18), 's': 3}
ANSWER = 144
VARIANTS = [{'s': 4}, {'box': (12, 24, 18)}, {'box': (10, 10, 10), 's': 3}]


def solve(box=(11, 24, 18), s=3):
    return (box[0] // s) * (box[1] // s) * (box[2] // s)


def check(box=(11, 24, 18), s=3):
    n = 1
    for d in box:
        k = 0
        while (k + 1) * s <= d:
            k += 1
        n *= k
    return n
