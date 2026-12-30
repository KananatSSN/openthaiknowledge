"""ข้อ 9 — Nets 3, 7, 8, 9 and 10.

``check`` folds every net up in space; nets start at one square, and the pieces follow clockwise from the joining side."""
PARAMS = {'nets': [('s', 0, ('s', 0, 0, ('t', 0, 0)), 0, ('s', 0, 0, ('t', 0, 0))), ('s', ('t', ('s', 0, 0, 0), ('s', 0, 0, 0)), 0, ('t', 0, 0), 0), ('s', ('t', 0, 0), 0, ('s', 0, 0, 0), ('s', 0, ('t', 0, 0), 0)), ('s', ('t', 0, ('s', 0, 0, 0)), 0, ('t', 0, ('s', 0, 0, 0)), 0), ('s', 0, ('s', ('t', 0, 0), 0, 0), ('t', 0, ('s', 0, 0, 0)), 0), ('s', ('s', 0, 0, 0), ('t', 0, 0), 0, ('t', ('s', 0, 0, 0), 0)), ('s', ('s', 0, ('t', 0, 0), 0), ('t', 0, 0), 0, 0), ('s', ('t', 0, ('s', ('t', 0, 0), 0, 0)), 0, 0, ('s', 0, 0, 0)), ('s', ('t', 0, 0), 0, ('t', 0, ('s', 0, ('s', 0, 0, 0), 0)), 0), ('s', ('s', 0, ('s', 0, 0, 0), 0), ('t', 0, 0), ('s', 0, 0, ('t', 0, 0)), 0)]}
ANSWER = 5
VARIANTS = [{'nets': [('s', 0, ('s', 0, 0, ('t', 0, 0)), 0, ('s', 0, 0, ('t', 0, 0))), ('s', ('t', ('s', 0, 0, 0), ('s', 0, 0, 0)), 0, ('t', 0, 0), 0), ('s', ('t', 0, 0), 0, ('s', 0, 0, 0), ('s', 0, ('t', 0, 0), 0)), ('s', ('t', 0, ('s', 0, 0, 0)), 0, ('t', 0, ('s', 0, 0, 0)), 0), ('s', 0, ('s', ('t', 0, 0), 0, 0), ('t', 0, ('s', 0, 0, 0)), 0), ('s', ('s', 0, 0, 0), ('t', 0, 0), 0, ('t', ('s', 0, 0, 0), 0)), ('s', ('s', 0, ('t', 0, 0), 0), ('t', 0, 0), 0, 0), ('s', ('t', 0, ('s', ('t', 0, 0), 0, 0)), 0, 0, ('s', 0, 0, 0)), ('s', ('t', 0, 0), 0, ('t', 0, ('s', 0, ('s', 0, 0, 0), 0)), 0)]}]


def solve(nets=[('s', 0, ('s', 0, 0, ('t', 0, 0)), 0, ('s', 0, 0, ('t', 0, 0))), ('s', ('t', ('s', 0, 0, 0), ('s', 0, 0, 0)), 0, ('t', 0, 0), 0), ('s', ('t', 0, 0), 0, ('s', 0, 0, 0), ('s', 0, ('t', 0, 0), 0)), ('s', ('t', 0, ('s', 0, 0, 0)), 0, ('t', 0, ('s', 0, 0, 0)), 0), ('s', 0, ('s', ('t', 0, 0), 0, 0), ('t', 0, ('s', 0, 0, 0)), 0), ('s', ('s', 0, 0, 0), ('t', 0, 0), 0, ('t', ('s', 0, 0, 0), 0)), ('s', ('s', 0, ('t', 0, 0), 0), ('t', 0, 0), 0, 0), ('s', ('t', 0, ('s', ('t', 0, 0), 0, 0)), 0, 0, ('s', 0, 0, 0)), ('s', ('t', 0, 0), 0, ('t', 0, ('s', 0, ('s', 0, 0, 0), 0)), 0), ('s', ('s', 0, ('s', 0, 0, 0), 0), ('t', 0, 0), ('s', 0, 0, ('t', 0, 0)), 0)]):
    # the faces of the prism with their neighbours in clockwise order
    ring = {'top': ['L0', 'L2', 'L1'], 'low': ['L0', 'L1', 'L2'], 'L0': ['top', 'L1', 'low', 'L2'],
            'L1': ['top', 'L2', 'low', 'L0'], 'L2': ['top', 'L0', 'low', 'L1']}


    def lay(piece, face, sides, seen):
        # sides: the neighbours of the face in the order of the children
        if (piece[0] == 's') != (face[0] == 'L' and face != 'low'):
            return None
        seen.append(face)
        for child, other in zip(piece[1:], sides):
            if child:
                k = ring[other].index(face)
                if lay(child, other, ring[other][k + 1:] + ring[other][:k], seen) is None:
                    return None
        return seen


    def folds(net):
        for k in range(4):
            got = lay(net, 'L0', ring['L0'][k:] + ring['L0'][:k], [])
            if got and sorted(got) == sorted(ring):
                return True
        return False


    return sum(not folds(n) for n in nets)


