"""Theory 1 b: Q_H = R T_H ln(V_b/V_a) for one mole on the hot isotherm."""

from math import log

from ._engine import R, simpson


def solve(t_hot=600.0, alpha=3.0):
    return R * t_hot * log(alpha)


def check(t_hot=600.0, alpha=3.0):
    # First law on an isotherm: Q = W = integral of p dV with p = RT/V.
    return simpson(lambda v: R * t_hot / v, 1.0, alpha)


PARAMS = {"t_hot": 600.0, "alpha": 3.0}
VARIANTS = [{"t_hot": 500.0, "alpha": 2.0}, {"t_hot": 800.0, "alpha": 5.0}, {"t_hot": 400.0, "alpha": 10.0}]
TOL = 1e-9
ANSWER = solve(**PARAMS)
