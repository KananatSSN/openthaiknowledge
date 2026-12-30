"""ข้อ 26 — 4b − 4 = 2(2a − 4) and 5a + 4 = 2(3b − 4).

``check`` searches the whole numbers; c is the 4 of 5a + 4."""
PARAMS = {'c': 4}
ANSWER = 35
VARIANTS = [{'c': 2}]


def solve(c=4):
    a = c + 14
    return 2 * a - 1


def check(c=4):
    out = [a + b for a in range(-60, 61) for b in range(-60, 61) if (2 * a - 4) * -4 == (4 * b - 4) * -2 and -2 * (5 * a + c) == -4 * (3 * b - 4)]
    return out[0] if len(out) == 1 else None

