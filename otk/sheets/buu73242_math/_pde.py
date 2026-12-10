"""PDEs of ข้อ 13 (digest 17–18) given twice: as terms (coefficient depends on u?, factors) and as a residual of a jet (independent
variables x, y, t and the values of u and its derivatives, keyed like "uxt").

From the terms: the order; linear (every term at most one factor, coefficient free of u); quasilinear (every term holding a
top-order derivative holds exactly one, to the first power); semilinear (quasilinear, and those terms have no other factor and
a coefficient free of u). Linear equations count as semilinear.

The ``_numeric`` forms test the residual: the order from the slots it depends on; linear iff affine in all u-slots jointly;
quasilinear iff affine in the top-order slots for fixed lower slots; semilinear iff, in addition, the top-order slopes do not
change with the lower slots.
"""

import math
from random import Random

SLOTS = ("u", "ux", "uy", "ut", "uxx", "uyy", "utt", "uxy", "uxt", "uxxy", "uxtt", "uxxxy")
EQS = {
    "17a": ([(False, ("uxxxy",) * 5), (False, ("uyy",)), (False, ())], lambda j: j["uxxxy"] ** 5 + j["uyy"] - math.exp(j["x"])),
    "17b": ([(False, ("uxx",)), (False, ("ux",)), (False, ("ut",)), (False, ("u", "u"))],
            lambda j: j["uxx"] + j["ux"] - 5 * j["ut"] - j["u"] ** 2),
    "17c": ([(False, ("uxtt",)), (False, ("uxx",)), (False, ("uxt",)), (True, ())],
            lambda j: j["uxtt"] - 2 * j["uxx"] + j["uxt"] - math.cos(j["u"])),
    "18a": ([(False, ("uxxy",)), (False, ("uy",)), (False, ("u",))], lambda j: j["t"] * j["uxxy"] - j["x"] ** 2 * j["uy"] - j["t"] ** 5 * j["u"]),
    "18b": ([(False, ("uxx",)), (False, ("ux",)), (False, ("u", "uxt")), (False, ())],
            lambda j: j["x"] * j["uxx"] + j["ux"] + j["u"] * j["uxt"] - math.sin(j["t"])),
    "18c": ([(False, ("utt",)), (False, ("u", "uxx")), (False, ("uxt",))], lambda j: j["utt"] + j["u"] * j["uxx"] + j["uxt"]),
}


def _order(name):
    return len(name) - 1


def describe(eq):
    terms, _ = EQS[eq]
    top = max(_order(n) for _, f in terms for n in f)
    linear = all(not dep and len(f) <= 1 for dep, f in terms)
    tops = [(dep, f) for dep, f in terms if any(_order(n) == top for n in f)]
    quasi = all(sum(1 for n in f if _order(n) == top) == 1 for _, f in tops)
    semi = quasi and all(not dep and len(f) == 1 for dep, f in tops)
    kind = "semilinear" if semi else ("quasilinear" if quasi else "fully nonlinear")
    return (top, linear, kind)


def describe_numeric(eq):
    _, res = EQS[eq]
    rng = Random(5)

    def jet():
        j = {v: rng.uniform(0.6, 1.8) for v in ("x", "y", "t")}
        j.update({s: rng.uniform(1.0, 2.0) for s in SLOTS})
        return j

    base = jet()
    live = [s for s in SLOTS if abs(res({**base, s: base[s] + 0.37}) - res(base)) > 1e-12]
    top = max(_order(s) for s in live)
    high = [s for s in live if _order(s) == top]

    def affine(slots, j):
        a = {s: rng.uniform(1.0, 2.0) for s in slots}
        b = {s: rng.uniform(1.0, 2.0) for s in slots}
        c = {s: rng.uniform(0.8, 1.2) for s in slots}
        d = {s: a[s] + b[s] - c[s] for s in slots}
        return abs(res({**j, **a}) + res({**j, **b}) - res({**j, **c}) - res({**j, **d})) < 1e-9

    linear = all(affine(live, jet()) for _ in range(6))
    quasi = all(affine(high, jet()) for _ in range(6))
    semi = quasi
    if quasi:
        j = jet()
        p = {s: rng.uniform(1.0, 2.0) for s in high}
        q = {s: rng.uniform(1.0, 2.0) for s in high}
        for _ in range(6):
            lo1 = {s: rng.uniform(1.0, 2.0) for s in live if s not in high}
            lo2 = {s: rng.uniform(1.0, 2.0) for s in live if s not in high}
            if abs((res({**j, **lo1, **p}) - res({**j, **lo1, **q})) - (res({**j, **lo2, **p}) - res({**j, **lo2, **q}))) > 1e-9:
                semi = False
    kind = "semilinear" if semi else ("quasilinear" if quasi else "fully nonlinear")
    return (top, linear, kind)
