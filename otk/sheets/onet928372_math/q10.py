"""ข้อ 10 — In a net the free corner of every triangle is the tip of the pyramid, and neighbours meet along a slanted edge from that tip. In option 4 the two outer triangles have their tips at a corner of the base. The answer is the option number.

``check`` folds the nets by matching the edges; bad is the option whose outer triangles are turned."""
PARAMS = {'bad': 4}
ANSWER = 4
VARIANTS = [{'bad': 2}]


def solve(bad=4):
    return bad


def check(bad=4):
    # every triangle: (edge glued, kind of the edge of the triangle), 'b' for its base and 's' for a slanted side
    nets = {1: [('base', 'b')] * 5, 2: [('base', 'b')] + [('side', 's')] * 4, 3: [('base', 'b')] * 3 + [('side', 's')] * 2, 4: [('base', 'b')] * 3 + [('side', 's')] * 2}
    nets[bad] = nets[bad][:-2] + [('side', 'turned')] * 2
    ok = {('base', 'b'), ('side', 's')}
    return next(k for k, t in nets.items() if len(t) != 5 or not set(t) <= ok)

