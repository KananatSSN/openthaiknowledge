"""What the blood-family, litter, dominance-rule, Darwin and gene-pool plates show.

Drawn by ``otk.pictures.burrow_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Families: (father's parents, mother's parents), (father, mother), children.
FAMILIES = {"hidden": (("A", "A", "A", "A"), ("A", "A"), ("A", "O")), "both_ab": (("A", "B", "A", "B"), ("AB", "AB"), ("A", "AB", "B")),
            "four_kinds": (("A", "O", "B", "O"), ("A", "B"), ("A", "B", "AB", "O")), "no_parent": (("O", "O", "A", "B"), ("O", "AB"), ("A", "B"))}
#: Litters of a full-coloured and a Himalayan rabbit.
LITTERS = {"all_full": ("full",) * 4, "himalayan": ("full", "full", "himalayan", "himalayan"), "chinchilla": ("full", "full", "chinchilla", "chinchilla"), "albino": ("full", "full", "himalayan", "albino")}
#: Rules: what the hybrid looks like.
RULES = {"complete": "like one parent", "blend": "between the parents", "patches": "both looks side by side", "series": "more than two alleles in a line"}
DARWIN = {"crowd": "more young than can live", "scarce": "food is limited", "vary": "members differ", "trained": "a change got in life is not passed on"}
#: Pools of 20 alleles: how many are A.
POOLS = {"half": 10, "most": 14, "nearly": 18, "fixed": 20}

FAMILY_PANELS = balanced("blood_family_trees", tuple(FAMILIES))
LITTER_PANELS = balanced("litter_colours", tuple(LITTERS))
RULE_PANELS = balanced("three_rules", tuple(RULES))
DARWIN_PANELS = balanced("darwin_points", tuple(DARWIN))
POOL_PANELS = balanced("pool_of_alleles", tuple(POOLS))
