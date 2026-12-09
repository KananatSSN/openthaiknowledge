"""ข้อ 3.3.2 — steps (±2, 0) or (0, ±1), 7 steps, ending at distance 5: the end points are (0, ±5) and (±4, ±3); counting move multisets
with multinomials gives 1078.

The answer is the count. ``solve`` sums multinomials over the numbers of E, W, N, S moves; ``check`` runs a position count.
"""

from math import factorial

PARAMS = {"steps": 7, "dist": 5}
ANSWER = 1078
VARIANTS = [{"dist": 1}, {"steps": 5, "dist": 3}, {"steps": 6, "dist": 2}]


def solve(steps=7, dist=5):
    out = 0
    for e in range(steps + 1):
        for w in range(steps + 1 - e):
            for n in range(steps + 1 - e - w):
                s = steps - e - w - n
                x, y = 2 * (e - w), n - s
                if x * x + y * y == dist * dist:
                    out += factorial(steps) // (factorial(e) * factorial(w) * factorial(n) * factorial(s))
    return out


def check(steps=7, dist=5):
    pos = {(0, 0): 1}
    for _ in range(steps):
        nxt = {}
        for (x, y), c in pos.items():
            for dx, dy in ((2, 0), (-2, 0), (0, 1), (0, -1)):
                nxt[(x + dx, y + dy)] = nxt.get((x + dx, y + dy), 0) + c
        pos = nxt
    return sum(c for (x, y), c in pos.items() if x * x + y * y == dist * dist)
