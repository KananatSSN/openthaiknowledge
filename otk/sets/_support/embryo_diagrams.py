"""What the early-embryo, chick-egg, germ-layer and placenta plates show.

Drawn by ``otk.pictures.embryo_pictures``. A question reads its answer from the same
spec the picture is drawn from.
"""

from __future__ import annotations

from .process_diagrams import marked

BLASTULAS = ("urchin", "frog", "bird", "mouse")
EGG_MEMBRANES = ("amnion", "yolk_sac", "allantois", "chorion")
LAYER_PARTS = ("neural_tube", "notochord", "kidney_tissue", "gut")
PLACENTA_PARTS = ("umbilical_vein", "umbilical_artery", "maternal_pool", "villus_wall")
STAGES = ("zygote", "morula", "blastula", "gastrula")

BLASTULA_PANELS = marked("blastula_kinds", BLASTULAS)
EGG_PLATES = marked("chick_egg", EGG_MEMBRANES)
LAYER_PLATES = marked("germ_layers", LAYER_PARTS)
PLACENTA_PLATES = marked("placenta_parts", PLACENTA_PARTS)
STAGE_PANELS = marked("embryo_stages", STAGES)
