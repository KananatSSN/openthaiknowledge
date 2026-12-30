"""ข้อ 17 — A goes to (1, 0) and B to (0, −1). The answer is the option number.

``check`` moves many points of the segment; o lists the slope and the constant of the options."""
PARAMS = {'o': ((1, -1), (1, -2), (1, 0), (-1, -1), (-1, 1))}
ANSWER = 1
VARIANTS = [{'o': ((-1, 1), (1, -2), (1, 0), (-1, -1), (1, -1))}]


def solve(o=((1, -1), (1, -2), (1, 0), (-1, -1), (-1, 1))):
    (ax, ay), (bx, by) = [(y, -x + 1) for x, y in ((1, 1), (2, 0))]
    m = (by - ay) // (bx - ax)
    return o.index((m, ay - m * ax)) + 1


def check(o=((1, -1), (1, -2), (1, 0), (-1, -1), (-1, 1))):
    pts = []
    for k in range(5):
        p = complex(1 + k / 4, 1 - k / 4)
        p = -p.conjugate() + 1
        pts.append((p.imag, p.real))
    ok = [i for i, (m, c) in enumerate(o, 1) if all(abs(m * x + c - y) < 1e-12 for x, y in pts)]
    return ok[0] if len(ok) == 1 else None

