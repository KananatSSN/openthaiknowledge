"""Experiment 2: ความคลาดเคลื่อนของความเร่ง Delta a = a(Ds/s + 2 Dt/t) (m/s^2)."""

from . import q37
from ._rolling import mean


def solve(distance_cm=60.0, distance_error_cm=0.5, times=(4.56, 4.47, 4.57)):
    t = mean(times)
    a = 2 * distance_cm / 100 / t**2
    return a * (distance_error_cm / distance_cm + 2 * q37.solve(times) / t)


def check(distance_cm=60.0, distance_error_cm=0.5, times=(4.56, 4.47, 4.57)):
    # Sum of absolute first-order contributions by finite differences.
    t = sum(times) / len(times)
    dt = q37.check(times)

    def acc(s, tt):
        return 2 * s / 100 / tt**2

    h = 1e-6
    ds_part = abs(acc(distance_cm + h, t) - acc(distance_cm - h, t)) / (2 * h) * distance_error_cm
    dt_part = abs(acc(distance_cm, t + h) - acc(distance_cm, t - h)) / (2 * h) * dt
    return ds_part + dt_part


PARAMS = {"distance_cm": 60.0, "distance_error_cm": 0.5, "times": (4.56, 4.47, 4.57)}
VARIANTS = [
    {"distance_cm": 60.0, "distance_error_cm": 0.5, "times": (3.40, 3.40, 3.25)},
    {"distance_cm": 50.0, "distance_error_cm": 0.2, "times": (2.97, 2.94, 2.97)},
    {"distance_cm": 80.0, "distance_error_cm": 1.0, "times": (2.16, 2.22, 2.15)},
]
TOL = 1e-7
ANSWER = solve(**PARAMS)
