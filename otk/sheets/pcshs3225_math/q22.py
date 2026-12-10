"""ข้อ 2.7 — polyiamonds: with 2, 3, 4, 5, 6 triangles there are 1, 1, 3, 4, 12 shapes up to turning and flipping.

The answer is the number of shapes of ``n`` triangles. ``solve`` grows shapes and keeps a canonical form under the 12 symmetries;
``check`` lists shapes up to translation only and applies Burnside's lemma."""

PARAMS = {'n': 6}
ANSWER = 12
VARIANTS = [{'n': 4}, {'n': 5}, {'n': 7}]


def solve(n=6):
    rot = lambda p: (-p[1], p[0] + p[1])                 # 60° turn of lattice point i·e1 + j·e2
    ref = lambda p: (p[1], p[0])
    def tris(cell):
        a, b, o = cell
        return frozenset({(a, b), (a + 1, b), (a, b + 1)} if o == 0 else {(a + 1, b), (a, b + 1), (a + 1, b + 1)})
    def nbrs(cell):
        a, b, o = cell
        return [(a, b, 1), (a - 1, b, 1), (a, b - 1, 1)] if o == 0 else [(a, b, 0), (a + 1, b, 0), (a, b + 1, 0)]
    def canon(shape):
        best = None
        T = [frozenset(tris(c)) for c in shape]
        for f in range(12):
            cur = T
            for _ in range(f % 6):
                cur = [frozenset(rot(p) for p in t) for t in cur]
            if f >= 6:
                cur = [frozenset(ref(p) for p in t) for t in cur]
            pts = [p for t in cur for p in t]
            m = min(pts)
            key = tuple(sorted(tuple(sorted((p[0] - m[0], p[1] - m[1]) for p in t)) for t in cur))
            best = key if best is None or key < best else best
        return best

    shapes = {frozenset({(0, 0, 0)})}
    for _ in range(n - 1):
        nxt = {}
        for s in shapes:
            for c in s:
                for d in nbrs(c):
                    if d not in s:
                        t = s | {d}
                        nxt.setdefault(canon(t), t)
        shapes = set(nxt.values())
    return len({canon(s) for s in shapes})


def check(n=6):
    rot = lambda p: (-p[1], p[0] + p[1])                 # 60° turn of lattice point i·e1 + j·e2
    ref = lambda p: (p[1], p[0])
    def tris(cell):
        a, b, o = cell
        return frozenset({(a, b), (a + 1, b), (a, b + 1)} if o == 0 else {(a + 1, b), (a, b + 1), (a + 1, b + 1)})
    def nbrs(cell):
        a, b, o = cell
        return [(a, b, 1), (a - 1, b, 1), (a, b - 1, 1)] if o == 0 else [(a, b, 0), (a + 1, b, 0), (a, b + 1, 0)]
    def key(T):
        pts = [p for t in T for p in t]
        m = min(pts)
        return frozenset(frozenset((p[0] - m[0], p[1] - m[1]) for p in t) for t in T)

    fixed = {key([tris((0, 0, 0))])}
    cells_of = {key([tris((0, 0, 0))]): frozenset({(0, 0, 0)})}
    for _ in range(n - 1):
        new = {}
        for k, s in cells_of.items():
            for c in s:
                for d in nbrs(c):
                    if d not in s:
                        t = s | {d}
                        kk = key([tris(x) for x in t])
                        new.setdefault(kk, t)
        cells_of = new
        fixed = set(new)
    total = 0
    for k in fixed:
        for f in range(12):
            cur = list(k)
            for _ in range(f % 6):
                cur = [frozenset(rot(p) for p in t) for t in cur]
            if f >= 6:
                cur = [frozenset(ref(p) for p in t) for t in cur]
            total += key(cur) == k
    assert total % 12 == 0
    return total // 12
