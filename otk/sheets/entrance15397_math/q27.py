"""ข้อ 27 — B = A⁻¹ − I/2 and B = A⁻² need a = 2, so B = (1/2)[[−1, 1], [−2, 1]].

``check`` gets A⁻¹ from each option and tests the shape of A and BA = A⁻¹."""
PARAMS = {'k': 2}                               # A = [[a, −1], [k, 0]], 2B − 2A⁻¹ + (2/k)I = 0
ANSWER = '1'
VARIANTS = [{'k': 4}]
_O = ((-1, 1, -2, 1), (-1, -1, -2, 1), (-1, -2, 1, 1), (-1, 2, -1, 1))


def solve(k=2):
    b = (-1 / k, 1 / k, -1, k / k - 1 / k)      # A⁻¹ = (1/k)[[0, 1], [−k, a]] with a = k
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(abs(x / 2 - y) < 1e-9 for x, y in zip(o, b))) or 'ไม่มี'


def check(k=2):
    ok = []
    for i, o in enumerate(_O, 1):
        b = [x / 2 for x in o]
        p, q, r, s = b[0] + 1 / k, b[1], b[2], b[3] + 1 / k        # A⁻¹
        d = p * s - q * r
        if d == 0:
            continue
        a = (s / d, -q / d, -r / d, p / d)
        ba = (b[0] * a[0] + b[1] * a[2], b[0] * a[1] + b[1] * a[3], b[2] * a[0] + b[3] * a[2], b[2] * a[1] + b[3] * a[3])
        if abs(a[1] + 1) + abs(a[2] - k) + abs(a[3]) < 1e-9 and all(abs(x - y) < 1e-9 for x, y in zip(ba, (p, q, r, s))):
            ok.append(str(i))
    return ', '.join(ok) or 'ไม่มี'
