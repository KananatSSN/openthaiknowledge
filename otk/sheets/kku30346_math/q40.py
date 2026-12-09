"""ข้อ 40 — 5, 8, 11, 14: a(n) = 3n + 2, so a(10) = 32, a(20) = 62, a(30) = 92 and a(40) = 122 (option 4).

The answer is the true option. ``check`` extends the pattern term by term."""

PARAMS = {'first': (5, 8, 11, 14), 'claims': ((10, 30), (20, 61), (30, 91), (40, 122))}
ANSWER = 4
VARIANTS = [{'claims': ((10, 32), (20, 61), (30, 91), (40, 121))}, {'first': (4, 7, 10, 13)}, {'claims': ((10, 30), (20, 62), (30, 91), (40, 121))}]


def solve(first=(5, 8, 11, 14), claims=((10, 30), (20, 61), (30, 91), (40, 122))):
    d = first[1] - first[0]
    hits = [i + 1 for i, (n, v) in enumerate(claims) if first[0] + (n - 1) * d == v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def check(first=(5, 8, 11, 14), claims=((10, 30), (20, 61), (30, 91), (40, 122))):
    seq = list(first)
    while len(seq) < 40:
        seq.append(2 * seq[-1] - seq[-2])
    hits = [i + 1 for i, (n, v) in enumerate(claims) if seq[n - 1] == v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)
