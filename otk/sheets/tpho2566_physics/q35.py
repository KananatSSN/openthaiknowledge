"""Experiment 1a: มวลต่อขดของสลิงกี้. Source readings or explicitly synthetic variants."""


def solve(mass=18.1, coils=29):
    return mass / coils


def check(mass=18.1, coils=29):
    # Reconstruct the measured total by inverse multiplication.
    lo, hi = 0.0, mass
    for _ in range(100):
        value = (lo + hi) / 2
        if value * coils < mass:
            lo = value
        else:
            hi = value
    return (lo + hi) / 2


PARAMS = {"mass": 18.1, "coils": 29}
VARIANTS = [
    {"mass": 14.480000000000002, "coils": 29},
    {"mass": 19.910000000000004, "coils": 29},
    {"mass": 23.53, "coils": 29},
]
TOL = 1e-08
ANSWER = 0.6241379310344828
