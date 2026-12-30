"""ข้อ 30 — 4 + 4 + 3 ways with one diagonal each.

``check`` counts the ways with every number of diagonals; e lists the lines."""
PARAMS = {'e': [(0, 0, 6, 0), (0, 2, 6, 2), (0, 3, 6, 3), (0, 4, 6, 4), (2, 1, 6, 1), (0, 0, 0, 4), (2, 0, 2, 4), (5, 0, 5, 4), (6, 0, 6, 4), (1, 2, 1, 3), (3, 0, 3, 1), (3, 2, 3, 3), (4, 2, 4, 4), (1, 2, 2, 3), (4, 2, 5, 3), (5, 1, 6, 2)]}
ANSWER = 11
VARIANTS = [{'e': [(0, 0, 6, 0), (0, 2, 6, 2), (0, 3, 6, 3), (0, 4, 6, 4), (2, 1, 6, 1), (0, 0, 0, 4), (2, 0, 2, 4), (5, 0, 5, 4), (6, 0, 6, 4), (1, 2, 1, 3), (3, 0, 3, 1), (3, 2, 3, 3), (4, 2, 4, 4), (1, 2, 2, 3), (4, 2, 5, 3)]}]


def solve(e=[(0, 0, 6, 0), (0, 2, 6, 2), (0, 3, 6, 3), (0, 4, 6, 4), (2, 1, 6, 1), (0, 0, 0, 4), (2, 0, 2, 4), (5, 0, 5, 4), (6, 0, 6, 4), (1, 2, 1, 3), (3, 0, 3, 1), (3, 2, 3, 3), (4, 2, 4, 4), (1, 2, 2, 3), (4, 2, 5, 3), (5, 1, 6, 2)]):
    best = {(0, 0): (0, 1)}
    roads = set()
    for a, b, c, d in e:
        n = max(c - a, d - b)
        u, v = (c - a) // n, (d - b) // n
        roads |= {(a + k * u, b + k * v, u, v) for k in range(n)}
    for x, y in sorted(((x, y) for x in range(7) for y in range(5)), key=sum):
        if (x, y) == (0, 0):
            continue
        into = [(best[x - u, y - v][0] + 1 + 0.4142 * (u * v), best[x - u, y - v][1]) for u, v in ((1, 0), (0, 1), (1, 1)) if (x - u, y - v, u, v) in roads and (x - u, y - v) in best]
        if into:
            least = min(t for t, _ in into)
            best[x, y] = (least, sum(n for t, n in into if t - least < 1e-6))
    return best[6, 4][1]


def check(e=[(0, 0, 6, 0), (0, 2, 6, 2), (0, 3, 6, 3), (0, 4, 6, 4), (2, 1, 6, 1), (0, 0, 0, 4), (2, 0, 2, 4), (5, 0, 5, 4), (6, 0, 6, 4), (1, 2, 1, 3), (3, 0, 3, 1), (3, 2, 3, 3), (4, 2, 4, 4), (1, 2, 2, 3), (4, 2, 5, 3), (5, 1, 6, 2)]):
    from_to = {}
    for a, b, c, d in e:
        n = max(c - a, d - b)
        for k in range(n):
            p = (a + k * (c - a) // n, b + k * (d - b) // n)
            from_to.setdefault(p, []).append((a + (k + 1) * (c - a) // n, b + (k + 1) * (d - b) // n))
    # a way with more diagonals has fewer steps and is shorter
    tally = {}


    def walk(p, steps):
        if p == (6, 4):
            tally[steps] = tally.get(steps, 0) + 1
        for r in from_to.get(p, ()):
            walk(r, steps + 1)


    walk((0, 0), 0)
    return tally[min(tally)]
