"""ข้อ 22 — 929 points so far, so 1,001 − 929; paper on both sides, recycling and the cup give exactly 72.

``check`` counts every activity; w lists the days (t towel, c cup, b both sides, r recycling)."""
from itertools import combinations

PARAMS = {'w': 'tcb tcr tc cr cb tr c tb tr cb tb r br tc tcb cbr cb tc tb'}
ANSWER = 72
VARIANTS = [{'w': 'tcb tcr tc cr cb tr c tb tr cb tb r br tc tcb cbr cb tc tbc'}]


def solve(w='tcb tcr tc cr cb tr c tb tr cb tb r br tc tcb cbr cb tc tb'):
    points = {'t': 20, 'c': 32, 'b': 15, 'r': 25}
    have = sum(points[x] for x in w.replace(' ', ''))
    return min(s for s in {sum(t) for k in range(5) for t in combinations(points.values(), k)} if have + s > 1000)


def check(w='tcb tcr tc cr cb tr c tb tr cb tb r br tc tcb cbr cb tc tb'):
    have = 20 * w.count('t') + 32 * w.count('c') + 15 * w.count('b') + 25 * w.count('r')
    assert len(w.split()) == 19
    need = 1001 - have
    best = 99
    for t in (0, 20):
        for c in (0, 32):
            for b in (0, 15):
                for r in (0, 25):
                    if t + c + b + r >= need:
                        best = min(best, t + c + b + r)
    return best

