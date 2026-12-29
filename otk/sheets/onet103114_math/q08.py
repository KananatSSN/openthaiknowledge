"""ข้อ 8 — The height is 18 − 8 = 10, so AD = 10√2, CB = 20/√3 and AB = 18 + 10/√3: in all 26 + 10(√2 + √3).

``check`` places the corners and measures."""
import math

PARAMS = {'to_foot': 18, 'dc': 8}
ANSWER = 26 + 10 * (math.sqrt(2) + math.sqrt(3))
VARIANTS = [{'to_foot': 20}, {'dc': 5}, {'to_foot': 12, 'dc': 3}]


def solve(to_foot=18, dc=8):
    h = to_foot - dc
    return to_foot + dc + h * (math.sqrt(2) + math.sqrt(3))


def check(to_foot=18, dc=8):
    a, d = (0.0, 0.0), (to_foot - dc, -(to_foot - dc) * math.tan(math.radians(45)))
    c = (to_foot, d[1])
    b = (to_foot - d[1] / math.tan(math.radians(60)), 0.0)
    return math.dist(a, b) + math.dist(b, c) + math.dist(c, d) + math.dist(d, a)
