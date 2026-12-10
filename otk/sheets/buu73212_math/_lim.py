"""Numeric evidence for infinite limits: ``blowup(f, a, side)`` evaluates f at a + side·h for h = 10⁻⁴, 10⁻⁶ and reports
"inf"/"-inf" when |f| grows by more than 10× with a fixed sign, else None; ``at_infinity(f, sign)`` does the same for
x = sign·10⁴, sign·10⁸."""


def _verdict(v1, v2):
    if abs(v2) > 10 * abs(v1) and (v1 > 0) == (v2 > 0):
        return "inf" if v2 > 0 else "-inf"
    return None


def blowup(f, a, side):
    return _verdict(f(a + side * 1e-4), f(a + side * 1e-6))


def at_infinity(f, sign):
    return _verdict(f(sign * 1e4), f(sign * 1e8))
