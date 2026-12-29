"""What the RT-PCR, flower-division, flower-generation, sunflower and seed-store plates show.

Drawn by ``otk.pictures.bloom_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

RT_STEPS = ("extract", "copy_back", "amplify", "run_gel")
DIVISIONS = ("four_spores", "pollen_mitosis", "sperm_mitosis", "sac_mitoses")
FLOWER_PARTS = ("anther", "pollen_tube", "ovary_wall", "embryo_sac")
SUNFLOWER_PARTS = ("ray", "disc", "bract", "receptacle")
SEEDS = ("bean", "castor", "maize", "sunflower")

RT_PANELS = balanced("rt_pcr_steps", RT_STEPS)
DIVISION_PLATES = balanced("flower_divisions", DIVISIONS)
FLOWER_PLATES = balanced("flower_generations", FLOWER_PARTS)
SUNFLOWER_PLATES = balanced("sunflower_head", SUNFLOWER_PARTS)
SEED_STORE_PANELS = balanced("seed_stores", SEEDS)
