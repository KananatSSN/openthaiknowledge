"""What the lipid, sugar-end, side-chain, water and enzyme-energy plates show.

Drawn by ``otk.pictures.compound_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

LIPIDS = ("straight_fat", "bent_oil", "phospholipid", "sterol")
#: Sugar: (rings drawn, ends that can open to an aldehyde).
SUGARS = {"glucose": (1, 1), "maltose": (2, 1), "sucrose": (2, 0), "starch": (14, 1)}
SIDE_CHAINS = ("glutamate", "tyrosine", "lysine", "cysteine")
WATER_PARTS = ("covalent", "hydrogen_bond", "oxygen", "hydrogen")
#: Energy levels, in the graph's own units.
LEVELS = {"substrate": 40, "product": 15, "peak": 92, "enzyme_peak": 62}
#: Each arrow runs from one level to another.
ENERGY_ARROWS = {"barrier": ("substrate", "peak"), "enzyme_barrier": ("substrate", "enzyme_peak"),
                 "saved": ("enzyme_peak", "peak"), "released": ("substrate", "product")}

LIPID_PANELS = balanced("lipid_kinds", LIPIDS)
SUGAR_PANELS = balanced("sugar_ends", tuple(SUGARS))
SIDE_CHAIN_PANELS = balanced("side_chains", SIDE_CHAINS)
WATER_PLATES = balanced("water_bonds", WATER_PARTS)
ENERGY_GRAPHS = balanced("energy_hill", tuple(ENERGY_ARROWS))
