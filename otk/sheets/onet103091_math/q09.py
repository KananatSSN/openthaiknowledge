"""ข้อ 9 — (−3, 7) → (3, 7) → (8, 7).

``check`` uses complex numbers; right is the 5."""
PARAMS = {'right': 5}
ANSWER = (8, 7)
VARIANTS = [{'right': 4}]


def solve(right=5):
    return (3 + right, 7)


def check(right=5):
    z = -complex(-3, 7).conjugate() + right
    return (int(z.real), int(z.imag))

