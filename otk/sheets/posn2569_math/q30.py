"""ข้อ 30 — each side has 12 placements of the 1 × 4 strip clear of the diagonal; 86 of the 144 pairs share no row and no column, so
the probability is 43/72 and 100a + b = 4372.

The answer is 100a + b for an n × n board and strips of length L. ``solve`` works with row and column intervals; ``check`` with
cell sets and the corner-touch rule."""

PARAMS = {'n': 8, 'L': 4}
ANSWER = 4372
VARIANTS = [{'L': 3}, {'n': 9}, {'n': 10, 'L': 5}]
NOTE = 'Strips may not touch the diagonal even at a corner (condition 3).'


def solve(n=8, L=4):
    from fractions import Fraction as Fr
    def places(upper):
        out = []
        for h, w in ((1, L), (L, 1)):
            for r in range(n - h + 1):
                for c in range(n - w + 1):
                    if (c > r + h - 1 + 1) if upper else (r > c + w - 1 + 1):
                        out.append((r, r + h, c, c + w))
        return out
    up, dn = places(True), places(False)
    fav = sum(1 for a in up for b in dn if (a[1] <= b[0] or b[1] <= a[0]) and (a[3] <= b[2] or b[3] <= a[2]))
    p = Fr(fav, len(up) * len(dn))
    return 100 * p.numerator + p.denominator


def check(n=8, L=4):
    from fractions import Fraction as Fr
    def strips():
        for r in range(n):
            for c in range(n):
                if c + L <= n:
                    yield frozenset((r, c + j) for j in range(L))
                if r + L <= n:
                    yield frozenset((r + j, c) for j in range(L))
    def side(cells):
        # corner (x, y) of cell (row, col) at x = col or col + 1, y = row or row + 1; diagonal is x = y
        if any(cx == cy for (rr, cc) in cells for cx in (cc, cc + 1) for cy in (rr, rr + 1)):
            return None
        rr, cc = next(iter(cells))
        return "up" if cc > rr else "down"
    up = [s for s in strips() if side(s) == "up"]
    dn = [s for s in strips() if side(s) == "down"]
    fav = sum(1 for a in up for b in dn
              if not ({r for r, _ in a} & {r for r, _ in b}) and not ({c for _, c in a} & {c for _, c in b}))
    p = Fr(fav, len(up) * len(dn))
    return 100 * p.numerator + p.denominator
