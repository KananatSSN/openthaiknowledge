"""ข้อ 7 — Stone 211 is on the lowest line, one to the right of the middle. The answer is the option number.

``check`` compares the options with the place on the board; o lists the options."""
PARAMS = {'o': ((-7, -8), (-1, -7), (5, -4), (1, -9), (8, 0))}
ANSWER = 4
VARIANTS = [{'o': ((-7, -8), (1, -9), (5, -4), (-1, -7), (8, 0))}]


def solve(o=((-7, -8), (-1, -7), (5, -4), (1, -9), (8, 0))):
    column, row = 11, 19                          # counted from the upper left
    return o.index((column - 10, 10 - row)) + 1


def check(o=((-7, -8), (-1, -7), (5, -4), (1, -9), (8, 0))):
    lines = range(-9, 10)
    ok = [k for k, (x, y) in enumerate(o, 1) if y == min(lines) and x == 0 + 1]
    return ok[0] if len(ok) == 1 else None

