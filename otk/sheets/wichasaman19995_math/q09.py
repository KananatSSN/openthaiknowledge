"""ข้อ 9 — the 65th percentile of 40 heights is the 26th value; 19 lie below 154.5 and the class 155–159 holds 10, so P₆₅ = 154.5 + 5·7/10 = 158.

The answer is Pᵣ in centimetres. ``check`` spreads each class's members evenly across it and counts."""

PARAMS = {'counts': (2, 8, 9, 10, 6, 3, 2), 'first': 140, 'width': 5, 'r': 65}
ANSWER = 158.0
VARIANTS = [{'r': 50}, {'r': 30}, {'r': 90}, {'counts': (4, 6, 10, 10, 5, 3, 2)}]


def solve(counts=(2, 8, 9, 10, 6, 3, 2), first=140, width=5, r=65):
    pos, below = r * sum(counts) / 100, 0
    for i, f in enumerate(counts):
        if below + f >= pos:
            return first - 0.5 + i * width + width * (pos - below) / f
        below += f


def check(counts=(2, 8, 9, 10, 6, 3, 2), first=140, width=5, r=65):
    spread = []
    for i, f in enumerate(counts):
        low = first - 0.5 + i * width
        spread += [low + width * j / f for j in range(1, f + 1)]
    pos = r * len(spread) / 100
    k = int(pos)
    if k == pos:
        return spread[k - 1]
    lo = spread[k - 1] if k else first - 0.5
    return lo + (spread[k] - lo) * (pos - k)
