"""What the germ-layer, nitrogen, climate, bird-care and pea-cross plates show.

Drawn by ``otk.pictures.seedbed_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

ORIGINS = {"lens": "surface ectoderm", "glia": "neural ectoderm", "mast_cell": "mesoderm", "alveolus": "endoderm"}
#: Nitrogen steps: (taken in, given out).
NITROGEN = {"fixing": ("N2", "ammonia"), "nitrifying": ("ammonium", "nitrate"), "denitrifying": ("nitrate", "N2"), "rotting": ("dead matter", "ammonium")}
#: Climates: yearly mean temperature in degrees Celsius, yearly rain in centimetres.
CLIMATES = {"tundra": (-8, 25), "desert": (22, 12), "temperate_forest": (11, 130), "rainforest": (26, 310)}
#: Four kinds of answer to why both parents feed the chicks.
WHY = {"hormone": "how, now", "learning": "how, over a life", "survival": "why, by survival", "tree": "why, by descent"}
#: Mendel's steps: (order, plants worked on).
CROSS = {"cutting": (1, "P"), "dusting": (2, "P"), "selfing": (3, "F1"), "counting": (4, "F2")}

LAYER_PANELS = balanced("germ_origins", tuple(ORIGINS))
NITROGEN_PLATES = balanced("nodule_and_soil", tuple(NITROGEN))
CLIMATE_PLATES = balanced("climate_regions", tuple(CLIMATES))
WHY_PANELS = balanced("why_birds_care", tuple(WHY))
CROSS_PANELS = balanced("pea_cross_steps", tuple(CROSS))
