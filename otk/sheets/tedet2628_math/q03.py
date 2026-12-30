"""ข้อ 3 — 3 + 6 − 1 children, one of them the boy.

``check`` tries the lengths of the row; b is the place 6 from the end."""
PARAMS = {'b': 6}
ANSWER = 7
VARIANTS = [{'b': 8}]


def solve(b=6):
    return (3 - 1) + (b - 1)


def check(b=6):
    for n in range(1, 60):
        row = list(range(1, n + 1))
        if n >= 3 and row[::-1].index(3) + 1 == b:
            return n - 1
    return None

