"""ข้อ 30 — The ways cost from 19 to 50 (100,000 baht).

``check`` tries all orders of towers; b is the 8 of the line from the tower U to the city B."""
from itertools import permutations

PARAMS = {'b': 8}
ANSWER = 310
VARIANTS = [{'b': 20}]


def solve(b=8):
    cost = {'P': 8, 'Q': 2, 'R': 2, 'S': 5, 'T': 4, 'U': 2, 'B': 0}
    line = {'AP': 11, 'PB': 6, 'AQ': 7, 'QR': 4, 'RB': 4, 'RS': 4, 'AS': 10, 'SB': 8, 'ST': 6, 'AT': 12, 'TU': 6, 'UB': b}
    line.update({k[::-1]: v for k, v in list(line.items())})
    ends = []
    def go(at, seen, total):
        if at == 'B':
            ends.append(total)
            return
        for t in 'PQRSTUB':
            if t not in seen and at + t in line:
                go(t, seen + t, total + line[at + t] + cost[t])
    go('A', 'A', 0)
    return (max(ends) - min(ends)) * 10


def check(b=8):
    cost = dict(zip('PQRSTU', (8, 2, 2, 5, 4, 2)))
    line = {frozenset(k): v for k, v in (('AP', 11), ('PB', 6), ('AQ', 7), ('QR', 4), ('RB', 4), ('RS', 4), ('AS', 10), ('SB', 8), ('ST', 6), ('AT', 12), ('TU', 6), ('UB', b))}
    totals = set()
    for k in range(1, 7):
        for p in permutations('PQRSTU', k):
            way = ('A',) + p + ('B',)
            steps = [frozenset(s) for s in zip(way, way[1:])]
            if all(s in line for s in steps):
                totals.add(sum(line[s] for s in steps) + sum(cost[t] for t in p))
    return 10 * (max(totals) - min(totals))
