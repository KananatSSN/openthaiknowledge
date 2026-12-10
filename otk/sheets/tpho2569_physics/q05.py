"""Theory 1 e: P = p_a A v f(alpha, beta), f = (1-1/beta) ln(alpha) / (2 (beta^(3/2) alpha - 1)), gamma=5/3.

Pressure in kPa, area in cm2, speed in m/s; power in watts.
"""

from math import log

from ._engine import R, cycle_work


def solve(p_kpa=200.0, area_cm2=50.0, speed=2.0, alpha=4.0, beta=2.0):
    f = (1 - 1 / beta) * log(alpha) / (2 * (beta ** 1.5 * alpha - 1))
    return p_kpa * 1e3 * area_cm2 * 1e-4 * speed * f


def check(p_kpa=200.0, area_cm2=50.0, speed=2.0, alpha=4.0, beta=2.0):
    # Build one physical mole: pick V_a, get T_H from p_a V_a = R T_H, run the cycle.
    v_a = 1e-3
    t_hot = p_kpa * 1e3 * v_a / R
    t_cold = t_hot / beta
    work = cycle_work(t_hot, t_cold, alpha)
    v_c = alpha * v_a * (t_hot / t_cold) ** 1.5
    period = 2 * (v_c - v_a) / (area_cm2 * 1e-4 * speed)
    return work / period


PARAMS = {"p_kpa": 200.0, "area_cm2": 50.0, "speed": 2.0, "alpha": 4.0, "beta": 2.0}
VARIANTS = [
    {"p_kpa": 100.0, "area_cm2": 20.0, "speed": 1.0, "alpha": 3.0, "beta": 1.5},
    {"p_kpa": 500.0, "area_cm2": 80.0, "speed": 0.5, "alpha": 10.0, "beta": 3.0},
    {"p_kpa": 300.0, "area_cm2": 40.0, "speed": 4.0, "alpha": 2.0, "beta": 5 / 3},
]
TOL = 1e-8
ANSWER = solve(**PARAMS)
