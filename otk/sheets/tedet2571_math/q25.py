"""ข้อ 25 — Each seam joins two sides and each corner three pieces.

``check`` takes the corners from the pentagons and the seams from Euler's rule; p and h are the 12 pentagons and the 20 hexagons."""
PARAMS = {'p': 12, 'h': 20}
ANSWER = 150
VARIANTS = [{'p': 12, 'h': 0}]


def solve(p=12, h=20):
    s = 5 * p + 6 * h
    return s // 2 + s // 3


def check(p=12, h=20):
    corners = 5 * p if h else 20                  # with hexagons, each corner lies on one pentagon
    seams = corners + p + h - 2
    return seams + corners

