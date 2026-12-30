"""ข้อ 21 — Star is opposite diamond, club opposite triangle and spade opposite heart. The answer is the option number.

``check`` folds the net with vectors and compares the turning sense; o lists the top, left and right faces of the options (s star, h heart, d diamond, c club, p spade, t triangle)."""
PARAMS = {'o': ('hpd', 'stc', 'csh', 'tsd', 'cdt')}
ANSWER = 3
VARIANTS = [{'o': ('hpd', 'stc', 'tsd', 'csh', 'cdt')}]


def solve(o=('hpd', 'stc', 'csh', 'tsd', 'cdt')):
    pairs = ({'s', 'd'}, {'c', 't'}, {'p', 'h'})
    return next(k for k, x in enumerate(o, 1) if not any(p <= set(x) for p in pairs))


def check(o=('hpd', 'stc', 'csh', 'tsd', 'cdt')):
    cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
    neg = lambda a: tuple(-x for x in a)
    # face -> (outward normal, direction of 'right', direction of 'up'); a step over an edge folds away
    place = {'d': ((0, 0, 1), (1, 0, 0), (0, 1, 0))}
    for old, new, side in (('d', 'h', 'left'), ('h', 's', 'left'), ('d', 'c', 'up'), ('c', 'p', 'right'), ('p', 't', 'right')):
        n, r, u = place[old]
        place[new] = {'left': (neg(r), n, u), 'right': (r, neg(n), u), 'up': (u, r, neg(n))}[side]
    # seen from outside, top -> left -> right runs against the clock
    ok = [k for k, (t, a, b) in enumerate(o, 1) if cross(place[t][0], place[a][0]) == place[b][0]]
    return ok[0] if len(ok) == 1 else None

