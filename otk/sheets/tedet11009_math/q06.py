"""ข้อ 6 — The cut-off piece has 5 faces, the rest 7.

``check`` cuts the faces of the box in coordinates; t is the place of M and N on BC and CD measured from C."""
PARAMS = {'t': 0.5}
ANSWER = 12
VARIANTS = [{'t': 1}]


def solve(t=0.5):
    return 12 if t < 1 else 10


def check(t=0.5):
    # A = (0, 0, 1), B = (1, 0, 1), C = (1, 1, 1), D = (0, 1, 1); the plane holds M, F, H, N
    P = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
    M, F, H = (1, 1 - t, 1), (1, 0, 0), (0, 1, 0)
    u, v = [[a - b for a, b in zip(w, F)] for w in (M, H)]
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    side = {p: sum(c * (a - b) for c, a, b in zip(n, p, F)) for p in P}
    sharp = 1e-9
    count = 2                                    # the cut itself on both pieces
    for axis in range(3):
        for value in (0, 1):
            s = [side[p] for p in P if p[axis] == value]
            count += (max(s) > sharp) + (min(s) < -sharp)
    return count

