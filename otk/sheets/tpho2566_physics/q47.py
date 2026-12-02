"""Experiment 3b: แฟกเตอร์มวลยังผลจากการสั่นแนวดิ่ง. Source readings or explicitly synthetic variants."""

from math import pi


def solve(
    mass_per_coil=0.62414,
    stiffness_per_coil=13.1,
    active=28,
    folded=0,
    times=(7.71, 7.8),
    cycles=10,
):
    return (
        stiffness_per_coil / active * (sum(times) / len(times) / cycles) ** 2 / (4 * pi * pi)
        - folded * mass_per_coil * 1e-3
    ) / (active * mass_per_coil * 1e-3)


def check(
    mass_per_coil=0.62414,
    stiffness_per_coil=13.1,
    active=28,
    folded=0,
    times=(7.71, 7.8),
    cycles=10,
):
    period = sum(times) / len(times) / cycles
    spring_mass = active * mass_per_coil * 1e-3
    load = folded * mass_per_coil * 1e-3
    stiffness = stiffness_per_coil / active
    lo, hi = 0.0, 2.0
    for _ in range(100):
        beta = (lo + hi) / 2
        if 2 * pi * ((load + beta * spring_mass) / stiffness) ** 0.5 < period:
            lo = beta
        else:
            hi = beta
    return (lo + hi) / 2


PARAMS = {
    "mass_per_coil": 0.62414,
    "stiffness_per_coil": 13.1,
    "active": 28,
    "folded": 0,
    "times": (7.71, 7.8),
    "cycles": 10,
}
VARIANTS = [
    {
        "mass_per_coil": 0.62414,
        "stiffness_per_coil": 13.1,
        "active": 28,
        "folded": 0,
        "times": (6.168, 6.24),
        "cycles": 10,
    },
    {
        "mass_per_coil": 0.62414,
        "stiffness_per_coil": 13.1,
        "active": 28,
        "folded": 0,
        "times": (8.481, 8.58),
        "cycles": 10,
    },
    {
        "mass_per_coil": 0.62414,
        "stiffness_per_coil": 13.1,
        "active": 28,
        "folded": 0,
        "times": (10.023, 10.14),
        "cycles": 10,
    },
]
TOL = 1e-08
ANSWER = 0.4078280416729193
