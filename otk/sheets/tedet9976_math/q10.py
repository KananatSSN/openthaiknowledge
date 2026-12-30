"""ข้อ 10 — 64, 19 and 10.

``check`` orders the gases; g lists the large and small clouds."""
PARAMS = {'g': ((6, 4), (0, 6), (1, 9), (0, 1))}
ANSWER = 54
VARIANTS = [{'g': ((5, 4), (0, 6), (1, 9), (0, 1))}]


def solve(g=((6, 4), (0, 6), (1, 9), (0, 1))):
    parts = [10 * a + b for a, b in g]
    parts.append(100 - sum(parts))
    parts.sort()
    return parts[-1] - parts[-3]


def check(g=((6, 4), (0, 6), (1, 9), (0, 1))):
    parts = [10 * a + b for a, b in g]
    parts += [100 - sum(parts)]
    third = next(x for x in parts if sum(y > x for y in parts) == 2)
    return max(parts) - third

