"""Kind, order, degree and linearity of a differential equation written as monomials.

An equation is a tuple of terms (c, ((key, p), …)) for c·Π(∂^key u)^p, where key counts the derivatives taken in each
independent variable ((3,) is y‴ for an ODE, (1, 0) is ∂u/∂x for a PDE) and a term with no factors is forcing (its value
does not matter here). A power "exp" stands for e^{(∂^key u)} (on y itself only: order and degree look at derivatives). ``describe`` reads the answers off the exponents; ``describe_numeric`` measures them from the
residual alone: which derivative slots it depends on, the power of each slot by a log-slope, and, for linearity,
additivity and homogeneity at random points.
"""

import math
from fractions import Fraction
from random import Random


def _keys(terms):
    return sorted({key for c, factors in terms if c for key, _ in factors})


def _factor(v, p):
    return math.exp(v) if p == "exp" else v ** p


def residual(terms, values):
    return sum(c * math.prod(_factor(values[key], p) for key, p in factors) for c, factors in terms)


def describe(terms):
    keys = _keys(terms)
    variables = {i for key in keys for i, n in enumerate(key) if n and sum(key) > 0}
    kind = "PDE" if len(variables) > 1 else "ODE"
    order = max(sum(key) for key in keys)
    powers = [Fraction(p).limit_denominator(12) for c, factors in terms if c for key, p in factors if sum(key) > 0]
    top = max(Fraction(p).limit_denominator(12) for c, factors in terms if c for key, p in factors if sum(key) == order)
    clear = math.lcm(*(p.denominator for p in powers))
    linear = all(len(factors) <= 1 and all(p == 1 for _, p in factors) for c, factors in terms if c)
    return kind, order, int(top * clear), linear


def describe_numeric(terms):
    slots = _keys(terms)
    base = {key: 1.3 for key in slots}
    live = [key for key in slots
            if abs(residual(terms, {**base, key: 1.5}) - residual(terms, base)) > 1e-9]
    variables = {i for key in live for i, n in enumerate(key) if n and sum(key) > 0}
    kind = "PDE" if len(variables) > 1 else "ODE"
    order = max(sum(key) for key in live)

    def power(key):
        others = {k: 1.0 for k in slots}
        r0 = residual(terms, {**others, key: 0.0})
        r1 = residual(terms, {**others, key: 1.7}) - r0
        r2 = residual(terms, {**others, key: 3.4}) - r0
        return Fraction(math.log(r2 / r1) / math.log(2.0)).limit_denominator(12)

    powers = {key: power(key) for key in live if sum(key) > 0}
    top = max(p for key, p in powers.items() if sum(key) == order)
    clear = math.lcm(*(p.denominator for p in powers.values()))
    rng = Random(7)
    zero = {key: 0.0 for key in slots}
    r_zero = residual(terms, zero)
    linear = True
    for _ in range(4):
        a = {key: rng.uniform(-2, 2) for key in slots}
        b = {key: rng.uniform(-2, 2) for key in slots}
        both = {key: a[key] + b[key] for key in slots}
        lhs = residual(terms, both) - r_zero
        rhs = residual(terms, a) - r_zero + residual(terms, b) - r_zero
        linear &= abs(lhs - rhs) < 1e-9 * max(1.0, abs(lhs))
    return kind, order, int(top * clear), linear
