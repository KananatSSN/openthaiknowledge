"""ข้อ 2.2 — the living room needs 225 tiles of 40 cm, 37.5 boxes so 38 (12160 baht); the bedroom 96 tiles of 50 cm, 16 boxes (9520
baht): 25000 − 21680 = 3320 left.

The answer is the money left (negative if short). Sizes are in centimetres. ``solve`` uses areas; ``check`` counts tiles along each
wall."""

from fractions import Fraction

PARAMS = {'money': 25000, 'rooms': ((600, 600, 40, 320), (400, 600, 50, 595)), 'per_box': 6}
ANSWER = 3320
VARIANTS = [{'money': 30000}, {'per_box': 5}, {'rooms': ((600, 600, 50, 320), (400, 600, 40, 595))}]
NOTE = 'Boxes are bought whole and tiles fit the rooms exactly.'


def solve(money=25000, rooms=((600, 600, 40, 320), (400, 600, 50, 595)), per_box=6):
    cost = 0
    for w, ln, t, price in rooms:
        tiles = Fraction(w * ln, t * t)
        boxes = -(-tiles // per_box)
        cost += int(boxes) * price
    return money - cost


def check(money=25000, rooms=((600, 600, 40, 320), (400, 600, 50, 595)), per_box=6):
    import math
    cost = 0
    for w, ln, t, price in rooms:
        tiles = math.ceil(w / t) * math.ceil(ln / t)
        cost += math.ceil(tiles / per_box) * price
    return money - cost
