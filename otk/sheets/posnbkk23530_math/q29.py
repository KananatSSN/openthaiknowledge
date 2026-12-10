"""ข้อ 29 — trying all 3¹⁰ results of the ten matches, the six facts leave B with 9 points in every case.

The answer is B's points. ``solve`` enumerates results match by match; ``check`` enumerates score tables."""

PARAMS = {'a_pts': 2, 'c_pts': 4}
ANSWER = 9
VARIANTS = [{'c_pts': 5}, {'c_pts': 7}, {'a_pts': 3, 'c_pts': 3}]


def solve(a_pts=2, c_pts=4):
    from itertools import combinations, product
    teams = "ABCDE"
    games = list(combinations(teams, 2))
    out = set()
    for res in product((0, 1, 2), repeat=len(games)):          # 0 first wins, 1 draw, 2 second wins
        pts = dict.fromkeys(teams, 0)
        r = dict(zip(games, res))
        for (x, y), o in r.items():
            pts[x] += (3, 1, 0)[o]
            pts[y] += (0, 1, 3)[o]
        if pts["A"] == a_pts and r[("B", "C")] == 0 and pts["C"] == c_pts and r[("A", "E")] == 1 \
                and all(pts["D"] > pts[t] for t in "ABCE") and all(pts["E"] < pts[t] for t in "ABCD"):
            out.add(pts["B"])
    assert len(out) == 1
    return out.pop()


def check(a_pts=2, c_pts=4):
    from itertools import combinations, product
    games = list(combinations(range(5), 2))
    out = set()
    for res in product(((3, 0), (1, 1), (0, 3)), repeat=10):
        pts = [0] * 5
        draw_ae = win_bc = False
        for (i, j), (pi, pj) in zip(games, res):
            pts[i] += pi
            pts[j] += pj
            if (i, j) == (0, 4):
                draw_ae = pi == 1
            if (i, j) == (1, 2):
                win_bc = pi == 3
        if pts[0] == a_pts and pts[2] == c_pts and draw_ae and win_bc and pts[3] == max(pts) and pts.count(pts[3]) == 1 \
                and pts[4] == min(pts) and pts.count(pts[4]) == 1:
            out.add(pts[1])
    return out.pop() if len(out) == 1 else tuple(sorted(out))
