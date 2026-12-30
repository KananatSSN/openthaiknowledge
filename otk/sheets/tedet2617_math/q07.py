"""ข้อ 7 — 25 + 59 = 84.

``check`` tries the digits; u is the units digit 4."""
PARAMS = {'u': 4}
ANSWER = 58
VARIANTS = [{'u': 3}]


def solve(u=4):
    a = (u - 9) % 10
    b = 2 + a + 1
    return 10 * a + b


def check(u=4):
    found = [10 * a + b for a in range(1, 10) for b in range(1, 10) if a != b and 20 + a + 10 * a + 9 == 10 * b + u]
    return found[0] if len(found) == 1 else None

