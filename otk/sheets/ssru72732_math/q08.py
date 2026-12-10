"""ข้อ 1.8 — r = 3 sin 4θ: an eight-petal rose with no petal on an axis: graph (ข).

The answer is the printed graph's letter, matched by signature (``_graphs``; the amplitude does not change the shape): ``solve``
from the formula, ``check`` by sampling the curve.
"""

from ._graphs import match

PARAMS = {"opt": ("rose_sin", 0, 4)}
ANSWER = "ข"
VARIANTS = [{"opt": ("lim_cos", 0, -4)}, {"opt": ("lim_cos", 1, -2)}, {"opt": ("lim_sin", 0, 4)}]
NOTE = "A graph-matching item; the printed graphs are encoded by the transcriber's description of them."


def solve(opt=("rose_sin", 0, 4)):
    return match(opt)


def check(opt=("rose_sin", 0, 4)):
    return match(opt, numeric=True)
