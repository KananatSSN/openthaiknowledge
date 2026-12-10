"""Linear and semilinear PDEs (items 25–34). Each equation is given twice: as terms (coefficient depends on u?, factors) for
``classify``, and as a residual function of a jet (the independent variables and the values of u and its derivatives, keyed
like "uxt") for ``classify_numeric``.

Linear: every term has at most one factor (u or a derivative) and a coefficient free of u. Semilinear: every term holding a
highest-order derivative has that derivative as its only factor and a coefficient free of u.

``classify_numeric`` tests the residual: linear iff it is affine in all u-slots jointly (R(a) + R(b) = R(c) + R(a + b − c));
semilinear iff it is affine in the top-order slots with slopes that do not change when the lower slots change.
"""

import math
from random import Random

SLOTS = ("u", "ux", "uy", "ut", "uxx", "uyy", "utt", "uxy", "uxt", "uxxy")
EQS = {
    "25": ([(False, ("uxy",)), (False, ("u", "ux"))], lambda j: j["x"] * j["y"] * j["uxy"] - j["u"] * j["ux"]),
    "26": ([(False, ("ut",)), (False, ("uxx",)), (False, ("u",)), (False, ())],
           lambda j: j["x"] ** 2 * j["ut"] - j["uxx"] - j["u"] - 5),
    "27": ([(False, ("uxx",)), (False, ("uy",)), (False, ())], lambda j: j["uxx"] + j["uy"] - 2 * math.cos(j["x"])),
    "28": ([(True, ("utt",)), (False, ("uxx",)), (False, ("u",))], lambda j: math.cos(j["u"]) * j["utt"] + j["uxx"] - j["u"]),
    "29": ([(False, ("uxx",)), (False, ("uyy",)), (False, ("u",))],
           lambda j: j["uxx"] + j["uyy"] + math.log(j["y"] / j["x"]) * j["u"]),
    "30": ([(False, ("u", "uxx")), (False, ("uxt",)), (True, ())], lambda j: j["u"] * j["uxx"] + j["uxt"] - math.cos(j["u"])),
    "31": ([(False, ("uxxy",)), (True, ("uyy",)), (False, ())], lambda j: j["uxxy"] - math.log(j["u"]) * j["uyy"] - 4),
    "32": ([(False, ("utt",)), (False, ("uxt",)), (False, ("u", "u"))], lambda j: j["t"] * j["utt"] - j["uxt"] + j["u"] ** 2),
    "33": ([(False, ("u", "u", "ux")), (False, ("uy",)), (True, ())], lambda j: j["u"] ** 2 * j["ux"] + j["uy"] - math.exp(j["u"])),
    "34": ([(False, ("uxx",)), (False, ("uyy",)), (True, ("u",))],
           lambda j: j["x"] ** 2 * j["uxx"] + j["y"] ** 2 * j["uyy"] - math.sin(j["u"]) * j["u"]),
}


def _order(name):
    return len(name) - 1


def classify(eq):
    terms, _ = EQS[eq]
    linear = all(not dep and len(f) <= 1 for dep, f in terms)
    top = max(_order(n) for _, f in terms for n in f)
    semi = all(not dep and len(f) == 1 for dep, f in terms if any(_order(n) == top for n in f))
    return ("linear" if linear else "nonlinear", "semilinear" if semi else "not semilinear")


def classify_numeric(eq):
    _, res = EQS[eq]
    rng = Random(11)

    def jet(**over):
        j = {v: rng.uniform(0.6, 1.8) for v in ("x", "y", "t", "z")}
        j.update({s: rng.uniform(1.0, 2.0) for s in SLOTS})
        j.update(over)
        return j

    base = jet()
    live = [s for s in SLOTS if abs(res({**base, s: base[s] + 0.37}) - res(base)) > 1e-12]
    top = max(_order(s) for s in live)
    high = [s for s in live if _order(s) == top]

    def affine(slots, trials=6):
        for _ in range(trials):
            j = jet()
            a = {s: rng.uniform(1.0, 2.0) for s in slots}
            b = {s: rng.uniform(1.0, 2.0) for s in slots}
            c = {s: rng.uniform(0.8, 1.2) for s in slots}
            d = {s: a[s] + b[s] - c[s] for s in slots}
            if abs(res({**j, **a}) + res({**j, **b}) - res({**j, **c}) - res({**j, **d})) > 1e-9:
                return False
        return True

    linear = affine(live)
    semi = affine(high)
    if semi:
        j = jet()
        p = {s: rng.uniform(1.0, 2.0) for s in high}
        q = {s: rng.uniform(1.0, 2.0) for s in high}
        for _ in range(6):
            low = {s: rng.uniform(1.0, 2.0) for s in live if s not in high}
            other = {s: rng.uniform(1.0, 2.0) for s in live if s not in high}
            gap1 = res({**j, **low, **p}) - res({**j, **low, **q})
            gap2 = res({**j, **other, **p}) - res({**j, **other, **q})
            if abs(gap1 - gap2) > 1e-9:
                semi = False
    return ("linear" if linear else "nonlinear", "semilinear" if semi else "not semilinear")