def check(nets=[('s', 0, ('s', 0, 0, ('t', 0, 0)), 0, ('s', 0, 0, ('t', 0, 0))), ('s', ('t', ('s', 0, 0, 0), ('s', 0, 0, 0)), 0, ('t', 0, 0), 0), ('s', ('t', 0, 0), 0, ('s', 0, 0, 0), ('s', 0, ('t', 0, 0), 0)), ('s', ('t', 0, ('s', 0, 0, 0)), 0, ('t', 0, ('s', 0, 0, 0)), 0), ('s', 0, ('s', ('t', 0, 0), 0, 0), ('t', 0, ('s', 0, 0, 0)), 0), ('s', ('s', 0, 0, 0), ('t', 0, 0), 0, ('t', ('s', 0, 0, 0), 0)), ('s', ('s', 0, ('t', 0, 0), 0), ('t', 0, 0), 0, 0), ('s', ('t', 0, ('s', ('t', 0, 0), 0, 0)), 0, 0, ('s', 0, 0, 0)), ('s', ('t', 0, 0), 0, ('t', 0, ('s', 0, ('s', 0, 0, 0), 0)), 0), ('s', ('s', 0, ('s', 0, 0, 0), 0), ('t', 0, 0), ('s', 0, 0, ('t', 0, 0)), 0)]):
    def add(p, q, a=1.0, b=1.0):
        return tuple(a * x + b * y for x, y in zip(p, q))


    def key(p):
        return tuple(round(x, 4) + 0.0 for x in p)


    def folds(net):
        faces, points = [], set()

        def place(piece, p, q, n, u):
            # p, q: ends of the joining side in clockwise order, n: outward normal, u: direction into the piece
            square = piece[0] == 's'
            corners = [p, q, add(q, u), add(p, u)] if square else [p, q, add(add(p, q, 0.5, 0.5), u, 1, 0.75 ** 0.5)]
            faces.append(piece[0])
            middle = (0.0, 0.0, 0.0)
            for c in corners:
                points.add(key(c))
                middle = add(middle, c, 1, 1 / len(corners))
            centres.append(key(middle))
            m = len(corners)
            kids = list(piece[1:]) if len(piece) == m + 1 else [0, *piece[1:]]
            for i, kid in enumerate(kids):
                if kid:
                    a, b = corners[i], corners[(i + 1) % m]
                    half = add(a, b, 0.5, 0.5)
                    out = add(half, middle, 1, -1)
                    size = sum(x * x for x in out) ** 0.5
                    out = tuple(x / size for x in out)
                    cos, sin = (-0.5, 0.75 ** 0.5) if square and kid[0] == 's' else (0.0, 1.0)
                    place(kid, b, a, add(n, out, cos, sin), add(out, n, cos, -sin))

        centres = []
        place(net, (0.0, 1.0, 0.0), (1.0, 1.0, 0.0), (0.0, 0.0, 1.0), (0.0, -1.0, 0.0))
        return sorted(faces) == ['s', 's', 's', 't', 't'] and len(points) == 6 and len(set(centres)) == 5


    return sum(not folds(n) for n in nets)

