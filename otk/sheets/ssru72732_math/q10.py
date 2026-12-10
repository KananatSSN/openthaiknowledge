"""ข้อ 1.10 — r = 1 + 2 cos θ: a limaçon with its large loop on the right: graph (ง).

The answer is the printed graph's letter, matched by signature (``_graphs``; the amplitude does not change the shape): ``solve``
from the formula, ``check`` by sampling the curve.
"""

from ._graphs import match

PARAMS = {"opt": ("lim_cos", 1, 2)}
ANSWER = "ง"
VARIANTS = [{"opt": ("lim_cos", 1, -2)}, {"opt": ("rose_cos", 0, 4)}, {"opt": ("lim_cos", 0, -3)}]
NOTE = "A graph-matching item; the printed graphs are encoded by the transcriber's description of them."


def solve(opt=("lim_cos", 1, 2)):
    return match(opt)


def check(opt=("lim_cos", 1, 2)):
    return match(opt, numeric=True)
