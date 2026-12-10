"""Theory 1 c: W = R (T_H - T_C) ln(V_b/V_a) per cycle for one mole."""

from math import log

from ._engine import R, cycle_work


def solve(t_hot=600.0, t_cold=300.0, alpha=3.0):
    return R * (t_hot - t_cold) * log(alpha)


def check(t_hot=600.0, t_cold=300.0, alpha=3.0):
    return cycle_work(t_hot, t_cold, alpha)


PARAMS = {"t_hot": 600.0, "t_cold": 300.0, "alpha": 3.0}
VARIANTS = [
    {"t_hot": 500.0, "t_cold": 300.0, "alpha": 2.0},
    {"t_hot": 900.0, "t_cold": 350.0, "alpha": 4.0},
    {"t_hot": 450.0, "t_cold": 280.0, "alpha": 6.0},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
