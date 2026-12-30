"""ข้อ 19 — 2x + y = 7, so x + 4y + 7 = −7x + 35.

``check`` computes for many x; e is the 7 of the power."""
PARAMS = {'e': 7}
ANSWER = 35
VARIANTS = [{'e': 5}]


def solve(e=7):
    return 4 * e + 7


def check(e=7):
    out = set()
    for x in range(-9, 10):
        y = next(y for y in range(-99, 100) if 4 * x + y - 2 * x == e)
        out.add(4 * x - 3 * (x - y) + y + 7 + 7 * x)
    return out.pop() if len(out) == 1 else None

