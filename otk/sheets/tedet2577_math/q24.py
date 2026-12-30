"""ข้อ 24 — 0.8 ≤ 17/x < 0.9 leaves 19, 20 and 21; only 20 has no other factor than 2 and 5.

``check`` divides for every x; d is the digit 8."""
PARAMS = {'d': 8}
ANSWER = 20
VARIANTS = [{'d': 6}]


def solve(d=8):
    out = [x for x in range(170 // (d + 1) + 1, 170 // d + 1) if 10 ** 9 % x == 0]
    return out[0] if len(out) == 1 else None


def check(d=8):
    out = [x for x in range(18, 200) if x % 17 and 17 * 10 ** 12 % x == 0 and 170 // x == d]
    return out[0] if len(out) == 1 else None

