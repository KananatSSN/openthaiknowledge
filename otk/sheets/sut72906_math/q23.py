"""ข้อ 23 — เส้นตรงผ่าน (5, 5, 5) และ (3, 5, 7): direction ⟨−2, 0, 2⟩; option 3 (4 − t, 5, 6 + t) passes the midpoint.
The answer is the tuple of options describing that line. ``solve`` tests by cross products; ``check`` by least squares.
"""

from otk.sheets.sut72901_math._lines import matching

OPTIONS = {1: ((4, 5, 6), (-1, 1, -1)), 2: ((4, 5, 6), (-1, -1, 1)), 3: ((4, 5, 6), (-1, 0, 1)), 4: ((4, 5, 6), (1, 1, -1)),
           5: ((4, 5, 6), (1, 1, 1))}
PARAMS = {"a": (5.0, 5.0, 5.0), "b": (3.0, 5.0, 7.0)}
ANSWER = (3,)
VARIANTS = [{"b": (3.0, 3.0, 7.0)}, {"a": (5.0, 3.0, 5.0)}, {"a": (3.0, 4.0, 7.0), "b": (5.0, 6.0, 5.0)}]


def solve(a=(5.0, 5.0, 5.0), b=(3.0, 5.0, 7.0)):
    return matching(OPTIONS, a, tuple(q - p for p, q in zip(a, b)))


def check(a=(5.0, 5.0, 5.0), b=(3.0, 5.0, 7.0)):
    return matching(OPTIONS, a, tuple(q - p for p, q in zip(a, b)), numeric=True)
