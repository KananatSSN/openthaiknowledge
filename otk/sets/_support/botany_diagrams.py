"""What the embryo-sac stage, flower-to-fruit, pollen, meristem and side-root plates show.

Drawn by ``otk.pictures.botany_pictures``. A question reads its answer from the same spec
the picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Embryo sac: (nuclei inside it, cells inside it).
SAC_STAGES = {"one_megaspore": (1, 1), "four_nuclei": (4, 1), "eight_nuclei": (8, 1), "mature": (8, 7)}
#: Fruit: (flowers it came from, pistils in each flower, are the ovaries joined?).
FRUIT_ORIGINS = {"simple": (1, 1, False), "aggregate": (1, 12, True), "multiple": (30, 1, True), "bunch": (30, 1, False)}
POLLEN_STEPS = ("meiosis", "first_mitosis", "tube_growth", "second_mitosis")
MERISTEMS = ("shoot_tip", "intercalary", "vascular_cambium", "root_tip")
ROOT_LAYERS = ("epidermis", "cortex", "endodermis", "pericycle")

SAC_PANELS = balanced("sac_stages", tuple(SAC_STAGES))
ORIGIN_PANELS = balanced("fruit_origins", tuple(FRUIT_ORIGINS))
POLLEN_PLATES = balanced("pollen_steps", POLLEN_STEPS)
MERISTEM_PLATES = balanced("meristem_places", MERISTEMS)
SIDE_ROOT_PLATES = balanced("side_root", ROOT_LAYERS)
