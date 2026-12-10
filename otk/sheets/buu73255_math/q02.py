"""ข้อ 2 — รูปแบบ y_p ของ y″ − 4y = e^{−2x} + x²: −2 is a simple root, so Axe^{−2x}; 0 is not, so Bx² + Cx + D.
The answer is ((1, 1), (0, 2)).
"""

from . import _form

PARAMS = {"char": (2.0, -2.0), "pieces": ((0, -2.0), (2, 0.0))}
ANSWER = ((1, 1), (0, 2))
VARIANTS = [{"char": (-2.0, -2.0)}, {"char": (0.0, 3.0)}, {"pieces": ((1, 2.0), (0, 1j))}]


def solve(char=(2.0, -2.0), pieces=((0, -2.0), (2, 0.0))):
    return _form.solve(char, pieces)


def check(char=(2.0, -2.0), pieces=((0, -2.0), (2, 0.0))):
    return _form.check(char, pieces)
