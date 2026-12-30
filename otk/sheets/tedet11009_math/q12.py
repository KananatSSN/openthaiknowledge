"""ข้อ 12 — The triangles ABD and CAE are congruent: DE = 5 + 12.

``check`` computes with coordinates; b is the 12 cm."""
PARAMS = {'b': 12}
ANSWER = 17
VARIANTS = [{'b': 9}]


def solve(b=12):
    return b + 5


def check(b=12):
    # the line is the x axis and A = (0, 0); turning AB by a right angle gives AC
    for i in range(1, 200):
        B = complex(-i / 4, -b)
        C = B * 1j
        if abs(C.imag + 5) < 1e-9:
            return C.real - B.real
    return None

