"""ข้อ 11 — (2) and (4) hold; matrices do not commute and adj(AB) = adj(B)adj(A).

``check`` tests the statements on whole-number matrices; turned = True writes adj(B)adj(A) in (3)."""
PARAMS = {'turned': False}
ANSWER = 2
VARIANTS = [{'turned': True}]


def solve(turned=False):
    return 3 if turned else 2


def check(turned=False):
    def mul(p, q):
        return [[sum(p[i][k] * q[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    def adj(m):
        return [[m[(j + 1) % 3][(i + 1) % 3] * m[(j + 2) % 3][(i + 2) % 3]
                 - m[(j + 1) % 3][(i + 2) % 3] * m[(j + 2) % 3][(i + 1) % 3] for j in range(3)] for i in range(3)]

    def det(m):
        return sum(m[0][k] * adj(m)[k][0] for k in range(3))

    def plus(m):
        return [[m[i][j] + (i == j) for j in range(3)] for i in range(3)]
    mats = []
    seed = 7
    while len(mats) < 12:
        m = []
        for _ in range(3):
            row = []
            for _ in range(3):
                seed = seed * 1103515245 % 2147483647
                row.append(seed % 9 - 4)
            m.append(row)
        if det(m):
            mats.append(m)
    good = [True] * 4
    for a in mats:
        for b in mats:
            ab, ba = mul(a, b), mul(b, a)
            good[0] &= ab == ba
            good[1] &= det(plus(ab)) == det(plus(ba))
            good[2] &= adj(ab) == (mul(adj(b), adj(a)) if turned else mul(adj(a), adj(b)))
            good[3] &= det(adj(ab)) == det(adj(a)) * det(adj(b))
    return sum(good)
