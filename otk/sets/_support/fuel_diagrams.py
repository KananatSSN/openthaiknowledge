"""What the stomata, leaf-section, chloroplast, gut and digestive-gland plates show.

Drawn by ``otk.pictures.fuel_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Leaf surfaces: (stomata in view, open).
SURFACES = {"many_open": (12, True), "many_shut": (12, False), "few_open": (5, True), "few_shut": (5, False)}
LEAVES = ("sun", "shade", "c4", "floating")
CHLOROPLAST = ("water_split", "synthase", "reductase", "rubisco")
GUTS = ("human", "rabbit", "chicken", "cow")
GLANDS = ("liver", "gall_bladder", "pancreas", "villi")

SURFACE_PANELS = balanced("stomata_states", tuple(SURFACES))
LEAF_PANELS = balanced("leaf_kinds", LEAVES)
CHLOROPLAST_PLATES = balanced("light_and_calvin", CHLOROPLAST)
GUT_PANELS = balanced("gut_plans", GUTS)
GLAND_PLATES = balanced("bile_and_juice", GLANDS)
