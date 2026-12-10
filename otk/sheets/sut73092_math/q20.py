"""ข้อ 20 — พื้นที่ของ R = ½(c/p)(c/q) = 1. ``check`` uses the shoelace formula on the triangle's vertices."""

PARAMS = {"p": 6.0, "q": 3.0, "c": 6.0}
ANSWER = 1.0
VARIANTS = [{"p": 2.0}, {"q": 1.0}, {"c": 12.0}]


def solve(p=6.0, q=3.0, c=6.0):
    return c * c / (2 * p * q)


def check(p=6.0, q=3.0, c=6.0):
    pts = [(0.0, 0.0), (c / p, 0.0), (0.0, c / q)]
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))) / 2
