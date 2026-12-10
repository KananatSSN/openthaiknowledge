"""ข้อ 1.21 — the road is a parallelogram of base 5 and height 15 (75 m²), leaving 225 − 75 = 150 m².

The answer is the area left. ``check`` uses the shoelace formula on the two triangles left."""

PARAMS = {'s': 15, 'w': 5}
ANSWER = 150
VARIANTS = [{'w': 3}, {'s': 20}, {'s': 12, 'w': 4}]


def solve(s=15, w=5):
    return s * s - w * s


def check(s=15, w=5):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    v = shoe([(w, 0), (s, 0), (s, s)]) + shoe([(0, 0), (0, s), (s - w, s)])
    return int(round(v))
