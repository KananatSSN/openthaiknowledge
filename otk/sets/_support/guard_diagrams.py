"""What the diving-seal, white-cell, graft, allergy and nerve-route plates show.

Drawn by ``otk.pictures.guard_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Heartbeats drawn on each strip of ten seconds.
DIVE = {"before": 10, "going_down": 5, "deep": 2, "back_up": 14}
WHITE_CELLS = ("neutrophil", "basophil", "eosinophil", "lymphocyte")
GRAFT = ("killer_t", "helper_t", "plasma", "macrophage")
ALLERGY = ("make_ige", "arm_mast", "bridge", "release")
#: Transmitters on the way: from the first cell, then at the organ.
NERVE_ROUTES = {"somatic": ("ACh",), "sympathetic": ("ACh", "NE"), "adrenal": ("ACh", "E"), "parasympathetic": ("ACh", "ACh")}

DIVE_PANELS = balanced("seal_dive", tuple(DIVE))
WHITE_CELL_PANELS = balanced("white_blood_cells", WHITE_CELLS)
GRAFT_PANELS = balanced("graft_attack", GRAFT)
ALLERGY_PLATES = balanced("allergy_steps", ALLERGY)
ROUTE_PANELS = balanced("nerve_routes", tuple(NERVE_ROUTES))
