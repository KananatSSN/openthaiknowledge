"""ข้อ 21 — 9 litres a minute run out, and with the tap 8 a minute come in.

``check`` tries the flow of the tap; g lists the points of the graph."""
PARAMS = {'g': ((0, 140), (6, 86), (11, 126), (25, 0))}
ANSWER = 17
VARIANTS = [{'g': ((0, 140), (6, 86), (10, 126), (24, 0))}]


def solve(g=((0, 140), (6, 86), (11, 126), (25, 0))):
    (a, p), (b, r), (c, s), (d, t) = g
    out = (p - r) // (b - a)
    assert out * (d - c) == s - t
    return (s - r) // (c - b) + out


def check(g=((0, 140), (6, 86), (11, 126), (25, 0))):
    for tap in range(100):
        for drain in range(100):
            litres = g[0][1]
            ok = True
            for k in range(3):
                litres += (g[k + 1][0] - g[k][0]) * ((tap if k == 1 else 0) - drain)
                ok = ok and litres == g[k + 1][1]
            if ok:
                return tap
    return None

