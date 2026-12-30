"""ข้อ 22 — 7A + B6 = 174, so A = 8 and B = 9.

``check`` tries the digits; t is the 348."""
PARAMS = {'t': 348}
ANSWER = 98
VARIANTS = [{'t': 337}]


def solve(t=348):
    rest = t - 90 - 84 - 76
    b, a = divmod(rest, 10)
    return 10 * b + a


def check(t=348):
    found = [10 * b + a for a in range(10) for b in range(1, 10) if 70 + a + 10 * b + 6 + 90 + 84 == t]
    return found[0] if len(found) == 1 else None

