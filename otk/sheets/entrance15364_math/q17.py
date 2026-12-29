"""ข้อ 17 — d tan 60° = (d − 20) tan 75° gives d = 10(2 + √3).

``check`` uses the sine rule in the slanting triangle."""
from math import cos, pi, sin, tan

PARAMS = {'far': 60, 'near': 75, 'walk': 20}
ANSWER = 37.32050807568877
VARIANTS = [{'near': 90 - 15 / 2}, {'far': 45, 'walk': 10}]


def solve(far=60, near=75, walk=20):
    p, q = tan(far * pi / 180), tan(near * pi / 180)
    return walk * q / (q - p)


def check(far=60, near=75, walk=20):
    line = walk * sin((180 - near) * pi / 180) / sin((near - far) * pi / 180)
    return line * cos(far * pi / 180)
