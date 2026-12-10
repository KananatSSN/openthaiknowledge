"""ข้อ 1.28 — the slanted path is a parallelogram of base 3 and height 12 (36 m²): 240 − 36 = 204 m² of flowers.

The answer is the flower area. ``check`` uses the shoelace formula."""

PARAMS = {'w': 20, 'h': 12, 'path': 3}
ANSWER = 204
VARIANTS = [{'path': 4}, {'w': 25}, {'h': 10, 'w': 16}]


def solve(w=20, h=12, path=3):
    return w * h - path * h


def check(w=20, h=12, path=3):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    par = shoe([(5, 0), (5 + path, 0), (12 + path, h), (12, h)])
    return int(round(w * h - par))
