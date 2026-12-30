"""ข้อ 17 — 40 small triangles; the three corners and the notches cannot be reached by hexagons.

``check`` fills the figure in the order of its rows and remembers what is left; s is the side of the large and of the small triangle."""
PARAMS = {'s': (6, 2)}
ANSWER = 11
VARIANTS = [{'s': (4, 2)}]


def figure(side, tail):
    # small triangles as sets of three lattice points (along the base, along the left side)
    left, cells = (side - tail) // 2, set()
    for i in range(side + 1):
        for j in range(-tail, side + 1):
            for t in (((i, j), (i + 1, j), (i, j + 1)), ((i + 1, j), (i + 1, j + 1), (i, j + 1))):
                body = all(y >= 0 and x + y <= side for x, y in t)
                if body or all(y <= 0 and x <= left + tail and x + y >= left for x, y in t):
                    cells.add(frozenset(t))
    return cells


def pieces(cells):
    ring = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
    out = set()
    for x, y in {p for t in cells for p in t}:
        fan = [frozenset(((x, y), (x + ring[k][0], y + ring[k][1]), (x + ring[k - 5][0], y + ring[k - 5][1]))) for k in range(6)]
        for size in (1, 2, 3, 6):
            for k in range(6):
                part = frozenset(fan[(k + m) % 6] for m in range(size))
                if part <= cells:
                    out.add(part)
    return out


def solve(s=(6, 2)):
    cells = frozenset(figure(*s))
    use = {c: sorted((p for p in pieces(cells) if c in p), key=len, reverse=True) for c in cells}


    def cover(free, left):
        if not free:
            return True
        if 6 * left < len(free):
            return False
        c = min(free, key=lambda t: sum(p <= free for p in use[t]))
        return any(p <= free and cover(free - p, left - 1) for p in use[c])


    return next(n for n in range(1, len(cells) + 1) if cover(cells, n))


def check(s=(6, 2)):
    cells = sorted(figure(*s), key=lambda t: (-min(y for _, y in t), min(x for x, _ in t), sorted(t)))
    bit = {c: 1 << k for k, c in enumerate(cells)}
    start = {}
    for part in pieces(set(cells)):
        mask = sum(bit[c] for c in part)
        start.setdefault(mask & -mask, []).append(mask)
    level, full, count = {0}, (1 << len(cells)) - 1, 0
    while full not in level:                  # level holds what can be covered with count pieces, first cells first
        count += 1
        level = {done | m for done in level for m in start[~done & (done + 1)] if not done & m}
    return count

