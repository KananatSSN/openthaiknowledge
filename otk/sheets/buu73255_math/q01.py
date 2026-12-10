"""ข้อ 1 — รูปแบบ y_p ของ y″ − 4y = x eˣ + cos 2x (y_c = c₁e^{−2x} + c₂e^{2x}): 1 and ±2i are not roots, so
y_p = (Ax + B)eˣ + C cos 2x + D sin 2x. The answer is the x-powers (s, s + n) per forcing piece: ((0, 1), (0, 0)).
"""

from . import _form

PARAMS = {"char": (2.0, -2.0), "pieces": ((1, 1.0), (0, 2j))}
ANSWER = ((0, 1), (0, 0))
VARIANTS = [{"char": (1.0, -2.0)}, {"char": (2j, -2j)}, {"pieces": ((2, 2.0), (1, 1j))}]


def solve(char=(2.0, -2.0), pieces=((1, 1.0), (0, 2j))):
    return _form.solve(char, pieces)


def check(char=(2.0, -2.0), pieces=((1, 1.0), (0, 2j))):
    return _form.check(char, pieces)
