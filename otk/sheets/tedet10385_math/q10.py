"""ข้อ 10 — The product plus the remainder is x³ − 6x² + 26x − 20.

``check`` compares values for whole a and b; r is the 15 of the remainder."""
PARAMS = {'r': 15}
ANSWER = 20
VARIANTS = [{'r': 18}]


def solve(r=15):
    return -4 - 2 + 3 + 8 + r


def check(r=15):
    out = [a + b for a in range(-20, 21) for b in range(-60, 61) if all(x ** 3 + a * x * x + b * x - 20 == (x * x - 4 * x + 3) * (x - 2) + r * x - 14 for x in range(-3, 4))]
    return out[0] if len(out) == 1 else None

