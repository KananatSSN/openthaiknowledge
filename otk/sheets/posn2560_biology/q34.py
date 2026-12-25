"""Q34: what is right about plant hormones? Abscisic acid inhibits germination (ค).
Cytokinin promotes side buds, auxin promotes rooting, gibberellin promotes stretching.

The generator describes one effect and asks for the hormone."""

HORMONE = {"dormancy": "abscisic_acid", "dry_leaf": "abscisic_acid", "ripening": "ethylene",
           "leaf_fall": "ethylene", "side_buds": "cytokinin", "green_leaves": "cytokinin",
           "dwarf_plant": "gibberellin", "starch_grain": "gibberellin", "cuttings": "auxin",
           "apical_dominance": "auxin"}
# Main effects by hormone: +1 promotes, -1 inhibits.
EFFECTS = {"auxin": {"rooting": 1, "side buds": -1},
           "cytokinin": {"side buds": 1, "leaf ageing": -1},
           "gibberellin": {"stem length": 1, "amylase": 1},
           "ethylene": {"fruit ripening": 1, "leaf fall": 1},
           "abscisic_acid": {"germination": -1, "open pores": -1}}
SEEN = {"dormancy": ("germination", -1), "dry_leaf": ("open pores", -1),
        "ripening": ("fruit ripening", 1), "leaf_fall": ("leaf fall", 1),
        "side_buds": ("side buds", 1), "green_leaves": ("leaf ageing", -1),
        "dwarf_plant": ("stem length", 1), "starch_grain": ("amylase", 1),
        "cuttings": ("rooting", 1), "apical_dominance": ("side buds", -1)}


def solve(case="dormancy"):
    return HORMONE[case]


def check(case="dormancy"):
    process, sign = SEEN[case]
    found = [h for h, effects in EFFECTS.items() if effects.get(process) == sign]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": "dormancy"}
VARIANTS = [{"case": c} for c in HORMONE if c != "dormancy"]
ANSWER = solve(**PARAMS)
