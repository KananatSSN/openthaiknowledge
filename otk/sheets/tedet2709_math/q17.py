"""ข้อ 17 — Tiles of 4, 4 and 62 cm: 1034 against 330 + 4.

``check`` tries the tile sizes; b is the width of part B in cm."""
from math import gcd

PARAMS = {'b': 60}
ANSWER = 700
VARIANTS = [{'b': 48}]


def solve(b=60):
    h, last = 150 - 62, 248 - 144 - b
    a, m, c = gcd(144, last, h), gcd(b, h), gcd(248, 62)
    return abs((144 + last) * h // a ** 2 - b * h // m ** 2 - 248 * 62 // c ** 2)


def check(b=60):
    def tiles(*parts):
        side = max(s for s in range(1, 249) if all(w % s == 0 and h % s == 0 for w, h in parts))
        return sum((w // side) * (h // side) for w, h in parts)
    return abs(tiles((144, 88), (248 - 144 - b, 88)) - tiles((b, 88)) - tiles((248, 62)))

