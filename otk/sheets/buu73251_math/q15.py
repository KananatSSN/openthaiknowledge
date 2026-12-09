"""ข้อ 15 — รูปแบบ y_p ของ y″ + 4y′ = x² + xe^{−4x} + sin x: roots 0, −4, so x(Ax² + Bx + C) + x(Dx + E)e^{−4x}
+ F cos x + G sin x. The answer is the x-powers per piece: ((1, 3), (1, 2), (0, 0)) (buu73255 ``_form``).
"""

from otk.sheets.buu73255_math import _form

PARAMS = {"char": (0.0, -4.0), "pieces": ((2, 0.0), (1, -4.0), (0, 1j))}
ANSWER = ((1, 3), (1, 2), (0, 0))
VARIANTS = [{"char": (0.0, 0.0)}, {"char": (1j, -1j)}, {"pieces": ((0, 0.0), (2, 4.0), (1, 1j))}]


def solve(char=(0.0, -4.0), pieces=((2, 0.0), (1, -4.0), (0, 1j))):
    return _form.solve(char, pieces)


def check(char=(0.0, -4.0), pieces=((2, 0.0), (1, -4.0), (0, 1j))):
    return _form.check(char, pieces)
