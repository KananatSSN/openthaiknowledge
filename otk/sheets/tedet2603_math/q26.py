"""ข้อ 26 — With the side vector (a, b): 3a + b = 7 and 3a + 2b = 8, so a = 2, b = 1 and d² = 5.

``check`` places the squares and measures the box; w and h are the 7 and the 8."""
PARAMS = {'w': 7, 'h': 8}
ANSWER = 5
VARIANTS = [{'w': 10, 'h': 11}]


def solve(w=7, h=8):
    b = h - w
    a = (w - b) // 3
    return a * a + b * b


def check(w=7, h=8):
    # squares in the tilted grid: column, row
    cells = ((0, 0), (0, 1), (1, 1), (2, 1), (1, 2))
    out = set()
    for a in range(1, 12):
        for b in range(a):
            p = [((i + s) * a - (j + t) * b, (i + s) * b + (j + t) * a) for i, j in cells for s in (0, 1) for t in (0, 1)]
            x, y = [v[0] for v in p], [v[1] for v in p]
            if (max(x) - min(x), max(y) - min(y)) == (w, h):
                out.add(a * a + b * b)
    return out.pop() if len(out) == 1 else None

