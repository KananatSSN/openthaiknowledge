"""ข้อ 14 — 31 frogs and 231 grasshoppers.

``check`` tries the frogs; r is the 138."""
PARAMS = {'r': 138}
ANSWER = 262
VARIANTS = [{'r': 120}]


def solve(r=138):
    frogs = (200 - r) // 2
    return 2 * frogs + 200


def check(r=138):
    return next(f + f + 200 for f in range(200) if f + 200 - 3 * f == r)

