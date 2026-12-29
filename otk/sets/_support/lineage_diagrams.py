"""What the cycad-seed, seed-cover, vertebrate, birth and body-cavity plates show.

Drawn by ``otk.pictures.lineage_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

CYCAD_PARTS = ("embryo", "gametophyte", "seed_coat", "scale")
SEED_PLANTS = ("pod", "ginkgo", "pine", "fern")
#: Animal: heart chambers.
FOUR_VERTEBRATES = {"lamprey": 2, "shark": 2, "bony_fish": 2, "frog": 3}
BIRTHS = ("whale", "guppy", "turtle", "frog")
BODY_PLANS = ("no_cavity", "false_cavity", "true_cavity", "two_layers")

CYCAD_PLATES = balanced("cycad_seed", CYCAD_PARTS)
SEED_PANELS = balanced("seed_covers", SEED_PLANTS)
VERTEBRATE_PANELS = balanced("four_vertebrates", tuple(FOUR_VERTEBRATES))
BIRTH_PANELS = balanced("birth_ways", BIRTHS)
BODY_PANELS = balanced("body_cavities", BODY_PLANS)
