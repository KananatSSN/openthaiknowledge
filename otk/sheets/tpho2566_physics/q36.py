"""Experiment 1a: ความไม่แน่นอนของความหนาต่อขด. Source readings or explicitly synthetic variants."""


def solve(span=16.0, uncertainty=0.5, coils=10):
    return uncertainty / coils


def check(span=16.0, uncertainty=0.5, coils=10):
    lo = (span - uncertainty) / coils
    hi = (span + uncertainty) / coils
    return (hi - lo) / 2


PARAMS = {"span": 16.0, "uncertainty": 0.5, "coils": 10}
VARIANTS = [
    {"span": 16.0, "uncertainty": 0.4, "coils": 10},
    {"span": 16.0, "uncertainty": 0.55, "coils": 10},
    {"span": 16.0, "uncertainty": 0.65, "coils": 10},
]
TOL = 1e-08
ANSWER = 0.05
