"""ข้อ 12 — Three cuts give at most 7 pieces; four cuts can separate the 8 strawberries.

``check`` adds the largest number of new pieces cut by cut and, for the cake of the picture, tests four real cuts; s is the number of strawberries."""
import math

PARAMS = {'s': 8}
ANSWER = 4
VARIANTS = [{'s': 12}]


# the strawberries as measured in the picture (centre 411, 820, radius 102) and four cuts by the angles of their ends
BERRIES = ((363, 756), (439, 744), (465, 805), (331, 827), (394, 849), (485, 857), (350, 877), (429, 890))
CUTS = ((263, 84), (88, 233), (73, 309), (162, 359))


def solve(s=8):
    return next(n for n in range(20) if 1 + n + n * (n - 1) // 2 >= s)


def check(s=8):
    pieces, cuts = 1, 0
    while pieces < s:
        cuts += 1
        pieces += cuts
    if s == len(BERRIES):
        sides = set()
        for x, y in BERRIES:
            side = []
            for a, b in CUTS:
                (p, r), (u, v) = [(411 + 102 * math.cos(math.radians(t)), 820 + 102 * math.sin(math.radians(t))) for t in (a, b)]
                side.append((u - p) * (y - r) > (v - r) * (x - p))
            sides.add(tuple(side))
        assert len(sides) == s and len(CUTS) == cuts
    return cuts

