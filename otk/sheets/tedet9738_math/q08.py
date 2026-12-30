"""ข้อ 8 — Three squares meet at G; H and F fold onto it. The answer is the option number.

``check`` folds the net with coordinates."""
PARAMS = {'o': ['AG', 'BC', 'DF', 'EG', 'FG']}
ANSWER = 5
VARIANTS = [{'o': ['BC', 'DF', 'EG', 'FG', 'AG']}]


def solve(o=['AG', 'BC', 'DF', 'EG', 'FG']):
    # at the inner corners (2, 1) and (3, 2) the two free edges meet
    pairs = [('H', 'G'), ('G', 'F')]
    same = {'H'}
    for a, b in pairs:
        if a in same:
            same.add(b)
    return o.index(''.join(sorted(same - {'H'}))) + 1


def check(o=['AG', 'BC', 'DF', 'EG', 'FG']):
    # corner (x, y) of the net in space: walk from square to square and turn the frame
    cells = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)]
    minus = lambda v: tuple(-t for t in v)
    plus = lambda *vs: tuple(map(sum, zip(*vs)))
    frame = {(0, 0): ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))}
    for (x, y), (p, r) in zip(cells, cells[1:]):
        at, u, v, n = frame[x, y]
        if p > x:
            frame[p, r] = (plus(at, u), n, v, minus(u))
        else:
            frame[p, r] = (plus(at, v), u, n, minus(v))
    place = {}
    for (x, y), (at, u, v, _) in frame.items():
        for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)):
            spot = plus(at, u if a else (0, 0, 0), v if b else (0, 0, 0))
            place.setdefault((x + a, y + b), set()).add(spot)
    assert all(len(s) == 1 for s in place.values())
    letters = {'A': (0, 0), 'B': (0, 1), 'C': (1, 2), 'D': (2, 3), 'E': (4, 3), 'F': (4, 2), 'G': (3, 1), 'H': (2, 0)}
    same = {k for k, c in letters.items() if place[c] == place[letters['H']]}
    return next(k for k, w in enumerate(o, 1) if set(w) <= same)

