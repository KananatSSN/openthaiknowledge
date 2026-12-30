"""ข้อ 16 — The three cut corners must meet in one corner of the cube. The answer is the option number.

``check`` folds the net by a table; o lists the cut corners (square, up or down, left or right)."""
PARAMS = {'o': ('TUR BDR RUR', 'TUR BDR RDR', 'TUR BDL RDR', 'FDR BUR RUR', 'BDR RDR KDL')}
ANSWER = 5
VARIANTS = [{'o': ('TUR BDR RUR', 'BDR RDR KDL', 'TUR BDR RDR', 'TUR BDL RDR', 'FDR BUR RUR')}]


def solve(o=('TUR BDR RUR', 'TUR BDR RDR', 'TUR BDL RDR', 'FDR BUR RUR', 'BDR RDR KDL')):
    # centre and the directions right and up of each square after folding
    net = {'L': ((-1, 0, 0), (0, 0, 1), (0, 1, 0)), 'F': ((0, 0, 1), (1, 0, 0), (0, 1, 0)), 'R': ((1, 0, 0), (0, 0, -1), (0, 1, 0)),
           'K': ((0, 0, -1), (-1, 0, 0), (0, 1, 0)), 'T': ((0, 1, 0), (1, 0, 0), (0, 0, -1)), 'B': ((0, -1, 0), (1, 0, 0), (0, 0, 1))}
    fit = []
    for k, x in enumerate(o, 1):
        corners = set()
        for square, ud, lr in x.split():
            c, right, up = net[square]
            u, r = 1 if ud == 'U' else -1, 1 if lr == 'R' else -1
            corners.add(tuple(c[i] + r * right[i] + u * up[i] for i in range(3)))
        if len(corners) == 1:
            fit.append(k)
    return fit[0] if len(fit) == 1 else None


def check(o=('TUR BDR RUR', 'TUR BDR RDR', 'TUR BDL RDR', 'FDR BUR RUR', 'BDR RDR KDL')):
    meet = [{'TUL', 'LUL', 'KUR'}, {'TUR', 'RUR', 'KUL'}, {'TDL', 'LUR', 'FUL'}, {'TDR', 'RUL', 'FUR'},
            {'BUL', 'LDR', 'FDL'}, {'BUR', 'RDL', 'FDR'}, {'BDL', 'LDL', 'KDR'}, {'BDR', 'RDR', 'KDL'}]
    fit = [k for k, x in enumerate(o, 1) if set(x.split()) in meet]
    return fit[0] if len(fit) == 1 else None

