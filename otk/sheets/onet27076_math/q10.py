"""ข้อ 10 — (−4, 1) → (−2, 1) → (−1, −2).

``check`` uses complex numbers; right is the 2."""
PARAMS = {'right': 2}
ANSWER = (-1, -2)
VARIANTS = [{'right': 3}]


def solve(right=2):
    return (-1, -4 + right)


def check(right=2):
    z = (-4 + 1j + right) * 1j
    return (int(z.real), int(z.imag))

