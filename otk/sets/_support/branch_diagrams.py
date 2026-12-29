"""What the vascular-plant, first-opening, body-section, waste-organ and plasmid plates show.

Drawn by ``otk.pictures.branch_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Vascular plants: (veins in a leaf, makes seeds, ovary round the seeds).
VASCULAR = {"clubmoss": ("one", False, False), "fern": ("many", False, False), "ginkgo": ("many", True, False), "bean": ("many", True, True)}
#: Early embryos: (stage, feature).
OPENINGS = {"spiral": ("eight cells", "twisted tiers"), "radial": ("eight cells", "stacked tiers"), "mouth_first": ("gut forming", "opening becomes the mouth"), "anus_first": ("gut forming", "opening becomes the anus")}
#: Bodies cut across: (cell layers, space between gut and body wall, notochord).
SECTIONS = {"hydra": (2, "none", False), "flatworm": (3, "none", False), "earthworm": (3, "coelom", False), "lamprey": (3, "coelom", True)}
#: Ways out for nitrogen waste: (animal, waste).
WASTE = {"flame_cell": ("planarian", "ammonia"), "tubules": ("bee", "uric acid"), "funnel": ("earthworm", "urea"), "gill": ("fish", "ammonia")}
#: Steps in making and finding a recombinant plasmid, in order.
STEPS = {"cut": 1, "join": 2, "enter": 3, "select": 4}

VASCULAR_PANELS = balanced("vascular_groups", tuple(VASCULAR))
OPENING_PANELS = balanced("first_openings", tuple(OPENINGS))
SECTION_PANELS = balanced("body_sections", tuple(SECTIONS))
WASTE_PANELS = balanced("waste_organs", tuple(WASTE))
STEP_PANELS = balanced("plasmid_steps", tuple(STEPS))
