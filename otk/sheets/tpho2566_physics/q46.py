"""Experiment 3a: ออกแบบอัตราส่วนมวลด้วยจำนวนขด. Source readings or explicitly synthetic variants."""


def solve(total=28, active=19):
    return (total - active) / active


def check(total=28, active=19):
    mass_per_coil = 0.00062414
    hanging = sum(mass_per_coil for _ in range(total - active))
    active_mass = sum(mass_per_coil for _ in range(active))
    return hanging / active_mass


PARAMS = {"total": 28, "active": 19}
VARIANTS = [{"total": 22, "active": 19}, {"total": 31, "active": 19}, {"total": 36, "active": 19}]
TOL = 1e-08
ANSWER = 0.47368421052631576
