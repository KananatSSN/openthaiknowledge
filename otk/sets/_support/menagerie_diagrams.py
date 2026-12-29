"""What the plant-line, animal-group, egg-place and nitrogen-waste plates show.

Drawn by ``otk.pictures.menagerie_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

PLANTS = {"fern": "spore cases under a divided leaf", "horsetail": "jointed stem with a spore cone", "cycad": "one big cone on each plant", "fruit_tree": "seeds inside a fruit"}
GROUPS = {"mollusc": "soft foot under a mantle and shell", "roundworm": "smooth body with no rings", "cnidarian": "stinging tentacles around one opening", "echinoderm": "spines and tube feet"}
#: Animals: (body cover, where the eggs lie).
LAYERS = {"platypus": ("hair", "burrow"), "bird": ("feathers", "nest"), "turtle": ("scales", "sand"), "frog": ("moist skin", "water")}
#: Animals: (nitrogen waste, drops of water lost with the same nitrogen).
WASTES = {"fish": ("ammonia", 10), "frog": ("urea", 4), "desert_rat": ("urea", 1), "bird": ("uric acid", 0)}

PLANT_PANELS = balanced("four_plant_lines", tuple(PLANTS))
GROUP_PANELS = balanced("phylum_marks", tuple(GROUPS))
LAYER_PANELS = balanced("who_lays_where", tuple(LAYERS))
WASTE_PANELS = balanced("waste_and_water", tuple(WASTES))
