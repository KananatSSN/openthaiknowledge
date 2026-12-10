"""Ore XS (X=200, S=32) for 38.0 g X through 95.0% then 80.0% yields: 58.0 g."""

S = 32


def solve(target_g=38.0, metal=200, roast_yield=0.95, reduce_yield=0.80):
    return target_g / metal / (roast_yield * reduce_yield) * (metal + S)


def check(target_g=38.0, metal=200, roast_yield=0.95, reduce_yield=0.80):
    # Run the process forward and bisect on the ore mass.
    def metal_out(ore):
        xo = ore / (metal + S) * roast_yield
        return xo * reduce_yield * metal

    lo, hi = 0.0, 1e6
    for _ in range(200):
        mid = (lo + hi) / 2
        if metal_out(mid) < target_g:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


PARAMS = {"target_g": 38.0, "metal": 200, "roast_yield": 0.95, "reduce_yield": 0.80}
VARIANTS = [
    {"target_g": 50.0, "metal": 200, "roast_yield": 0.90, "reduce_yield": 0.85},
    {"target_g": 38.0, "metal": 64, "roast_yield": 0.95, "reduce_yield": 0.80},
    {"target_g": 20.0, "metal": 112, "roast_yield": 0.80, "reduce_yield": 0.75},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
