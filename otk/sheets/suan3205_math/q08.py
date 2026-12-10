"""ข้อ 8 — only a rectangle's diagonal always cuts it into two right triangles; a rhombus, parallelogram or kite in general does not
(option 4).

The answer is the option. ``check`` builds a generic shape of each kind and tests both diagonals."""

PARAMS = {'tilt': 1.0}
ANSWER = 4
VARIANTS = [{'tilt': 0.5}, {'tilt': 1.5}, {'tilt': 2.0}]
NOTE = 'Generic shapes are used: a square is both a rhombus and a rectangle.'


def solve(tilt=1.0):
    sts = [False, False, False, True]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(tilt=1.0):
    import math
    def right_tris(P, i, j):
        k = [x for x in range(4) if x not in (i, j)]
        def has_right(a, b, c):
            for V, X, Y in ((a, b, c), (b, a, c), (c, a, b)):
                u, w = (X[0] - V[0], X[1] - V[1]), (Y[0] - V[0], Y[1] - V[1])
                if abs(u[0] * w[0] + u[1] * w[1]) < 1e-9:
                    return True
            return False
        return all(has_right(P[i], P[j], P[m]) for m in k)
    s = math.sqrt(1 + tilt * tilt)
    shapes = [[(0, 0), (s, 0), (s + 1, tilt), (1, tilt)], [(0, 0), (3, 0), (3 + tilt, 1.3), (tilt, 1.3)],
              [(0, 0), (1, tilt + 0.7), (0, 3), (-1, tilt + 0.7)], [(0, 0), (3, 0), (3, 1.3), (0, 1.3)]]
    sts = [right_tris(P, 0, 2) or right_tris(P, 1, 3) for P in shapes]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
