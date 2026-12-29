"""ข้อ 30 — (156 + 340)/(132 + 310) · 100.

``check`` adds the price lists."""
PARAMS = {'pack': 12}
ANSWER = 112.22
VARIANTS = [{'pack': 1}, {'pack': 6}]


def solve(pack=12):
    return round(100 * (13 * pack + 340) / (11 * pack + 310), 2)


def check(pack=12):
    old, new = [11] * pack + [190, 75, 45], [13] * pack + [210, 80, 50]
    return round(sum(new) / sum(old) * 100, 2)
