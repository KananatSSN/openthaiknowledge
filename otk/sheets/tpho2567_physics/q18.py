"""Theory 2 f: อุณหภูมิจากแบบจำลองกำแพงคูลอมบ์. SI unless the argument name states mm/cm/fm."""

from math import pi, exp
from ._zpinch import E, EPS0, KB
from ._piston import integral


def solve(separation_fm=100.0):
    return E**2 / (12 * pi * EPS0 * KB * separation_fm * 1e-15)


def check(separation_fm=100.0):
    # Work against Coulomb force using r'=r exp(t), then divide by 3k.
    separation = separation_fm * 1e-15
    work = integral(lambda t: E**2 / (4 * pi * EPS0 * separation * exp(t)), 0, 30, n=2000)
    return work / (3 * KB)


PARAMS = {"separation_fm": 100.0}
VARIANTS = [{"separation_fm": 50.0}, {"separation_fm": 150.0}, {"separation_fm": 200.0}]
TOL = 1e-8
ANSWER = 55601497.627562426
