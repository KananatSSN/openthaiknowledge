"""ข้อ 1.9 — r = −3 cos θ: a circle through the origin, to its left: graph (ก).

The answer is the printed graph's letter, matched by signature (``_graphs``; the amplitude does not change the shape): ``solve``
from the formula, ``check`` by sampling the curve.
"""

from ._graphs import match

PARAMS = {"opt": ("lim_cos", 0, -3)}
ANSWER = "ก"
VARIANTS = [{"opt": ("rose_sin", 0, 4)}, {"opt": ("lim_cos", 1, 2)}, {"opt": ("lim_cos", 0, 3)}]
NOTE = "A graph-matching item; the printed graphs are encoded by the transcriber's description of them."


def solve(opt=("lim_cos", 0, -3)):
    return match(opt)


def check(opt=("lim_cos", 0, -3)):
    return match(opt, numeric=True)
