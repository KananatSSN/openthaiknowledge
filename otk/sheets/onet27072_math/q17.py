"""ข้อ 17 — 1 % is 20 kg; 30 % are left for the red and yellow beans, 20 % of them yellow: 400 kg.

``check`` tries the amounts of red beans; g is the 300."""
PARAMS = {'g': 300}
ANSWER = 400
VARIANTS = [{'g': 450}]


def solve(g=300):
    return g // 15 * 20


def check(g=300):
    whole = g * 100 // 15
    other = whole * (18 + 37 + 15) // 100
    return next(2 * r for r in range(1, whole) if 3 * r == whole - other)

