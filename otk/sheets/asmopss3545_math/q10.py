"""ข้อ 10 — h(cot 30° + cot 40°) = 400 gives h = 136.8. The key has 173, the height for angles of 30° and 60°.

``check`` uses the sine rule in the triangle of the two girls and the tree top."""
from math import radians, sin, tan

PARAMS = {'a': 30, 'b': 40}
ANSWER = 137
VARIANTS = [{'b': 60}]


def solve(a=30, b=40):
    return round(400 / (1 / tan(radians(a)) + 1 / tan(radians(b))))


def check(a=30, b=40):
    sight = 400 * sin(radians(b)) / sin(radians(180 - a - b))
    return round(sight * sin(radians(a)))
