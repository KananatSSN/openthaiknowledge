"""ข้อ 7 — Five full circles in each row.

``check`` lays the tiles and joins the halves; c is the number of columns 6."""
PARAMS = {'c': 6}
ANSWER = 20
VARIANTS = [{'c': 5}]


def solve(c=6):
    return 4 * (c - 1)


def check(c=6):
    full = 0
    for _ in range(4):
        edges = []
        for k in range(c):
            edges.append(('small', 'big') if k % 2 == 0 else ('big', 'small'))
        full += sum(a[1] == b[0] for a, b in zip(edges, edges[1:]))
    return full

