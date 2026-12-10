"""ข้อ 7 — with north up, C (bottom right) lies south-east of A (top left).

The answer is the direction. ``check`` uses compass angles."""

PARAMS = {'A': (0, 1), 'C': (1, 0)}
ANSWER = "SE"
VARIANTS = [{'C': (-1, 0)}, {'C': (1, 2)}, {'A': (1, 0), 'C': (0, 1)}]


def solve(A=(0, 1), C=(1, 0)):
    dx, dy = C[0] - A[0], C[1] - A[1]
    return ("N" if dy > 0 else "S" if dy < 0 else "") + ("E" if dx > 0 else "W" if dx < 0 else "")


def check(A=(0, 1), C=(1, 0)):
    import math
    ang = math.degrees(math.atan2(C[1] - A[1], C[0] - A[0])) % 360
    names = {45: "NE", 135: "NW", 225: "SW", 315: "SE", 0: "E", 90: "N", 180: "W", 270: "S"}
    return names[min(names, key=lambda a: min(abs(a - ang), 360 - abs(a - ang)))]
