"""Experiment 2: ความคลาดเคลื่อนของเวลาเฉลี่ย sigma/sqrt(N) (s)."""

from math import sqrt

from ._rolling import mean


def solve(times=(4.56, 4.47, 4.57)):
    m = mean(times)
    sigma = sqrt(sum((t - m) ** 2 for t in times) / (len(times) - 1))
    return sigma / sqrt(len(times))


def check(times=(4.56, 4.47, 4.57)):
    import numpy as np

    return float(np.std(times, ddof=1) / np.sqrt(len(times)))


PARAMS = {"times": (4.56, 4.47, 4.57)}
VARIANTS = [{"times": (3.40, 3.40, 3.25)}, {"times": (2.97, 2.94, 2.97)}, {"times": (2.16, 2.22, 2.15)}]
TOL = 1e-12
ANSWER = solve(**PARAMS)
