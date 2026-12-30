"""ข้อ 25 — Three short and five long tiles for 21 squares.

``check`` covers the squares in every way; h lists the open squares, row and column."""
PARAMS = {'h': [[1, 1], [1, 4], [2, 2]]}
ANSWER = 3
VARIANTS = [{'h': [[1, 1], [2, 2]]}]


def solve(h=[[1, 1], [1, 4], [2, 2]]):
    cells = 24 - len(h)
    free = {(r, c) for r in range(4) for c in range(6) if [r, c] not in h}
    def fill(s, short, long):
        if not s:
            return True
        r, c = min(s)
        for size, left in ((3, long), (2, short)):
            for a, b in ((0, 1), (1, 0)):
                t = {(r + a * k, c + b * k) for k in range(size)}
                if left and t <= s and fill(s - t, short - (size == 2), long - (size == 3)):
                    return True
        return False
    return next(a for a in range(13) if (cells - 2 * a) % 3 == 0 and 2 * a <= cells and fill(free, a, (cells - 2 * a) // 3))


def check(h=[[1, 1], [1, 4], [2, 2]]):
    holes = {6 * r + c for r, c in h}
    ways = {frozenset(holes): {(0, 0)}}
    best = []
    while ways:
        s = min(ways, key=len)
        got = ways.pop(s)
        if len(s) == 24:
            best += got
            continue
        x = min(set(range(24)) - s)
        for size in (2, 3):
            for t in ([x + k for k in range(size)] if x % 6 + size <= 6 else [], [x + 6 * k for k in range(size)] if x + 6 * size - 6 < 24 else []):
                if t and not s & set(t):
                    ways.setdefault(s | set(t), set()).update((n + 1, a + (size == 2)) for n, a in got)
    least = min(best)[0]
    fits = {a for n, a in best if n == least}
    return fits.pop() if len(fits) == 1 else None

