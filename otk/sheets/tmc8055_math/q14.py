"""ข้อ 14 — a² + ab = −pa and ab + b² = −pb have the sum p² and the product p²q: x² − p²x + p²q = 0.

``check`` uses the roots; a and b are the roots and the answer is the pair of coefficients in p²."""
PARAMS = {'a': 2, 'b': 3}
ANSWER = (-1, 6)
VARIANTS = [{'a': 1, 'b': 4}]


def solve(a=2, b=3):
    q = a * b
    return (-1, q)                                          # −1 · p² and q · p²


def check(a=2, b=3):
    p2 = (a + b) ** 2
    r, s = a * a + a * b, a * b + b * b
    return (-(r + s) // p2, r * s // p2)

