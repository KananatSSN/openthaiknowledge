"""Experiment 1d: ความไม่แน่นอนอันดับหนึ่งของอัตราส่วน. Source readings or explicitly synthetic variants."""


def solve(natural=1.55, natural_error=0.15, thickness=1.6, thickness_error=0.05):
    return natural_error / thickness + natural * thickness_error / thickness**2


def check(natural=1.55, natural_error=0.15, thickness=1.6, thickness_error=0.05):
    # Independent numerical partial derivatives with worst-case sum.
    h = 1e-5
    d1 = (((natural + h) / thickness) - ((natural - h) / thickness)) / (2 * h)
    d2 = (natural / (thickness + h) - natural / (thickness - h)) / (2 * h)
    return abs(d1) * natural_error + abs(d2) * thickness_error


PARAMS = {"natural": 1.55, "natural_error": 0.15, "thickness": 1.6, "thickness_error": 0.05}
VARIANTS = [
    {
        "natural": 1.2400000000000002,
        "natural_error": 0.15,
        "thickness": 1.6,
        "thickness_error": 0.05,
    },
    {
        "natural": 1.7050000000000003,
        "natural_error": 0.15,
        "thickness": 1.6,
        "thickness_error": 0.05,
    },
    {"natural": 2.015, "natural_error": 0.15, "thickness": 1.6, "thickness_error": 0.05},
]
TOL = 1e-08
ANSWER = 0.12402343749999999
