"""ข้อ 28 — Raw 23, 22, 21 and ranked 8, 9, 7: C is last both times. The answer is the option number.

``check`` ranks the marks; m lists the raw marks."""
PARAMS = {'m': ((5, 9, 6, 3), (7, 6, 4, 5), (4, 5, 8, 4))}
ANSWER = 3
VARIANTS = [{'m': ((9, 10, 6, 6), (1, 9, 4, 4), (2, 1, 5, 5))}]


def solve(m=((5, 9, 6, 3), (7, 6, 4, 5), (4, 5, 8, 4))):
    raw = [sum(r) for r in m]
    rank = [sum(1 + sum(m[j][k] < m[i][k] for j in range(3)) for k in range(4)) for i in range(3)]
    if raw[0] == max(raw) and rank[0] == max(rank):
        return 2
    return 3 if raw[2] == min(raw) and rank[2] == min(rank) else None


def check(m=((5, 9, 6, 3), (7, 6, 4, 5), (4, 5, 8, 4))):
    raw = {c: sum(r) for c, r in zip('ABC', m)}
    rank = {c: 0 for c in 'ABC'}
    for column in zip(*m):
        for p, (_, c) in enumerate(sorted(zip(column, 'ABC')), 1):
            rank[c] += p
    u, v = sorted(raw, key=raw.get), sorted(rank, key=rank.get)
    truth = (u == v, u[2] == v[2] == 'A', u[0] == v[0] == 'C', len(set(rank.values())) == 1, u[2] == 'B')
    ok = [k for k, t in enumerate(truth, 1) if t]
    return ok[0] if len(ok) == 1 else None

