"""ข้อ 5 — พื้นที่ของ R: ∫_{c/2}^{c} (2x − c) dx = c²/4 = 4 (c = 4). ``check`` uses the shoelace formula on the vertices."""

PARAMS = {"c": 4.0}
ANSWER = 4.0
VARIANTS = [{"c": 2.0}, {"c": 6.0}, {"c": 8.0}]


def solve(c=4.0):
    return c * c / 4


def check(c=4.0):
    pts = [(c / 2, c / 2), (c, c), (c, 0.0)]
    s = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))
    return abs(s) / 2
