"""ข้อ 28 — The outer hexagon is 3 times the inner one.

``check`` counts the triangles; a is the inner area."""
PARAMS = {'a': 438}
ANSWER = 876
VARIANTS = [{'a': 420}]


def solve(a=438):
    # side ratio √3
    return 3 * a - a


def check(a=438):
    # 6 triangles inside; 6 points like them and 6 flat triangles as large
    part = a // 6
    return 6 * part + 6 * part

