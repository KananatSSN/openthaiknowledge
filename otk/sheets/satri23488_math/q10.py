"""ข้อ 10 — the inverted U is 2.6 × 1.2 on top plus two legs 0.8 × 1.5: 5.52 m², 138 tiles of 20 × 20 cm.

The answer is the tiles. Lengths are in centimetres. ``check`` counts 10 cm cells."""

from fractions import Fraction

PARAMS = {'w': 260, 'h': 270, 'top': 120, 'gap': 100, 'tile': 20}
ANSWER = 138
VARIANTS = [{'gap': 60}, {'h': 300}, {'w': 300, 'tile': 10}]


def solve(w=260, h=270, top=120, gap=100, tile=20):
    leg = (w - gap) // 2
    area = w * top + 2 * leg * (h - top)
    v = Fraction(area, tile * tile)
    return int(v) if v.denominator == 1 else float(v)


def check(w=260, h=270, top=120, gap=100, tile=20):
    cells = 0
    for x in range(0, w, 10):
        for y in range(0, h, 10):
            in_gap = (w - gap) / 2 <= x < (w + gap) / 2 and y < h - top
            cells += not in_gap
    v = Fraction(cells * 100, tile * tile)
    return int(v) if v.denominator == 1 else float(v)
