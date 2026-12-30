"""ข้อ 17 — 32 + 94.

``check`` adds the circle and the triangle and takes away what lies in one only; c lists the circle."""
PARAMS = {'c': (32, 94, 100, 48, 51)}
ANSWER = 126
VARIANTS = [{'c': (32, 94, 62, 100, 48, 51)}]


def solve(c=(32, 94, 100, 48, 51)):
    return sum(v for v in (62, 81, 32, 94) if v in c)


def check(c=(32, 94, 100, 48, 51)):
    triangle = {62, 81, 32, 94}
    return (sum(triangle) + sum(c) - sum(triangle ^ set(c))) // 2

