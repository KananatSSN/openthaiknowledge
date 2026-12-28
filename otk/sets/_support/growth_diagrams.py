"""What the root-path, pressure-flow model, tissue-culture, plant-hormone and drought plates show.

Drawn by ``otk.pictures.growth_pictures``. A question reads its answer from the same spec
the picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

ROOT_PATHS = ("apoplast", "symplast", "casparian_strip", "xylem")
FLOW_MODEL = ("source_bulb", "sink_bulb", "top_tube", "return_tube")
#: Culture medium: (auxin, cytokinin), mg per litre.
CULTURES = {"callus": (2.0, 2.0), "roots": (2.0, 0.02), "shoots": (0.02, 2.0), "no_growth": (0.0, 0.0)}
HORMONE_TESTS = ("auxin", "gibberellin", "ethylene", "cytokinin")
#: Abscisic acid in a leaf on days 0 to 10; no water from day 2, watered again on day 7.
ABA_DAYS = (8, 8, 8, 22, 48, 74, 90, 94, 46, 18, 10)
DROUGHT_STAGES = {"watered": 1.0, "drying": 4.0, "driest": 7.0, "recovering": 8.4}

ROOT_PATH_PLATES = balanced("root_paths", ROOT_PATHS)
FLOW_MODEL_PLATES = balanced("flow_model", FLOW_MODEL)
CULTURE_PANELS = balanced("tissue_cultures", tuple(CULTURES))
HORMONE_TEST_PANELS = balanced("hormone_tests", HORMONE_TESTS)
DROUGHT_GRAPHS = balanced("drought_aba", tuple(DROUGHT_STAGES))
