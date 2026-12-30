"""ข้อ 14 — 30, 32, 36, 42 and 40 metres. The answer is the option number.

``check`` walks around unit squares; o holds width, height and the depth of the notch."""
PARAMS = {'o': [(8, 7, 0), (8, 8, 0), (13, 5, 0), (10, 8, 3), (10, 9, 1)]}
ANSWER = 4
VARIANTS = [{'o': [(8, 8, 0), (13, 5, 0), (10, 8, 3), (10, 9, 1), (8, 7, 0)]}]


def solve(o=[(8, 7, 0), (8, 8, 0), (13, 5, 0), (10, 8, 3), (10, 9, 1)]):
    return next(k for k, (w, h, e) in enumerate(o, 1) if 2 * (w + h + e) > 40)


def check(o=[(8, 7, 0), (8, 8, 0), (13, 5, 0), (10, 8, 3), (10, 9, 1)]):
    for k, (w, h, e) in enumerate(o, 1):
        land = {(x, y) for x in range(w) for y in range(h)} - {(2, h - 1 - j) for j in range(e)}
        edge = sum((x + a, y + b) not in land for x, y in land for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)))
        if edge > 40:
            return k

