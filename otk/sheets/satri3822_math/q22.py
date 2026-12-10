"""ข้อ 22 — 6 pupils scored 50 (4 in A, 2 in B); B's top score 56 has 2 pupils; A's top is 55, only 1 below B's (statement 3 is false);
B's lowest 50 is 4 above A's 46.

The answer is the false statement. The points are read from the graph. ``check`` lists the pupils."""

PARAMS = {'A': ((46, 1), (47, 2), (48, 3), (49, 3), (50, 4), (51, 6), (52, 5), (53, 4), (54, 2), (55, 1)), 'B': ((50, 2), (51, 3), (52, 5), (53, 7), (54, 5), (55, 4), (56, 2))}
ANSWER = 3
VARIANTS = [{'B': ((50, 2), (51, 3), (52, 5), (53, 7), (54, 5), (55, 4), (57, 2))}, {'A': ((46, 1), (50, 5), (55, 1))}, {'B': ((50, 2), (51, 3), (52, 5), (53, 7), (54, 5), (55, 4), (56, 3))}]


def solve(A=((46, 1), (47, 2), (48, 3), (49, 3), (50, 4), (51, 6), (52, 5), (53, 4), (54, 2), (55, 1)), B=((50, 2), (51, 3), (52, 5), (53, 7), (54, 5), (55, 4), (56, 2))):
    a, b = dict(A), dict(B)
    sts = [a.get(50, 0) + b.get(50, 0) == 6, b[max(b)] == 2, max(b) - max(a) == 2, min(b) - min(a) == 4]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(A=((46, 1), (47, 2), (48, 3), (49, 3), (50, 4), (51, 6), (52, 5), (53, 4), (54, 2), (55, 1)), B=((50, 2), (51, 3), (52, 5), (53, 7), (54, 5), (55, 4), (56, 2))):
    pa = [s for s, f in A for _ in range(f)]
    pb = [s for s, f in B for _ in range(f)]
    sts = [pa.count(50) + pb.count(50) == 6, pb.count(max(pb)) == 2, max(pb) - max(pa) == 2, min(pb) - min(pa) == 4]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)
