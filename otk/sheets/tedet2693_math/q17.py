"""ข้อ 17 — 168 ÷ 4.

``check`` walks round the farm; g is the gap."""
PARAMS = {'g': 4}
ANSWER = 42
VARIANTS = [{'g': 6}]


def solve(g=4):
    return 2 * (48 + 36) // g


def check(g=4):
    lamps = set()
    for x in range(0, 49, g):
        lamps |= {(x, 0), (x, 36)}
    for y in range(0, 37, g):
        lamps |= {(0, y), (48, y)}
    return len(lamps)

