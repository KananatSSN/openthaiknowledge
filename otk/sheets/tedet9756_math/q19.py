"""ข้อ 19 — (6, 8) → (−6, 8) → (−6, 6) → (6, 6).

``check`` runs the program with complex numbers; x and y are the start (6, 8)."""
PARAMS = {'y': 8, 'x': 6}
ANSWER = 12
VARIANTS = [{'y': 5, 'x': 3}]


def solve(y=8, x=6):
    p = (-x, y)
    p = (p[0] - 2, p[1]) if p[1] < -3 * p[0] - 12 else (p[0], p[1] - 2)
    p = (p[0], -p[1]) if 3 * p[1] > 2 * p[0] + 48 else (-p[0], p[1])
    return sum(p) if p[0] == p[1] else None


def check(y=8, x=6):
    z = complex(x, y)
    for _ in range(50):
        z = 0j if z.imag == 2 * z.real else -z.conjugate()
        z = z - 2 if z.imag < -3 * z.real - 12 else z - 2j
        z = z.conjugate() if z.imag > 2 / 3 * z.real + 16 else -z.conjugate()
        if z.real == z.imag:
            return z.real + z.imag
    return None

