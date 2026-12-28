"""What the fertilisation, cuckoo, gastrula, fruit-fly chromosome and sea-otter plates show.

Drawn by ``otk.pictures.brood_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

FERTILISINGS = ("seahorse", "open_water", "nest", "internal")
CUCKOO_TESTS = ("touch", "sight", "sound", "hunger")
GASTRULAS = ("urchin", "frog", "bird", "mammal")
#: Fruit-fly cell: (chromosomes that are not sex chromosomes, sex chromosomes).
FLY_CELLS = {"male": (6, "XY"), "female": (6, "XX"), "x_gamete": (3, "X"), "y_gamete": (3, "Y")}
#: Clam: (energy in its flesh, energy spent finding and opening it), kJ.
CLAMS = {"tiny": (12, 8), "medium": (50, 18), "large": (68, 50), "huge": (84, 92)}

FERTILISING_PANELS = balanced("fertilising_places", FERTILISINGS)
CUCKOO_PANELS = balanced("cuckoo_tests", CUCKOO_TESTS)
GASTRULA_PANELS = balanced("gastrula_kinds", GASTRULAS)
FLY_CELL_PANELS = balanced("fly_cells", tuple(FLY_CELLS))
CLAM_CHARTS = balanced("clam_energy", tuple(CLAMS))
