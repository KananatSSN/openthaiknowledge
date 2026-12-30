"""ข้อ 10 — B, F and G; A and H are right-angled, C, D and E obtuse. The answer is the option number.

``check`` tests the angles from the measured corners; o lists the options."""
PARAMS = {'o': ('AH', 'ABCF', 'CDF', 'BCFG', 'BFG')}
ANSWER = 5
VARIANTS = [{'o': ('AH', 'BFG', 'CDF', 'BCFG', 'ABCF')}]


# measured in the picture; the wall is 407 wide and 154 high
UP, LOW = (0, 144, 254, 319, 407), (0, 84, 108, 353, 407)
TRIANGLE = {'A': ((UP[0], 154), (LOW[0], 0), (LOW[1], 0)), 'B': ((UP[0], 154), (UP[1], 154), (LOW[1], 0)),
            'C': ((LOW[1], 0), (LOW[2], 0), (UP[1], 154)), 'D': ((UP[1], 154), (UP[2], 154), (LOW[2], 0)),
            'E': ((UP[2], 154), (UP[3], 154), (LOW[2], 0)), 'F': ((LOW[2], 0), (LOW[3], 0), (UP[3], 154)),
            'G': ((UP[3], 154), (UP[4], 154), (LOW[3], 0)), 'H': ((LOW[3], 0), (LOW[4], 0), (UP[4], 154))}


def solve(o=('AH', 'ABCF', 'CDF', 'BCFG', 'BFG')):
    sharp = ''
    for name, (a, b, c) in TRIANGLE.items():
        squares = sorted((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 for p, q in ((a, b), (b, c), (c, a)))
        if squares[2] < squares[0] + squares[1]:
            sharp += name
    return o.index(sharp) + 1


def check(o=('AH', 'ABCF', 'CDF', 'BCFG', 'BFG')):
    dot = lambda p, q, r: (q[0] - p[0]) * (r[0] - p[0]) + (q[1] - p[1]) * (r[1] - p[1])
    good = {n for n, (a, b, c) in TRIANGLE.items() if min(dot(a, b, c), dot(b, c, a), dot(c, a, b)) > 0}
    return next(k for k, x in enumerate(o, 1) if set(x) == good)

