"""ข้อ 1.6 — 3 shortest routes from home to Kla's house (1 right, 2 up) and 3 from there to school (2 right, 1 up): 9.

The answer is the number of routes. ``check`` counts lattice paths by dynamic programming through the stop."""

PARAMS = {'n': 3, 'stop': (1, 2)}
ANSWER = 9
VARIANTS = [{'n': 4}, {'stop': (2, 1)}, {'n': 5, 'stop': (2, 2)}]


def solve(n=3, stop=(1, 2)):
    from math import comb
    x, y = stop
    return comb(x + y, x) * comb(2 * n - x - y, n - x)


def check(n=3, stop=(1, 2)):
    def paths(a, b):
        w = {a: 1}
        for i in range(a[0], b[0] + 1):
            for j in range(a[1], b[1] + 1):
                if (i, j) != a:
                    w[(i, j)] = w.get((i - 1, j), 0) + w.get((i, j - 1), 0)
        return w[b]
    return paths((0, 0), tuple(stop)) * paths(tuple(stop), (n, n))
