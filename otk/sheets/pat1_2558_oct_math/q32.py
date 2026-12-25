"""ข้อ 32 — with U = 3^|x| and V = 3^|x + 4|: (3U − 1)(V − 27) = 0, so |x + 4| = 3, x = −1 or −7. (59 + 1) + (59 + 7) = 126.

The equation is 3(3^(m − 1) + 3^(|x| + |x + s|)) = 3^|x + s| + 3^(|x| + m + 1), m = 3 and s = 4 as printed; 59 is ``c``.
``check`` scans it."""
PARAMS = {'m': 3, 's': 4, 'c': 59}
ANSWER = 126
TOL = 1e-7
VARIANTS = [{'m': 2}, {'s': 1}, {'m': 1, 's': -5, 'c': 10}]


def solve(m, s, c):
    return 2 * c + 2 * s                                 # x = −s ± m


def check(m, s, c):
    def g(x):
        u, v = abs(x), abs(x + s)
        return 3 * (3 ** (m - 1) + 3 ** (u + v)) - 3 ** v - 3 ** (u + m + 1)
    xs = [-12 + k / 50 + 0.0007 for k in range(1200)]
    roots = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                mid = (a + b) / 2
                a, b = (mid, b) if g(mid) * g(a) > 0 else (a, mid)
            roots.append(a)
    return sum(c - x for x in roots) if len(roots) == 2 else None
