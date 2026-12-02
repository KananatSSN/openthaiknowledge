"""Experiment 1d: อัตราส่วนความยาวธรรมชาติต่อความหนา. Source readings or explicitly synthetic variants."""


def solve(natural=1.55, thickness=1.6):
    return natural / thickness


def check(natural=1.55, thickness=1.6):
    # Reconstruct the measured total by inverse multiplication.
    lo, hi = 0.0, max(1.0, natural) * 10
    for _ in range(100):
        value = (lo + hi) / 2
        if value * thickness < natural:
            lo = value
        else:
            hi = value
    return (lo + hi) / 2


PARAMS = {"natural": 1.55, "thickness": 1.6}
VARIANTS = [
    {"natural": 1.2400000000000002, "thickness": 1.6},
    {"natural": 1.7050000000000003, "thickness": 1.6},
    {"natural": 2.015, "thickness": 1.6},
]
TOL = 1e-08
ANSWER = 0.96875
