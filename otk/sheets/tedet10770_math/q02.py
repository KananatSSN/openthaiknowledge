"""ข้อ 2 — Four triangles.

``check`` uses the outer angles; n is the number of sides."""
PARAMS = {'n': 6}
ANSWER = 720
VARIANTS = [{'n': 8}]


def solve(n=6):
    return (n - 2) * 180


def check(n=6):
    return n * (180 - 360 / n)

