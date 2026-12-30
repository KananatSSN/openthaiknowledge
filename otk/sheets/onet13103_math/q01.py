"""ข้อ 1 — 189108 + 136620 = 325728.

``check`` adds fifteen times; b is the 159843."""
PARAMS = {'b': 159843}
ANSWER = 325728
VARIANTS = [{'b': 149843}]


def solve(b=159843):
    return 348951 - b + 9108 * 15


def check(b=159843):
    s = 348951 - b
    for _ in range(15):
        s += 9108
    return s

