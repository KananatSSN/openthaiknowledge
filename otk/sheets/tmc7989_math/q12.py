"""ข้อ 12 — A = 1, B = 2, C = 3, D = 4, E = 7, F = 6, G = 11, H = 8: G has the most.

``check`` tries every score of A; sums are the seven sums."""
PARAMS = {'sums': (3, 5, 7, 11, 13, 17, 19)}
ANSWER = 'G'
VARIANTS = [{'sums': (3, 5, 7, 11, 13, 17, 25)}]


def solve(sums=(3, 5, 7, 11, 13, 17, 19)):
    scores = [1]                                            # A < B and A + B = 3
    for s in sums:
        scores.append(s - scores[-1])
    return 'ABCDEFGH'[scores.index(max(scores))]


def check(sums=(3, 5, 7, 11, 13, 17, 19)):
    winners = set()
    for a in range(1, 16):
        scores = [a]
        for s in sums:
            scores.append(s - scores[-1])
        if scores[0] < scores[1] and all(1 <= v <= 15 for v in scores):
            top = max(scores)
            winners |= {'ABCDEFGH'[k] for k, v in enumerate(scores) if v == top}
    return winners.pop() if len(winners) == 1 else None

