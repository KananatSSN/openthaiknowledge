"""Q56: what holds for every lycophyte? Leaves with a single vein (A) and sporangia borne
on leaves (C). Not one kind of spore (B): Selaginella and Isoetes have two.

Paper problem: every option with C also has D, spores at the branch tips, which fails for
Isoetes and some clubmosses. ข (A, C, D) is recorded, as the only option without B. The
generator asks for one of four plants from a description instead. A single vein alone would
not do there: the scale leaves of horsetails have one too."""

PLANT = {"sporangia on leaves": "lycophyte", "no vessels": "moss", "jointed stem": "horsetail",
         "sori under leaves": "fern"}
# plant: (has vascular tissue?, leaf, stem jointed?, sporangia)
FACTS = {"moss": (False, "one vein-like rib", False, "capsule on a stalk"),
         "lycophyte": (True, "one vein", False, "cone of leaves"),
         "horsetail": (True, "one vein", True, "cone of stalks"),
         "fern": (True, "branching veins", False, "under the leaf")}


def solve(case="sporangia on leaves", parts=("moss", "lycophyte", "horsetail", "fern")):
    return "ABCD"[parts.index(PLANT[case])]


def check(case="sporangia on leaves", parts=("moss", "lycophyte", "horsetail", "fern")):
    wanted = {"sporangia on leaves": lambda f: f[1] == "one vein" and f[3] == "cone of leaves",
              "no vessels": lambda f: not f[0],
              "jointed stem": lambda f: f[2], "sori under leaves": lambda f: f[3] == "under the leaf"}[case]
    found = [letter for letter, part in zip("ABCD", parts) if wanted(FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "sporangia on leaves", "parts": ("moss", "lycophyte", "horsetail", "fern")}
VARIANTS = [{"case": c, "parts": ("fern", "horsetail", "lycophyte", "moss")}
            for c in PLANT if c != "sporangia on leaves"]
ANSWER = solve(**PARAMS)
