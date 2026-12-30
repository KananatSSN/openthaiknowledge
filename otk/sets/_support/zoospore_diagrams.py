"""What the one-celled life, protist home, fungus spore, body-slice and sea-animal plates show.

Drawn by ``otk.pictures.zoospore_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: One-celled life: (has a nucleus?, has a wall?, has folded green membranes?).
CELLS = {"yeast": (True, True, False), "bare": (False, False, False), "green": (False, True, True), "rod": (False, True, False)}
#: Protists: (name, where the picture finds it).
HOMES = {"pond": ("Chlorella", "free in pond water"), "inside": ("Plasmodium", "inside red blood cells"), "between": ("Trypanosoma", "between blood cells"), "gut": ("Giardia", "stuck to the gut wall")}
#: Fungi: (group, how the spores sit, can they swim?).
SPORES = {"swim": ("Chytridiomycota", "with a tail", True), "ball": ("Zygomycota", "many in a round case", False), "sack": ("Ascomycota", "eight in a sack", False), "club": ("Basidiomycota", "four on a club", False)}
#: Bodies cut across: what fills the space between the gut and the body wall.
SLICES = {"half": "space lined by muscle on the outer side only", "full": "space lined by muscle all round", "packed": "packed with cells, no space", "two": "jelly between two layers of cells"}
ANIMALS = {"jelly": "Cnidaria", "bristle": "Annelida", "smooth": "Nematoda", "spiny": "Echinodermata"}

CELL_PANELS = balanced("who_has_a_nucleus", tuple(CELLS))
HOME_PANELS = balanced("where_four_protists_live", tuple(HOMES))
SPORE_PANELS = balanced("spores_that_swim_or_drift", tuple(SPORES))
SLICE_PANELS = balanced("four_bodies_cut_across", tuple(SLICES))
ANIMAL_PANELS = balanced("four_animals_of_the_shore", tuple(ANIMALS))
