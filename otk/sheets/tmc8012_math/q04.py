"""ข้อ 4 — IT = CM = (6, 1) and IC = (−1, 3): a parallelogram with unequal sides (√37, √10) and no right angle.

``check`` measures sides and diagonals; the point T is the parameter, and M moves with it."""
PARAMS = {'T': (4, 0)}
ANSWER = 'ด้านขนาน'
VARIANTS = [{'T': (1, 0)}, {'T': (4, 1)}]


def solve(T=(4, 0)):
    u, v = (T[0] + 2, T[1] + 1), (-1, 3)
    right = u[0] * v[0] + u[1] * v[1] == 0
    equal = u[0] ** 2 + u[1] ** 2 == 10
    return {(0, 0): 'ด้านขนาน', (1, 0): 'มุมฉาก', (0, 1): 'ขนมเปียกปูน', (1, 1): 'จัตุรัส'}[right, equal]


def check(T=(4, 0)):
    i, t, c = (-2, -1), T, (-3, 2)
    m = (3 + T[0] - 4, 3 + T[1])

    def far(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    sides = [far(i, t), far(t, m), far(m, c), far(c, i)]
    assert sides[0] == sides[2] and sides[1] == sides[3]
    equal, right = sides[0] == sides[1], far(i, m) == far(t, c)
    if equal and right:
        return 'จัตุรัส'
    return 'ขนมเปียกปูน' if equal else 'มุมฉาก' if right else 'ด้านขนาน'
