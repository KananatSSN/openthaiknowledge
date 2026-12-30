"""ข้อ 6 — The second has four rectangles and the fourth both triangles on one side.

``check`` uses the normals of the faces; n lists the nets: each piece hangs on an earlier one at its left, right, upper or lower side."""
PARAMS = {'n': (('S', 'S0r', 'T1u', 'T1d', 'S2r'), ('T', 'S0l', 'S0r', 'S2u', 'S0d'), ('S', 'S0r', 'S1r', 'T0u', 'T2d'), ('S', 'S0r', 'S1r', 'T0u', 'T2u'), ('S', 'T0u', 'T0d', 'S1l', 'S2r'))}
ANSWER = 2
VARIANTS = [{'n': (('S', 'S0r', 'T1u', 'T1d', 'S2r'), ('S', 'S0r', 'S1r', 'T0u', 'T2d'), ('S', 'S0r', 'S1r', 'T0u', 'T2u'), ('S', 'T0u', 'T0d', 'S1l', 'S2r'))}]


def solve(n=(('S', 'S0r', 'T1u', 'T1d', 'S2r'), ('T', 'S0l', 'S0r', 'S2u', 'S0d'), ('S', 'S0r', 'S1r', 'T0u', 'T2d'), ('S', 'S0r', 'S1r', 'T0u', 'T2u'), ('S', 'T0u', 'T0d', 'S1l', 'S2r'))):
    bad = 0
    for net in n:
        if sorted(x[0] for x in net) != ['S', 'S', 'S', 'T', 'T']:
            bad += 1
            continue
        place, under = [('S', 0)], [0]            # sides 0, 1, 2 round the prism, and the ends u and d
        for x in net[1:]:
            k, way = int(x[1]), x[2]
            if x[0] == 'T':
                place.append(('T', way))
                under.append(place[k][1])
            else:
                place.append(('S', (under[k] + (1 if way == 'r' else -1)) % 3))
                under.append(place[-1][1])
        bad += len(set(place)) < 5
    return bad


def check(n=(('S', 'S0r', 'T1u', 'T1d', 'S2r'), ('T', 'S0l', 'S0r', 'S2u', 'S0d'), ('S', 'S0r', 'S1r', 'T0u', 'T2d'), ('S', 'S0r', 'S1r', 'T0u', 'T2u'), ('S', 'T0u', 'T0d', 'S1l', 'S2r'))):
    bad = 0
    turn = {'l': -120, 'r': 120, 'u': 0, 'd': 0}
    for net in n:
        angle, normal = [0], [0 if net[0] == 'S' else None]
        for x in net[1:]:
            a = angle[int(x[1])] + turn[x[2]]
            angle.append(a)
            normal.append(a % 360 if x[0] == 'S' else 'up' if x[2] == 'u' else 'down')
        bad += not all(normal.count(v) == 1 for v in (0, 120, 240, 'up', 'down'))
    return bad

