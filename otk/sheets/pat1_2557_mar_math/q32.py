"""ข้อ 32 — z = 0 or 3z̄ + 4z = 28 − i, z = 4 − i. |0 + i| = 1 and |4 − i + i| = 4: 5.

``w`` is the 28 − i. ``check`` solves for the parts of z from trial values and tests both numbers in the printed equation."""
PARAMS = {'w': 28 - 1j}
ANSWER = 5
VARIANTS = [{'w': 14 + 2j}, {'w': 21 + 3j}, {'w': 7 - 1j}]


def solve(w):
    z = complex(w.real / 7, w.imag)
    return sum({1.0, round(abs(z + 1j), 12)})


def check(w):
    g = lambda z: 3 * abs(z) ** 2 - w * z + 4 * z * z
    h = lambda z: 3 * z.conjugate() + 4 * z
    p, q = h(1 + 0j), h(1j)
    det = p.real * q.imag - p.imag * q.real
    z = complex((w.real * q.imag - w.imag * q.real) / det, (p.real * w.imag - p.imag * w.real) / det)
    values = []
    for root in (0j, z):
        assert abs(g(root)) < 1e-9
        size = abs(root + 1j)
        if all(abs(size - v) > 1e-9 for v in values):
            values.append(size)
    return sum(values)
