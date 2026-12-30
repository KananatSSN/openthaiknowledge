"""ข้อ 29 — Hungary beat Austria 2–0 and drew 1–1 with Iceland; Portugal drew 0–0 with Austria and 1–1 with Iceland. Left: 1–3 and 2–4.

``check`` tries all results of four games; table has wins, draws, losses, goals for and against."""
from itertools import combinations, product

PARAMS = {'table': ((1, 1, 0, 3, 1), (0, 2, 0, 2, 2), (0, 2, 0, 1, 1), (0, 1, 1, 0, 2))}
ANSWER = 11
VARIANTS = [{'table': ((1, 1, 0, 3, 1), (0, 2, 0, 1, 1), (0, 2, 0, 2, 2), (0, 1, 1, 0, 2))}]


def solve(table=((1, 1, 0, 3, 1), (0, 2, 0, 2, 2), (0, 2, 0, 1, 1), (0, 1, 1, 0, 2))):
    win = next(k for k, r in enumerate(table, 1) if r[0])
    lose = next(k for k, r in enumerate(table, 1) if r[2])
    few, many = sorted((k for k in range(1, 5) if k not in (win, lose)), key=lambda k: table[k - 1][3])
    # the winner drew 1-1 with the team with more goals, the loser 0-0 with the other
    return win * few + lose * many


def check(table=((1, 1, 0, 3, 1), (0, 2, 0, 2, 2), (0, 2, 0, 1, 1), (0, 1, 1, 0, 2))):
    pairs = list(combinations(range(4), 2))
    scores = [(a, b) for a in range(4) for b in range(4)]
    out = set()
    for left in combinations(pairs, 2):
        games = [g for g in pairs if g not in left]
        if any(sum(t in g for g in games) != 2 for t in range(4)):
            continue
        for res in product(scores, repeat=4):
            if sum(map(sum, res)) != sum(r[3] for r in table):
                continue
            got = [[0] * 5 for _ in range(4)]
            for (s, t), (a, b) in zip(games, res):
                for u, x, y in ((s, a, b), (t, b, a)):
                    got[u][0 if x > y else 1 if x == y else 2] += 1
                    got[u][3] += x
                    got[u][4] += y
            if [tuple(r) for r in got] == [tuple(r) for r in table]:
                out.add(sum((s + 1) * (t + 1) for s, t in left))
    return out.pop() if len(out) == 1 else None

