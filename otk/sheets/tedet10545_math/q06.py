"""ข้อ 6 — A pentagonal prism: 15 + 10 + 7.

``check`` counts edges from the sides of the faces and uses Euler's formula; n is the number of sides of the base."""
PARAMS = {'n': 5}
ANSWER = 32
VARIANTS = [{'n': 6}]


def solve(n=5):
    return 3 * n + 2 * n + n + 2


def check(n=5):
    faces = [n, n] + [4] * n
    edges = sum(faces) // 2
    return 2 * edges + 2

