"""ข้อ 23 — 16 numbers, then again.

``check`` writes the row; n is the first place."""
PARAMS = {'n': 2021}
ANSWER = 567
VARIANTS = [{'n': 2018}]


def solve(n=2021):
    row = [*range(1, 10), *range(8, 1, -1)]
    return int(''.join(str(row[(n - 1 + k) % len(row)]) for k in range(3)))


def check(n=2021):
    text, x, step = '', 1, 1
    while len(text) < n + 2:
        text += str(x)
        if x == 9:
            step = -1
        elif x == 1:
            step = 1
        x += step
    return int(text[n - 1:n + 2])

