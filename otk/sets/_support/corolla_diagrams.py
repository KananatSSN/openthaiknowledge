"""What the floral-diagram, trunk, embryo-sac, ovary and nerve-cord plates show.

Drawn by ``otk.pictures.corolla_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Flowers: (sepals, petals, stamens, carpels).
FLOWERS = {"lily": (3, 3, 6, 3), "bare": (0, 5, 5, 1), "five": (5, 5, 5, 1), "male": (5, 5, 6, 0)}
TRUNK = {"heartwood": "dark, no longer carries water", "sapwood": "pale, carries water", "cambium": "dividing layer", "bark": "all outside the dividing layer"}
SAC = {"egg": "joins one sperm to make the embryo", "synergid": "guides the pollen tube", "central": "two nuclei, makes the endosperm", "antipodal": "three cells far from the opening"}
FATES = {"wall": "fruit wall", "integument": "seed coat", "egg": "embryo", "central": "endosperm"}
CORDS = {"crab": "cord along the belly", "fish": "cord along the back", "star": "ring with a cord in each arm", "squirt": "one ganglion, no long cord"}

FLOWER_PLAN_PANELS = balanced("floral_diagrams", tuple(FLOWERS))
TRUNK_PLATES = balanced("trunk_slice", tuple(TRUNK))
SAC_PLATES = balanced("embryo_sac_cells", tuple(SAC))
FATE_PLATES = balanced("ovary_fates", tuple(FATES))
CORD_PANELS = balanced("cord_places", tuple(CORDS))
