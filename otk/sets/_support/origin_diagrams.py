"""What the flower, grain, fruit, life-cycle and brain plates show.

Drawn by ``otk.pictures.origin_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Halved flowers: (ovary above or below the petals, separate pistils, has stamens).
FLOWERS = {"champak": ("above", 9, True), "lotus": ("above", 7, True), "crinum": ("below", 1, True), "jatropha_male": ("none", 0, True)}
GRAIN = ("aleurone", "endosperm", "embryo", "scutellum")
#: Halved fruits: where the part people eat came from.
FRUITS = {"mango": "ovary wall", "longan": "ovule stalk", "strawberry": "receptacle", "coconut": "endosperm"}
#: Plants: (the haploid stage is the larger, it lives on its own, seeds, double fertilisation).
GENERATIONS = {"moss": (True, True, False, False), "fern": (False, True, False, False), "pine": (False, False, True, False), "flowering": (False, False, True, True)}
BRAIN = ("midbrain", "thalamus", "cerebellum", "hypothalamus")

FLOWER_PANELS = balanced("flower_halves", tuple(FLOWERS))
GRAIN_PLATES = balanced("grain_signals", GRAIN)
FRUIT_PANELS = balanced("edible_origins", tuple(FRUITS))
GENERATION_PANELS = balanced("generation_pairs", tuple(GENERATIONS))
BRAIN_PLATES = balanced("brain_hubs", BRAIN)
