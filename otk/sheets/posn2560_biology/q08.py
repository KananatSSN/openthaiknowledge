"""Q8: which stage of respiration do the products of fatty acid breakdown join?
Beta oxidation makes acetyl CoA, which enters the Krebs cycle: option ข.

The generator asks where the product of several nutrients joins a numbered map."""

JOINS = {"fatty acid": "acetyl_coa", "glycerol": "g3p", "alanine": "pyruvate",
         "serine": "pyruvate", "glutamate": "krebs", "aspartate": "krebs"}
# Carbons in the product, and whether it is a Krebs cycle acid, for the check.
PRODUCT = {"fatty acid": (2, False), "glycerol": (3, False), "alanine": (3, False),
           "serine": (3, False), "glutamate": (5, True), "aspartate": (4, True)}
AMINO_ACIDS = {"alanine", "serine", "glutamate", "aspartate"}


def solve(food="fatty acid", parts=("g3p", "pyruvate", "acetyl_coa", "krebs")):
    return parts.index(JOINS[food]) + 1


def check(food="fatty acid", parts=("g3p", "pyruvate", "acetyl_coa", "krebs")):
    """Go by size: 2 C is acetyl, a 3 C keto acid is pyruvate, a 3 C sugar is G3P."""
    carbons, cycle_acid = PRODUCT[food]
    if cycle_acid:
        where = "krebs"
    elif carbons == 2:
        where = "acetyl_coa"
    else:
        where = "pyruvate" if food in AMINO_ACIDS else "g3p"
    return [i + 1 for i, part in enumerate(parts) if part == where][0]


PARAMS = {"food": "fatty acid", "parts": ("g3p", "pyruvate", "acetyl_coa", "krebs")}
VARIANTS = [{"food": "glycerol", "parts": ("krebs", "g3p", "pyruvate", "acetyl_coa")},
            {"food": "alanine", "parts": ("acetyl_coa", "krebs", "g3p", "pyruvate")},
            {"food": "glutamate", "parts": ("krebs", "pyruvate", "acetyl_coa", "g3p")},
            {"food": "aspartate", "parts": ("g3p", "acetyl_coa", "krebs", "pyruvate")},
            {"food": "serine", "parts": ("pyruvate", "g3p", "krebs", "acetyl_coa")}]
ANSWER = solve(**PARAMS)
