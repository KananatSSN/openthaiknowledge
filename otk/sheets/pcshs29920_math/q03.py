"""ข้อ 1.3 — the first column gives the magic sum 90; the diagonal 15 + T + 45 gives T = 30, then A = 35, M = 40, H = 10, S = 20:
total 135.

The answer is M + A + T + H + S. ``g`` is the grid with None for the letters. ``solve`` fills cells one line at a time; ``check`` solves
the eight line equations with numpy."""

PARAMS = {'g': ((15, None, None), (50, None, None), (25, None, 45))}
ANSWER = 135
VARIANTS = [{'g': ((20, None, None), (45, None, None), (25, None, 40))}, {'g': ((25, None, None), (65, None, None), (30, None, 55))}, {'g': ((12, None, None), (31, None, None), (17, None, 28))}]


def solve(g=((15, None, None), (50, None, None), (25, None, 45))):
    G = [list(r) for r in g]
    S = sum(G[i][0] for i in range(3))
    lines = [[(i, j) for j in range(3)] for i in range(3)] + [[(i, j) for i in range(3)] for j in range(3)] + \
        [[(i, i) for i in range(3)], [(i, 2 - i) for i in range(3)]]
    changed = True
    while changed:
        changed = False
        for ln in lines:
            empty = [c for c in ln if G[c[0]][c[1]] is None]
            if len(empty) == 1:
                i, j = empty[0]
                G[i][j] = S - sum(G[a][b] for a, b in ln if (a, b) != (i, j))
                changed = True
    return sum(G[i][j] for i in range(3) for j in range(3) if g[i][j] is None)


def check(g=((15, None, None), (50, None, None), (25, None, 45))):
    import numpy as np
    cells = [(i, j) for i in range(3) for j in range(3) if g[i][j] is None]
    lines = [[(i, j) for j in range(3)] for i in range(3)] + [[(i, j) for i in range(3)] for j in range(3)] + \
        [[(i, i) for i in range(3)], [(i, 2 - i) for i in range(3)]]
    A, b = [], []
    for ln in lines:                                 # line sum − magic sum S = 0; unknowns: cells + S
        A.append([1.0 if c in ln else 0.0 for c in cells] + [-1.0])
        b.append(-float(sum(g[i][j] for i, j in ln if g[i][j] is not None)))
    x = np.linalg.lstsq(np.array(A), np.array(b), rcond=None)[0]
    assert np.allclose(np.array(A) @ x, b)
    return int(round(sum(x[:-1])))
