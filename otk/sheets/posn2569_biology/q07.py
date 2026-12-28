"""Q7: 20 small stage divisions of 5 µm lie over 40 ocular divisions, so one ocular division is 2.5 µm
and a cell 30 divisions long is 75 µm (ค).

Figure: the stage scale is numbered 0 to 100, but it has one small mark every 5, so there are 20 small
divisions. Read as 100 divisions, no printed option would be right.
"""

from fractions import Fraction


def solve(stage=20, microns=5, ocular=40, length=30):
    return Fraction(stage * microns, ocular) * length


def check(stage=20, microns=5, ocular=40, length=30):
    """Lay the cell on the stage scale instead: it covers this many stage divisions."""
    return Fraction(length, ocular) * stage * microns


PARAMS = {"stage": 20, "microns": 5, "ocular": 40, "length": 30}
VARIANTS = [{"stage": 8, "microns": 10, "ocular": 50, "length": 25},
            {"stage": 12, "microns": 10, "ocular": 30, "length": 14},
            {"stage": 18, "microns": 10, "ocular": 40, "length": 16}]
ANSWER = solve(**PARAMS)
