"""ข้อ 27 — อนุกรมเรขาคณิตใดลู่เข้า: Σ ρⁿ converges iff |ρ| < 1. ρ = 1/ln 2 ≈ 1.44, log₂ 3 ≈ 1.58, e/π ≈ 0.87,
tan 46° ≈ 1.04, cot 44° ≈ 1.04: only option 3. The answer is the tuple of convergent options.
``check`` compares partial sums of 3000 and 6000 terms.
"""

import math

RATIOS = {1: lambda: 1 / math.log(2), 2: lambda: math.log2(3), 3: lambda: math.e / math.pi,
          4: lambda: math.tan(math.radians(46)), 5: lambda: 1 / math.tan(math.radians(44)),
          6: lambda: math.log(2), 7: lambda: math.tan(math.radians(44))}
PARAMS = {"options": (1, 2, 3, 4, 5)}
ANSWER = (3,)
VARIANTS = [{"options": (1, 6, 7)}, {"options": (4, 5)}, {"options": (2, 3, 6)}]


def solve(options=(1, 2, 3, 4, 5)):
    return tuple(o for o in options if abs(RATIOS[o]()) < 1)


def check(options=(1, 2, 3, 4, 5)):
    out = []
    for o in options:
        rho = RATIOS[o]()
        partial = [0.0]
        term = 1.0
        for _ in range(6000):
            term *= rho
            partial.append(partial[-1] + term)
            if abs(partial[-1]) > 1e300:
                break
        if len(partial) > 6000 and abs(partial[6000] - partial[3000]) < 1e-9:
            out.append(o)
    return tuple(out)
