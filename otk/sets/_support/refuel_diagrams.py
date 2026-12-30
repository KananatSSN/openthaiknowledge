"""What the fuel, carbon-step, no-oxygen, building-block and drink plates show.

Drawn by ``otk.pictures.refuel_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Fuels and where each joins the road of respiration.
FUELS = {"sugar": "enters at the very start", "glycerol": "enters half way down glycolysis", "fat": "cut into two-carbon pieces that become acetyl CoA", "amino": "loses its nitrogen before it enters"}
#: Reactions: (carbons, helper used, helper made, phosphates on the sugar before and after).
STEPS = {"handover": (3, "ADP", "ATP", 2, 1), "acid": (4, "NAD+", "NADH", 0, 0), "charge": (6, "ATP", "ADP", 1, 2), "shift": (3, "", "", 1, 1)}
#: Steps in a cell with no oxygen: (place, still running?, what it does with ATP, does it make NADH?).
ROAD = {"prime": ("cytosol", True, "spends", False), "oxidise": ("cytosol", True, "none", True), "pay": ("cytosol", True, "makes", False), "enter": ("mitochondrion", False, "none", True)}
#: Big molecules: the piece each is made of, and whether it is one long chain of such pieces.
BLOCKS = {"amylose": ("glucose", True), "globin": ("amino acid", True), "rna": ("nucleotide", True), "fat": ("fatty acid and glycerol", False)}
#: What floats in each glass: (kind, pieces in a molecule).
DRINKS = {"soy": ("amino acid", 24), "peptone": ("amino acid", 4), "single": ("amino acid", 1), "milk": ("sugar", 2)}

FUEL_PLATES = balanced("four_fuels_one_road", tuple(FUELS))
STEP_PANELS = balanced("four_carbon_reactions", tuple(STEPS))
ROAD_PLATES = balanced("steps_without_oxygen", tuple(ROAD))
BLOCK_PANELS = balanced("what_each_is_built_from", tuple(BLOCKS))
DRINK_PANELS = balanced("four_drinks_close_up", tuple(DRINKS))
