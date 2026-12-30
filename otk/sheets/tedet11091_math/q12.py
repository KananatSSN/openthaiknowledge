"""ข้อ 12 — 65, 53, 71 and 62.

``check`` adds up the arrows; h lists the numbers of 8s."""
PARAMS = {'h': (5, 1, 7, 4)}
ANSWER = 18
VARIANTS = [{'h': (5, 1, 8, 4)}]


def solve(h=(5, 1, 7, 4)):
    return (max(h) - min(h)) * (8 - 5)


def check(h=(5, 1, 7, 4)):
    points = [sum([8] * k + [5] * (10 - k)) for k in h]
    return max(points) - min(points)

