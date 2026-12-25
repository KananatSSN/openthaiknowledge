"""ข้อ 14 — (1 − i)³ = −2 − 2i gives 3x − 2y = 3 and 5x − 2y = 7: z = 2 + 1.5i. ก: the left is −2 and the right 1.5. ข: 1/z = (8 − 6i)/25,
not /7. Both are wrong.

``w`` is the right side of the equation and ``den`` the 7. ``check`` solves from trial values and evaluates both claims."""
PARAMS = {'w': 3 + 7j, 'den': 7}
ANSWER = 'ไม่มี'
VARIANTS = [{'den': 25}, {'w': 5 + 7j}, {'w': 6 + 14j, 'den': 50}]


def solve(w, den):
    x = (w.imag - w.real) / 2
    y = (3 * x - w.real) / 2
    # Im of the conjugate of iz is −x, and −Re(iz) = y; 1/z = (8 − 6i)/den means z = den(8 + 6i)/100
    first = x == -y
    second = abs(complex(x, y) - den * (8 + 6j) / 100) < 1e-12
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'


def check(w, den):
    p, q = 3 + 5j, (1 - 1j) ** 3
    det = p.real * q.imag - p.imag * q.real
    z = complex((w.real * q.imag - w.imag * q.real) / det, (p.real * w.imag - p.imag * w.real) / det)
    assert abs(z.real * p + z.imag * q - w) < 1e-9
    first = abs(((1j).conjugate() * z.conjugate()).imag + (1j * z).real) < 1e-9
    return ('ก' if first else '') + ('ข' if abs(1 / z - (8 - 6j) / den) < 1e-9 else '') or 'ไม่มี'
