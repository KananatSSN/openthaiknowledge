"""ข้อ 28 — 2, 4, 6, 8, 12 and 16; a strip one square wide cannot take the large triangles, so 10 and 14 fail.

``check`` argues with the strips; b is the number of large triangles."""
PARAMS = {'b': 2}
ANSWER = 6
VARIANTS = [{'b': 1}]


PIECE = {'big': ((0, 0), (2, 0), (0, 2)), 'middle': ((0, 0), (2, 0), (1, 1)), 'square': ((0, 0), (1, 0), (1, 1), (0, 1)),
         'slanted': ((0, 0), (1, 0), (2, 1), (1, 1)), 'small': ((0, 0), (1, 0), (0, 1))}


def quarters(p):
    """The quarters of the unit squares (cut by both diagonals) inside a figure."""
    out = set()
    for i in range(min(x for x, _ in p), max(x for x, _ in p)):
        for j in range(min(y for _, y in p), max(y for _, y in p)):
            for k, (a, b) in enumerate(((3, 1), (5, 3), (3, 5), (1, 3))):
                x, y, inside = i + a / 6, j + b / 6, False
                for m in range(len(p)):
                    (ax, ay), (bx, by) = p[m - 1], p[m]
                    if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax:
                        inside = not inside
                if inside:
                    out.add((i, j, k))
    return frozenset(out)


def forms(p):
    out = set()
    for k in range(8):
        t = [(-x if k & 1 else x, -y if k & 2 else y) for x, y in p]
        out.add(quarters([(y, x) if k & 4 else (x, y) for x, y in t]))
    return out


FORMS = {name: forms(p) for name, p in PIECE.items()}


def fits(left, big, others=('middle', 'slanted', 'square', 'small', 'small')):
    if not left:
        return True
    stock = ('big',) * big + others
    i, j, k = min(left)
    for name in dict.fromkeys(stock):
        rest = list(stock)
        rest.remove(name)
        for form in FORMS[name]:
            for a, b, c in form:
                if c == k:
                    moved = {(x + i - a, y + j - b, z) for x, y, z in form}
                    if moved <= left and fits(left - moved, rest.count('big'), tuple(x for x in rest if x != 'big')):
                        return True
    return False


def solve(b=2):
    total = 4 * b + 8
    areas = set()
    for m in range(1, total + 1):
        for n in range(m, total + 1):
            if 2 * m * n <= total and 2 * m * n not in areas and fits(quarters([(0, 0), (m, 0), (m, n), (0, n)]), b):
                areas.add(2 * m * n)          # sides along the short sides of the small triangle
            if 4 * m * n <= total and 4 * m * n not in areas and fits(quarters([(0, 0), (m, m), (m - n, m + n), (-n, n)]), b):
                areas.add(4 * m * n)          # sides along its long side
    return len(areas)


def check(b=2):
    small = 2 + 1 + 1 + 2 + 2
    areas = set()
    for m in range(1, 9):
        for n in range(m, 9):
            if 2 * m * n <= (small if m == 1 else small + 4 * b):
                areas.add(2 * m * n)
    return len(areas)

