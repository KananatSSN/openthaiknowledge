"""ข้อ 16 — 384, 378, 276, 385 and 315. The answer is the option number.

``check`` adds hour by hour; t lists power and hours."""
PARAMS = {'t': ((48, 8), (63, 6), (92, 3), (55, 7), (35, 9))}
ANSWER = 4
VARIANTS = [{'t': ((48, 9), (63, 6), (92, 3), (55, 7), (35, 9))}]


def solve(t=((48, 8), (63, 6), (92, 3), (55, 7), (35, 9))):
    v = [p * h for p, h in t]
    return v.index(max(v)) + 1


def check(t=((48, 8), (63, 6), (92, 3), (55, 7), (35, 9))):
    used = []
    for p, h in t:
        n = 0
        for _ in range(h):
            n += p
        used.append(n)
    return sorted(range(1, 6), key=lambda k: used[k - 1])[-1]

