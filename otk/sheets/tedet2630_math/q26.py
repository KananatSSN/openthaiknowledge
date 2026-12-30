"""ข้อ 26 — A rhombus needs four cuts that are not sides of the sheet, one fold and one cut give only two. The answer is the option number.

``check`` folds each shape in its lines of symmetry; o lists the options by their corners in a 4 × 4 sheet."""
PARAMS = {'o': (((0, 0), (4, 0), (2, 4)), ((0, 2), (2, 1), (4, 2), (2, 3)), ((0, 0), (4, 0), (4, 2), (2, 4), (0, 2)), ((0, 0), (3, 0), (4, 1), (4, 4), (1, 4), (0, 3)), ((0, 0), (4, 0), (4, 4), (2, 2), (0, 4)))}
ANSWER = 2
VARIANTS = [{'o': (((0, 0), (4, 0), (2, 4)), ((0, 0), (4, 0), (4, 2), (2, 4), (0, 2)), ((0, 2), (2, 1), (4, 2), (2, 3)), ((0, 0), (3, 0), (4, 1), (4, 4), (1, 4), (0, 3)), ((0, 0), (4, 0), (4, 4), (2, 2), (0, 4)))}]


def solve(o=(((0, 0), (4, 0), (2, 4)), ((0, 2), (2, 1), (4, 2), (2, 3)), ((0, 0), (4, 0), (4, 2), (2, 4), (0, 2)), ((0, 0), (3, 0), (4, 1), (4, 4), (1, 4), (0, 3)), ((0, 0), (4, 0), (4, 4), (2, 2), (0, 4)))):
    def cuts(p):
        n = 0
        for (a, b), (c, d) in zip(p, p[1:] + p[:1]):
            n += not (a == c in (0, 4) or b == d in (0, 4))
        return n
    out = [k for k, p in enumerate(o, 1) if cuts(p) > 2]
    return out[0] if len(out) == 1 else None


def check(o=(((0, 0), (4, 0), (2, 4)), ((0, 2), (2, 1), (4, 2), (2, 3)), ((0, 0), (4, 0), (4, 2), (2, 4), (0, 2)), ((0, 0), (3, 0), (4, 1), (4, 4), (1, 4), (0, 3)), ((0, 0), (4, 0), (4, 4), (2, 2), (0, 4)))):
    folds = (lambda x, y: (4 - x, y), lambda x, y: (x, 4 - y), lambda x, y: (y, x), lambda x, y: (4 - y, 4 - x))
    def possible(p):
        edges = {frozenset(e) for e in zip(p, p[1:] + p[:1])}
        new = [e for e in edges if not any(all(v[i] == w for v in e) for i in (0, 1) for w in (0, 4))]
        for f in folds:
            turn = lambda e: frozenset(f(*v) for v in e)
            if {turn(e) for e in edges} == edges and len({frozenset((e, turn(e))) for e in new}) == 1:
                return True
        return False
    out = [k for k, p in enumerate(o, 1) if not possible(p)]
    return out[0] if len(out) == 1 else None

