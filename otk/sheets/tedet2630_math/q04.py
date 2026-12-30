"""ข้อ 4 — The heights are 7, 6, 5, 5 and 4 steps. The answer is the option number.

``check`` counts how many people are taller; h lists the levels of the heads."""
PARAMS = {'h': (7, 7, 7, 8, 8)}
ANSWER = 2
VARIANTS = [{'h': (7, 9, 7, 8, 8)}]


def solve(h=(7, 7, 7, 8, 8)):
    tall = [v - k for k, v in enumerate(h)]
    return tall.index(sorted(tall)[-2]) + 1


def check(h=(7, 7, 7, 8, 8)):
    return next(k + 1 for k in range(5) if sum(h[j] - j > h[k] - k for j in range(5)) == 1)

