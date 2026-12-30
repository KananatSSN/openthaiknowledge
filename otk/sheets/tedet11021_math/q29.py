"""ข้อ 29 — Two in each of the 84 rectangles.

``check`` measures the angles of the triangles; n is the number of figures."""
PARAMS = {'n': 169}
ANSWER = 168
VARIANTS = [{'n': 180}]


def solve(n=169):
    return 2 * (n // 2)


def check(n=169):
    count = 0
    for k in range(n):
        w, h = (2, 2) if k % 2 == 0 else (4, 2)
        # the middle has two sides of the same length; the third side is w or h
        leg = w * w / 4 + h * h / 4
        count += sum(2 * leg > side * side for side in (w, h, w, h))
    return count

