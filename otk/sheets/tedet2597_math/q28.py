"""ข้อ 28 — The triangle MCD is half of the trapezium: 30h/2 = 300.

``check`` uses coordinates; s is the 600."""
PARAMS = {'s': 600}
ANSWER = 20
VARIANTS = [{'s': 450}]


def solve(s=600):
    return s / 30


def check(s=600):
    out = set()
    for t in (0.4, 0.7, 1.3):                # AD is t times BC
        # C = (0, 0), D = (30, 0), B = (u, v), A = D + t(u, v)
        v = 2 * s / (30 * (1 + t))           # the area is 30v(1 + t)/2
        out.add(round((v + t * v) / 2, 9))
    return out.pop() if len(out) == 1 else None

