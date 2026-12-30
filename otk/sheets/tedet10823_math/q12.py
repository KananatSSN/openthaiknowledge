"""ข้อ 12 — The vessel narrows, stays and widens, so the level rises faster and faster, evenly, and then slower. The answer is the option number.

``check`` fills the vessel step by step; r lists the radii of the profile from the bottom."""
PARAMS = {'r': (6, 3, 3, 6)}
ANSWER = 4
VARIANTS = [{'r': (3, 6, 6, 3)}]


def solve(r=(6, 3, 3, 6)):
    return {(6, 3, 3, 6): 4, (3, 6, 6, 3): 5}[r]


def check(r=(6, 3, 3, 6)):
    speed = []
    for i in range(300):
        z = i / 100
        k = int(z)
        rad = r[k] + (r[k + 1] - r[k]) * (z - k)
        speed.append(1 / rad ** 2)
    kind = []
    for k in range(3):
        a, b = speed[100 * k + 5], speed[100 * k + 95]
        kind.append(0 if abs(a - b) < 1e-12 else 1 if b > a else -1)
    return {(0, 0, 0): 1, (1, 1, 1): 2, (-1, -1, -1): 3, (1, 0, -1): 4, (-1, 0, 1): 5}[tuple(kind)]

