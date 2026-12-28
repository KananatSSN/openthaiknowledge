"""Q38: 180 of 2,000 sheep are black (ww). In Hardy-Weinberg balance q = 0.3 and p = 0.7, so 980 are WW (ค)."""

from fractions import Fraction
from math import isqrt


def solve(black=180, total=2000, wanted="WW"):
    """``black`` over ``total`` must be the square of a fraction."""
    share = Fraction(black, total)
    q = Fraction(isqrt(share.numerator), isqrt(share.denominator))
    assert q * q == share
    p = 1 - q
    return int(total * {"WW": p * p, "Ww": 2 * p * q}[wanted])


def check(black=180, total=2000, wanted="WW"):
    """Try every number of WW sheep until the mix passes the balance test (Ww)^2 = 4 (WW)(ww)."""
    found = [pure for pure in range(total - black + 1) if (total - black - pure) ** 2 == 4 * pure * black]
    if len(found) != 1:
        return None
    return found[0] if wanted == "WW" else total - black - found[0]


PARAMS = {"black": 180, "total": 2000, "wanted": "WW"}
VARIANTS = [{"black": b, "total": t, "wanted": w} for b, t, w in ((180, 2000, "Ww"), (160, 1000, "WW"), (120, 3000, "Ww"))]
ANSWER = solve(**PARAMS)
