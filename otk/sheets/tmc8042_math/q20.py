"""ข้อ 20 — 2z = 2 + 2i gives z = 1 + i, and 1 · 5 · 25 = 125.

``check`` solves for the two parts of z; r is the real part 2 of the right side."""
PARAMS = {'r': 2}
ANSWER = 125
VARIANTS = [{'r': 1}]


def solve(r=2):
    w = complex(r, -1)
    z = (1 + 1j * w) / (w + 1j)
    return round(abs((z - 1j) * (2 * z - 1j) * (4 * z - 1j)) ** 2, 9)


def check(r=2):
    # 1 − i(x + yi) = (r − i)(x + (y − 1)i): 1 + y = rx + y − 1 and −x = r(y − 1) − x
    x, y = 2 / r, 1
    assert abs((1 - 1j * complex(x, y)) - complex(r, -1) * complex(x, y - 1)) < 1e-12
    out = 1
    for k in (1, 2, 4):
        out *= (k * x) ** 2 + (k * y - 1) ** 2
    return round(out, 9)
