"""ข้อ 22 — A graph that never meets the X axis shows no real solution: option 4, opening upward with its vertex above the axis.

``graphs`` holds (opens upward, height of the vertex); only the sign of the height matters. The answer lists the options.
``check`` uses the discriminant −4ak of a(x − h)² + k."""
GRAPHS = ((True, 0), (False, 0), (False, 0), (True, 1))
PARAMS = {'graphs': GRAPHS}
ANSWER = '4'
VARIANTS = [{'graphs': ((True, -1), (False, 0), (False, -2), (True, 0))}, {'graphs': ((True, 2), (False, 3), (False, -1), (True, 0))}]


def solve(graphs=GRAPHS):
    return ', '.join(str(i) for i, (up, k) in enumerate(graphs, 1) if (k > 0) == up and k) or 'ไม่มี'


def check(graphs=GRAPHS):
    out = []
    for i, (up, k) in enumerate(graphs, 1):
        a, h = (1 if up else -1), 3
        b, c = -2 * a * h, a * h * h + k
        if b * b - 4 * a * c < 0:
            out.append(str(i))
    return ', '.join(out) or 'ไม่มี'
