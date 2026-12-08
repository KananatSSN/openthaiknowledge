"""Theory 1 h: eta'* = 1 - sqrt(1 - eta) = 1 - sqrt(T_C/T_H) maximises the endoreversible power."""

from math import sqrt

from ._engine import maximise


def solve(t_hot=600.0, t_cold=300.0):
    return 1 - sqrt(t_cold / t_hot)


def check(t_hot=600.0, t_cold=300.0):
    eta = 1 - t_cold / t_hot
    return maximise(lambda e: e * (eta - e) / (1 - e), 0.0, eta)


PARAMS = {"t_hot": 600.0, "t_cold": 300.0}
VARIANTS = [{"t_hot": 800.0, "t_cold": 200.0}, {"t_hot": 500.0, "t_cold": 400.0}, {"t_hot": 1200.0, "t_cold": 300.0}]
TOL = 1e-7
ANSWER = solve(**PARAMS)
