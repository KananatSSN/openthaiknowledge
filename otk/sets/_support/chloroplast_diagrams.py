"""What the carrier-over-time, C3 and C4 leaf, thylakoid, mutant and Calvin-cycle plates show.

Drawn by ``otk.pictures.chloroplast_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: NADPH in a suspension of chloroplasts, per cent, at minutes 0 to 8. The light goes on at minute 1.
NADPH_CURVES = {"light_no_co2": (6, 6, 52, 80, 91, 95, 96, 96, 96), "light_with_co2": (6, 6, 34, 50, 55, 56, 56, 56, 56),
                "always_dark": (6, 6, 6, 6, 6, 6, 6, 6, 6), "dark_again": (6, 6, 34, 50, 55, 28, 14, 10, 9)}
LEAF_PLACES = ("c4_mesophyll", "c4_sheath", "c3_mesophyll", "epidermis")
MEMBRANE_PARTS = ("photosystem_2", "cytochrome", "photosystem_1", "atp_synthase")
#: Chloroplasts in the light: (ATP made, NADPH made), per cent of the healthy ones.
MUTANTS = {"healthy": (100, 100), "no_reductase": (45, 0), "no_atp_synthase": (0, 35), "kept_dark": (0, 0)}
CALVIN_STEPS = ("fixation", "reduction", "sugar_out", "regeneration")

NADPH_GRAPHS = balanced("nadph_curves", tuple(NADPH_CURVES))
LEAF_PLATES = balanced("c3_and_c4_leaf", LEAF_PLACES)
MEMBRANE_PLATES = balanced("thylakoid_membrane", MEMBRANE_PARTS)
MUTANT_PANELS = balanced("chloroplast_mutants", tuple(MUTANTS))
CALVIN_PLATES = balanced("calvin_steps", CALVIN_STEPS)
