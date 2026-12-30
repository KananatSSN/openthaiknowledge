"""ข้อ 12 — 15 + 6 + 1 in one row, 6 + 1 in two and 1 in three.

``check`` tests all pairs of corners; r lists the numbers in the rows."""
PARAMS = {'r': (1, 3, 5)}
ANSWER = 30
VARIANTS = [{'r': (3, 5)}]


def solve(r=(1, 3, 5)):
    # columns by their height
    height = [sum(abs(c) <= n // 2 for n in r) for c in range(-(r[-1] // 2), r[-1] // 2 + 1)]
    total = 0
    for a in range(len(height)):
        low = height[a]
        for x in height[a:]:
            low = min(low, x)
            total += low * (low + 1) // 2
    return total


def check(r=(1, 3, 5)):
    cells = {(c, y) for y, n in enumerate(r) for c in range(-(n // 2), n // 2 + 1)}
    return sum(all((x, y) in cells for x in range(a, c + 1) for y in range(b, d + 1)) for a, b in cells for c, d in cells if a <= c and b <= d)

