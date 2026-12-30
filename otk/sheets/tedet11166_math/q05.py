"""ข้อ 5 — 22, 25, 24 and 16 cm².

``check`` cuts the shapes into horizontal strips; p lists the corners of the shapes."""
PARAMS = {'p': [[(0, 0), (4, 0), (7, 4), (0, 4)], [(0, 4), (1, 6), (8, 6), (8, 8), (5, 8), (3, 10), (0, 10)], [(9, 0), (15, 0), (15, 8)], [(17, 4), (17, 10), (12, 10), (12, 8), (15, 8), (15, 6)]]}
ANSWER = 87
VARIANTS = [{'p': [[(0, 0), (4, 0), (7, 4), (0, 4)], [(0, 4), (1, 6), (8, 6), (8, 8), (5, 8), (3, 10), (0, 10)], [(9, 0), (15, 0), (15, 8)]]}]


def solve(p=[[(0, 0), (4, 0), (7, 4), (0, 4)], [(0, 4), (1, 6), (8, 6), (8, 8), (5, 8), (3, 10), (0, 10)], [(9, 0), (15, 0), (15, 8)], [(17, 4), (17, 10), (12, 10), (12, 8), (15, 8), (15, 6)]]):
    return sum(abs(sum(a * d - b * c for (a, b), (c, d) in zip(s, s[1:] + s[:1]))) for s in p) / 2


def check(p=[[(0, 0), (4, 0), (7, 4), (0, 4)], [(0, 4), (1, 6), (8, 6), (8, 8), (5, 8), (3, 10), (0, 10)], [(9, 0), (15, 0), (15, 8)], [(17, 4), (17, 10), (12, 10), (12, 8), (15, 8), (15, 6)]]):
    total = 0
    for shape in p:
        for row in range(10):
            # width of the shape in the middle of the row
            y = row + 0.5
            cuts = []
            for (a, b), (c, d) in zip(shape, shape[1:] + shape[:1]):
                if min(b, d) < y < max(b, d):
                    cuts.append(a + (c - a) * (y - b) / (d - b))
            cuts.sort()
            total += sum(v - u for u, v in zip(cuts[::2], cuts[1::2]))
    return round(total, 9)

