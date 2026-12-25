"""Q18: a disorder seen mostly in males, that affected sons get from the mother and
affected daughters need an affected father for, is X-linked recessive (ง).

The generator shows pooled families of an affected father and of an affected
mother (the other parent carries no allele for it) and asks for the pattern.
Shares are (father's sons, father's daughters, mother's sons, mother's daughters)."""

from fractions import Fraction

HALF = Fraction(1, 2)


def solve(shares=(0, 0, 1, 0)):
    father_sons, father_daughters, mother_sons, mother_daughters = shares
    if father_sons != father_daughters:
        return "XD"                 # his X goes to daughters only, and shows there
    if mother_sons != mother_daughters:
        return "XR"                 # her sons have no second X to hide it
    return "AD" if father_sons else "AR"


def _share(mode, father, mother, sex):
    """Affected share among one sex; ``D`` marks the disorder's allele."""
    linked = mode[0] == "X"
    sperm = [father[0] if sex == "daughter" else "Y"] if linked else list(father)
    kids = [a + b for a in mother for b in sperm]
    ill = 0
    for kid in kids:
        copies, slots = kid.count("D"), len(kid.replace("Y", ""))
        ill += copies > 0 if mode[1] == "D" else copies == slots
    return Fraction(ill, len(kids))


def check(shares=(0, 0, 1, 0)):
    """Try every pattern and every genotype an affected parent can have."""
    fits = set()
    for mode in ("AD", "AR", "XD", "XR"):
        linked = mode[0] == "X"
        ill = ("DD", "Dn") if mode[1] == "D" else ("DD",)
        for mother in ill:
            for father in (("D",) if linked else ill):
                got = (*(_share(mode, father, "nn", s) for s in ("son", "daughter")),
                       *(_share(mode, "n" if linked else "nn", mother, s)
                         for s in ("son", "daughter")))
                if got == tuple(shares):
                    fits.add(mode)
    return fits.pop() if len(fits) == 1 else None


PARAMS = {"shares": (0, 0, 1, 0)}
VARIANTS = [{"shares": (1, 1, 1, 1)}, {"shares": (HALF, HALF, HALF, HALF)},
            {"shares": (0, 0, 0, 0)}, {"shares": (0, 1, 1, 1)}, {"shares": (0, 1, HALF, HALF)}]
ANSWER = solve(**PARAMS)
