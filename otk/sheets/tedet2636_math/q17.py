"""ข้อ 17 — Two equal triangles joined along a side make a quadrilateral. The answer is the option number.

``check`` compares the sums of the angles; o lists the pairs."""
PARAMS = {'o': ('AB', 'BC', 'AA', 'DE', 'EE')}
ANSWER = 3
VARIANTS = [{'o': ('AB', 'AA', 'BC', 'DE', 'EE')}]


def solve(o=('AB', 'BC', 'AA', 'DE', 'EE')):
    angles = {'A': (60, 60, 60), 'B': (90, 90, 90, 90), 'C': (60, 60, 120, 120), 'D': (60, 120, 60, 120), 'E': ()}
    def corners(p, r):
        best = set()
        for i in range(len(p)):
            for j in range(len(r)):
                # corners of the joined shape: a straight joint is no corner
                joints = (p[i] + r[j], p[i - 1] + r[j - 1]), (p[i] + r[j - 1], p[i - 1] + r[j])
                best |= {len(p) + len(r) - 2 - sum(v == 180 for v in t) for t in joints}
        return best
    return next(k for k, (a, b) in enumerate(o, 1) if 4 in corners(angles[a], angles[b]))


def check(o=('AB', 'BC', 'AA', 'DE', 'EE')):
    total = {'A': 180, 'B': 360, 'C': 360, 'D': 360}
    sizes = {'A': {60}, 'B': {90}, 'C': {60, 120}, 'D': {60, 120}}
    for k, (a, b) in enumerate(o, 1):
        if 'E' in (a, b):
            continue                             # a circle has no straight side
        straight = (total[a] + total[b] - 360) // 180
        possible = any(x + y == 180 for x in sizes[a] for y in sizes[b])
        if straight == 0 or (straight <= 2 and possible):
            return k
    return None

