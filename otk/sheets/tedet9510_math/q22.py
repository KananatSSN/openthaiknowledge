"""ข้อ 22 — Twice 11.5.

``check`` cuts the shape into thin columns; p lists P, Q, R and S."""
PARAMS = {'p': [(2, 1), (6, 3), (6, 6), (3, 5)]}
ANSWER = 23
VARIANTS = [{'p': [(2, 1), (6, 3), (6, 7), (3, 5)]}]


def solve(p=[(2, 1), (6, 3), (6, 6), (3, 5)]):
    return abs(sum(a * d - b * c for (a, b), (c, d) in zip(p, p[1:] + p[:1])))


def check(p=[(2, 1), (6, 3), (6, 6), (3, 5)]):
    # box around the shape without the corners
    area = 0
    for k in range(6):
        x = k + 0.5
        cuts = sorted(b + (d - b) * (x - a) / (c - a) for (a, b), (c, d) in zip(p, p[1:] + p[:1]) if min(a, c) < x < max(a, c))
        area += sum(v - u for u, v in zip(cuts[::2], cuts[1::2]))
    return round(2 * area, 9)

