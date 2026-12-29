"""ข้อ 18 — the corners are (20, 0), (24, 0), (24, 4) and (15, 10); P is least, 140, at the first.

``check`` tries all quarters."""
PARAMS = {'p': (7, 5)}
ANSWER = 20
VARIANTS = [{'p': (7, 1)}, {'p': (-1, 1)}]


def solve(p=(7, 5)):
    return sum(min(((20, 0), (24, 0), (24, 4), (15, 10)), key=lambda c: p[0] * c[0] + p[1] * c[1]))


def check(p=(7, 5)):
    best = min((p[0] * x + p[1] * y, x, y) for x in range(97) for y in range(161) if 2 * x + y >= 160 and 2 * x + 3 * y <= 240)
    return (best[1] + best[2]) / 4
