"""ข้อ 24 — A circle through three corners of the hole in picture 5 also passes through the fourth. The answer is the option number.

``check`` looks at the corners inside each circle; o lists the shaded squares."""
PARAMS = {'o': [[(2, 2), (2, 3), (3, 2), (3, 3)], [(1, 1), (1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 3), (4, 1), (4, 2), (4, 3)], [(1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (3, 2)], [(1, 1), (1, 2), (1, 3), (2, 1), (2, 4), (3, 1), (3, 2), (3, 3)], [(1, 2), (1, 3), (2, 1), (2, 4), (3, 1), (3, 4), (4, 2), (4, 3), (4, 4)]]}
ANSWER = 5
VARIANTS = [{'o': [[(1, 1), (1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 3), (4, 1), (4, 2), (4, 3)], [(1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (3, 2)], [(1, 1), (1, 2), (1, 3), (2, 1), (2, 4), (3, 1), (3, 2), (3, 3)], [(1, 2), (1, 3), (2, 1), (2, 4), (3, 1), (3, 4), (4, 2), (4, 3), (4, 4)], [(2, 2), (2, 3), (3, 2), (3, 3)]]}]


def solve(o=[[(2, 2), (2, 3), (3, 2), (3, 3)], [(1, 1), (1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 3), (4, 1), (4, 2), (4, 3)], [(1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (3, 2)], [(1, 1), (1, 2), (1, 3), (2, 1), (2, 4), (3, 1), (3, 2), (3, 3)], [(1, 2), (1, 3), (2, 1), (2, 4), (3, 1), (3, 4), (4, 2), (4, 3), (4, 4)]]):
    # quarter units: nearest and farthest point of a square from the centre
    def possible(s):
        s = set(map(tuple, s))
        for y in range(4, 21):
            for x in range(4, 21):
                lo, hi, other = 0, 10 ** 6, []
                for r in range(6):
                    for c in range(6):
                        far = max(abs(4 * r - y), abs(4 * r + 4 - y)) ** 2 + max(abs(4 * c - x), abs(4 * c + 4 - x)) ** 2
                        near = max(4 * r - y, 0, y - 4 * r - 4) ** 2 + max(4 * c - x, 0, x - 4 * c - 4) ** 2
                        if (r, c) in s:
                            lo, hi = max(lo, near), min(hi, far)
                        else:
                            other.append((near, far))
                if any(all(2 * near >= t or 2 * far <= t for near, far in other) for t in range(2 * lo + 1, 2 * hi)):
                    return True
        return False


    return next(k for k, s in enumerate(o, 1) if not possible(s))


def check(o=[[(2, 2), (2, 3), (3, 2), (3, 3)], [(1, 1), (1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 3), (4, 1), (4, 2), (4, 3)], [(1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (3, 2)], [(1, 1), (1, 2), (1, 3), (2, 1), (2, 4), (3, 1), (3, 2), (3, 3)], [(1, 2), (1, 3), (2, 1), (2, 4), (3, 1), (3, 4), (4, 2), (4, 3), (4, 4)]]):
    def crossed(r, c, x, y, t):
        d = [(4 * (r + i) - y) ** 2 + (4 * (c + j) - x) ** 2 for i in (0, 1) for j in (0, 1)]
        if max(d) <= t:
            return False
        # some of the disc lies in the square: a corner, the centre or an extreme point
        if min(d) < t or (4 * r < y < 4 * r + 4 and 4 * c < x < 4 * c + 4):
            return True
        across = 4 * c < x < 4 * c + 4 and min(abs(4 * r - y), abs(4 * r + 4 - y)) ** 2 < t
        return across or (4 * r < y < 4 * r + 4 and min(abs(4 * c - x), abs(4 * c + 4 - x)) ** 2 < t)


    for k, s in enumerate(o, 1):
        s = {tuple(p) for p in s}
        cells = sorted(((r, c) for r in range(6) for c in range(6)), key=lambda p: p not in s)
        rows, cols = [r for r, _ in s], [c for _, c in s]
        # the centre is under the middle of the shaded part, give or take one square
        ys, xs = 2 * (min(rows) + max(rows) + 1), 2 * (min(cols) + max(cols) + 1)
        if not any(all(crossed(r, c, x, y, t / 2) == ((r, c) in s) for r, c in cells)
                   for y in range(ys - 4, ys + 5) for x in range(xs - 4, xs + 5) for t in range(1, 160)):
            return k

