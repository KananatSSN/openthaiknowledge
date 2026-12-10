"""ข้อ 27 — เส้นตรงผ่าน (2, −1, 3) และ (1, 2, 3): direction ⟨−1, 3, 0⟩; option 1 (1 − t, 2 + 3t, 3). The answer is the tuple of
options describing that line. ``solve`` tests by cross products; ``check`` by least squares.
"""

from ._lines import matching

OPTIONS = {1: ((1, 2, 3), (-1, 3, 0)), 2: ((2, -1, 3), (-1, -3, 0)), 3: ((2, -1, 3), (1, 3, 0)), 4: ((1, 2, 0), (1, 2, 0)),
           5: ((2, 1, 0), (1, 2, 0))}
PARAMS = {"a": (2.0, -1.0, 3.0), "b": (1.0, 2.0, 3.0)}
ANSWER = (1,)
VARIANTS = [{"b": (3.0, 2.0, 3.0)}, {"a": (0.0, 5.0, 3.0)}, {"a": (1.0, 2.0, 0.0), "b": (2.0, 4.0, 0.0)}]


def solve(a=(2.0, -1.0, 3.0), b=(1.0, 2.0, 3.0)):
    return matching(OPTIONS, a, tuple(q - p for p, q in zip(a, b)))


def check(a=(2.0, -1.0, 3.0), b=(1.0, 2.0, 3.0)):
    return matching(OPTIONS, a, tuple(q - p for p, q in zip(a, b)), numeric=True)
