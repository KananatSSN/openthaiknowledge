"""ข้อ 17 — 4(x³ + 8) = −76 gives x = −3 and det B = 8x = −24. det C is 3, −3, 9 and −5: only −72 lies between −100 and −50.

``d`` is the −76. The answer lists the choices that fit. ``check`` tries whole x and multiplies the matrices."""
PARAMS = {'d': -76}
ANSWER = (1,)
VARIANTS = [{'d': 140}, {'d': 36}, {'d': -224}]
CS = ((1, -1, 1, 2), (-1, 2, 1, 1), (2, 1, -1, 4), (2, 1, 3, -1))


def solve(d):
    v = d / 4 - 8
    x = round(abs(v) ** (1 / 3)) * (1 if v > 0 else -1)
    assert x ** 3 == v
    return tuple(i for i, (p, q, r, s) in enumerate(CS, 1) if -100 < 8 * x * (p * s - q * r) < -50)


def check(d):
    x = next(x for x in range(-20, 21) if 4 * (x * x * x + 8) == d)
    out = []
    for i, (p, q, r, s) in enumerate(CS, 1):
        M = (-2 * p - 4 * x * r, -2 * q - 4 * x * s, 2 * p, 2 * q)
        if -100 < M[0] * M[3] - M[1] * M[2] < -50:
            out.append(i)
    return tuple(out)
