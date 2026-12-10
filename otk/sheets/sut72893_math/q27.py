"""ข้อ 27 — อนุกรมเรขาคณิตใดลู่ออก: ρ = ln 2, e/π, tan(π/4) = 1, sin 2 ≈ 0.91, cos(π/3) = 1/2. Only |ρ| ≥ 1
diverges: option 3. The answer is the tuple of divergent options. ``check`` measures the spread of the partial sums
from 3000 to 6000 terms (tan(π/4) evaluates to 1 − 1.1·10⁻¹⁶, so ``solve`` rounds ρ to 12 places).
"""

import math

RATIOS = {1: lambda: math.log(2), 2: lambda: math.e / math.pi, 3: lambda: math.tan(math.pi / 4), 4: lambda: math.sin(2),
          5: lambda: math.cos(math.pi / 3), 6: lambda: math.log2(3), 7: lambda: -1.0}
PARAMS = {"options": (1, 2, 3, 4, 5)}
ANSWER = (3,)
VARIANTS = [{"options": (1, 6, 7)}, {"options": (2, 4)}, {"options": (3, 5, 6)}]


def solve(options=(1, 2, 3, 4, 5)):
    return tuple(o for o in options if abs(round(RATIOS[o](), 12)) >= 1)


def check(options=(1, 2, 3, 4, 5)):
    out = []
    for o in options:
        rho = RATIOS[o]()
        partial, term = [0.0], 1.0
        for _ in range(6000):
            term *= rho
            partial.append(partial[-1] + term)
            if abs(partial[-1]) > 1e300:
                break
        tail = partial[3000:]
        if not (len(partial) > 6000 and max(tail) - min(tail) < 1e-9):
            out.append(o)
    return tuple(out)
