"""ข้อ 19 — 8 in each square and 2 over each pair of neighbours.

``check`` counts triples of drawn lines; n is the 20 squares."""
PARAMS = {'n': 20}
ANSWER = 198
VARIANTS = [{'n': 12}]


def solve(n=20):
    return 8 * n + 2 * (n - 1)


def check(n=20):
    # lines as (kind, place); the picture is 0 ≤ x ≤ n, 0 ≤ y ≤ 1; the sides must be drawn, and all
    # segments of a line inside one square are
    line = [('h', 0), ('h', 1)] + [('v', k) for k in range(n + 1)] + [('u', k) for k in range(n)] + [('d', k) for k in range(n)]
    def meet(p, q):
        (a, i), (b, j) = sorted((p, q))
        if a == b:
            return None
        if (a, b) == ('d', 'u'):                 # d falls from (i, 1), u rises from (j, 0): doubled points
            pt = (i + j + 1, i + 1 - j)
        elif a == 'h':
            pt = {'v': (2 * j, 2 * i), 'u': (2 * (j + i), 2 * i)}[b]
        elif (a, b) == ('d', 'h'):
            pt = (2 * (i + 1 - j), 2 * j)
        elif (a, b) == ('d', 'v'):
            pt = (2 * j, 2 * (i + 1 - j))
        else:
            pt = (2 * j, 2 * (j - i))
        return pt if 0 <= pt[0] <= 2 * n and 0 <= pt[1] <= 2 else None
    count = 0
    for a in range(len(line)):
        for b in range(a):
            p = meet(line[a], line[b])
            if p is not None:
                for c in range(b):
                    q, r = meet(line[a], line[c]), meet(line[b], line[c])
                    count += q is not None and r is not None and len({p, q, r}) == 3
    return count

