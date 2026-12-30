"""ข้อ 25 — 8 edges with 14 lamps inside, and 5 corners.

``check`` counts the lamps edge by edge; g is the gap."""
PARAMS = {'g': 14}
ANSWER = 117
VARIANTS = [{'g': 21}]


def solve(g=14):
    return 8 * (210 // g - 1) + 5


def check(g=14):
    edges = [('top', k) for k in range(4)] + [(k, (k + 1) % 4) for k in range(4)]
    lamps = set()
    for a, b in edges:
        for d in range(0, 211, g):
            lamps.add(a if d == 0 else b if d == 210 else (a, b, d))
    return len(lamps)

