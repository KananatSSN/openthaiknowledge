"""ข้อ 10 — g(g(−1)) = g(−2) = 3, h(h(−1)) = h(2) = −3, g(h(−1)) = g(2) = −3, h(g(−1)) = h(−2) = −3: three are negative.

``check`` uses tables of g and h; v is the value −3."""
PARAMS = {'v': -3}
ANSWER = 3
VARIANTS = [{'v': 3}]


def solve(v=-3):
    return sum(x < 0 for x in (-v, v, v, v))


def check(v=-3):
    g = {1: 2, -1: -2, 2: v, -2: -v}
    h = {1: 2, -1: 2, 2: v, -2: v}
    return sum(x < 0 for x in (g[g[-1]], h[h[-1]], g[h[-1]], h[g[-1]]))
