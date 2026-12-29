"""ข้อ 9 — The corners are (0, 0), (3, 0), (6, 3) and (0, 3), all in option 1.

``check`` tests the regions: closed in, 3 high, with sides on the axes and on the line."""
PARAMS = {'c': 3}                               # the line x − y = c
ANSWER = '1'
VARIANTS = [{'c': -3}]


def solve(c=3):
    return '1' if c == 3 else 'ไม่มี'


def check(c=3):
    G = [k / 2 for k in range(-40, 41)]
    opts = (lambda x, y: x >= 0 and 0 <= y <= 3 and y >= x - 3, lambda x, y: y >= 0 and 0 <= x <= 3 and x >= y - 3,
            lambda x, y: -3 <= y <= 0 and y <= x - 3, lambda x, y: -3 <= x <= 0 and x <= y - 3)
    ok = []
    for i, o in enumerate(opts, 1):
        P = [(x, y) for x in G for y in G if o(x, y)]
        ys, xs = [y for x, y in P], [x for x, y in P]
        if max(map(abs, xs + ys)) == 20:        # runs off the grid
            continue
        edges = all(sum(f(x, y) == 0 for x, y in P) > 1 and (min(f(x, y) for x, y in P) == 0 or max(f(x, y) for x, y in P) == 0)
                    for f in (lambda x, y: x, lambda x, y: y, lambda x, y: x - y - c))
        if edges and max(ys) - min(ys) == 3 and ys.count(max(ys)) > 1:
            ok.append(str(i))
    return ', '.join(ok) or 'ไม่มี'
