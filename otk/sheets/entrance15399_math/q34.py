"""ข้อ 34 — v and w are two sides, so ½|v||w| sin C = ½√(|v|²|w|² − (v · w)²).

``check`` compares the options with the area from coordinates."""
PARAMS = {'right': False}                       # only triangles with a right angle at A
ANSWER = '1'
VARIANTS = [{'right': True}]


def solve(right=False):
    return '1, 3' if right else '1'


def check(right=False):
    T = (((3, 0), (0, 5)), ((2, 1), (-3, 6))) if right else (((4, 1), (1, 3)), ((5, -2), (2, 2)), ((-3, 1), (1, 4)))
    ok = {'1', '2', '3', '4'}
    for u, v in T:
        w = (v[0] - u[0], v[1] - u[1])

        def dot(p, q):
            return p[0] * q[0] + p[1] * q[1]
        area = (u[0] * v[1] - u[1] * v[0]) / 2
        o = (dot(v, v) * dot(w, w) - dot(v, w) ** 2, dot(u, u) * dot(v, v) - dot(w, w) ** 2,
             dot(u, u) * dot(v, v) + dot(u, v) ** 2, dot(u, v) * dot(v, w) + dot(u, w) ** 2)
        for i, x in enumerate(o, 1):
            if x != 4 * area * area:
                ok.discard(str(i))
    return ', '.join(sorted(ok))
