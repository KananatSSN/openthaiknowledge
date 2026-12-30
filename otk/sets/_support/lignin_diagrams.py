"""What the pipe-wall, leaf-water, early-embryo, growing-up and food-chain plates show.

Drawn by ``otk.pictures.lignin_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Water pipes under suction: (how the lignin lies, what happens).
WALLS = {"full": ("all over but for pits", "stands firm"), "rings": ("in rings", "stands firm and can still stretch"), "bare": ("none", "caves in"), "bubble": ("all over but for pits", "blocked by air")}
#: Leaves: (sky, pore, how the water leaves, grams lost in an hour).
LEAVES = {"gale": ("sun and wind", "open", "vapour", 9), "still": ("sun, damp still air", "open", "vapour", 3), "night": ("night", "shut", "vapour", 0.2), "drops": ("damp dawn", "shut", "drops", 0.5)}
STAGES = {"split": "cells divide without growing", "fold_in": "cells move inwards into layers", "tube": "a nerve tube forms along the back", "shape": "the body takes on a head and a tail"}
#: Growing up: (animal, how much the shape changes).
GROWTH = {"same": ("silverfish", "only the size changes"), "part": ("giant water bug", "wings grow bit by bit"), "full": ("bee", "a resting pupa between larva and adult"), "pond": ("frog", "gills and tail give way to lungs and legs")}
#: Food chains: (first link, kind).
CHAINS = {"litter": ("dead leaves", "detritus"), "grass": ("living grass", "grazing on land"), "water": ("living algae", "grazing in water"), "host": ("living animal", "parasite")}

LIGNIN_PANELS = balanced("four_pipe_walls_under_suction", tuple(WALLS))
LEAF_PANELS = balanced("leaves_losing_water", tuple(LEAVES))
STAGE_PANELS = balanced("early_embryo_stages", tuple(STAGES))
GROWTH_PANELS = balanced("small_to_grown_in_four_animals", tuple(GROWTH))
CHAIN_PANELS = balanced("four_food_chains_to_sort", tuple(CHAINS))
