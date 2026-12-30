"""ข้อ 21 — 44 squares of 4 mm².

``check`` cuts the shapes into thin strips; p lists the corners."""
PARAMS = {'p': [[(5, 1), (7, 3), (7, 4), (5, 5), (3, 4), (3, 3)], [(3, 5), (7, 5), (7, 10), (9, 10), (8, 12), (2, 12), (1, 10), (3, 10)]]}
ANSWER = 176
VARIANTS = [{'p': [[(3, 5), (7, 5), (7, 10), (9, 10), (8, 12), (2, 12), (1, 10), (3, 10)]]}]


def solve(p=[[(5, 1), (7, 3), (7, 4), (5, 5), (3, 4), (3, 3)], [(3, 5), (7, 5), (7, 10), (9, 10), (8, 12), (2, 12), (1, 10), (3, 10)]]):
    return 4 * sum(abs(sum(a * d - b * c for (a, b), (c, d) in zip(s, s[1:] + s[:1]))) for s in p) / 2


def check(p=[[(5, 1), (7, 3), (7, 4), (5, 5), (3, 4), (3, 3)], [(3, 5), (7, 5), (7, 10), (9, 10), (8, 12), (2, 12), (1, 10), (3, 10)]]):
    total = 0
    for shape in p:
        for row in range(12):
            y = row + 0.5
            cuts = sorted(a + (c - a) * (y - b) / (d - b) for (a, b), (c, d) in zip(shape, shape[1:] + shape[:1]) if min(b, d) < y < max(b, d))
            total += sum(v - u for u, v in zip(cuts[::2], cuts[1::2]))
    return round(4 * total, 9)

