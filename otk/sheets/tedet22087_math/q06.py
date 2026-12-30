"""ข้อ 6 — Folded round the four-square face G: nine squares N on the left, cross X on the right, full D on top, diamond K below and dark corners W behind. The answer is the option number.

``check`` takes orientations instead of turning; o lists top, front and left face."""
PARAMS = {'o': ('KGN', 'XDW', 'WXN', 'GXW', 'DNG')}
ANSWER = 2
VARIANTS = [{'o': ('KGN', 'WXN', 'GXW', 'DNG', 'XDW')}]


def solve(o=('KGN', 'XDW', 'WXN', 'GXW', 'DNG')):
    seen, todo = set(), ['DKGWNX']            # top, bottom, front, back, left, right
    while todo:
        c = todo.pop()
        if c not in seen:
            seen.add(c)
            t, b, f, k, a, r = c
            todo += [t + b + a + r + k + f, k + f + t + b + a + r]
    fit = [i for i, p in enumerate(o, 1) if any(c[0] + c[2] + c[4] == p for c in seen)]
    return fit[0] if len(fit) == 1 else None


def check(o=('KGN', 'XDW', 'WXN', 'GXW', 'DNG')):
    at = {'D': (0, 1), 'K': (0, -1), 'G': (1, 1), 'W': (1, -1), 'N': (2, 1), 'X': (2, -1)}
    fit = []
    for i, p in enumerate(o, 1):
        axis, sign = zip(*(at[x] for x in p))
        if len(set(axis)) == 3:
            swaps = sum(axis[u] > axis[v] for u in range(3) for v in range(u + 1, 3))
            if sign[0] * sign[1] * sign[2] * (-1) ** swaps == 1:
                fit.append(i)
    return fit[0] if len(fit) == 1 else None

