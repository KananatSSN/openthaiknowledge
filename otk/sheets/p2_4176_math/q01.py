"""ข้อ 1 — 6 m 40 cm = 640 cm (option 2).

The answer is the height in centimetres. ``check`` adds 100 cm for each metre."""

PARAMS = {'m': 6, 'cm': 40}
ANSWER = 640
VARIANTS = [{'cm': 4}, {'m': 9}, {'m': 2, 'cm': 75}]


def solve(m=6, cm=40):
    return 100 * m + cm


def check(m=6, cm=40):
    t = cm
    for _ in range(m):
        t += 100
    return t
