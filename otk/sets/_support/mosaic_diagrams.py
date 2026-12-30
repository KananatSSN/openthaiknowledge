"""What the cross-count, cell-parting, pea-cross, coin and two-trait plates show.

Drawn by ``otk.pictures.mosaic_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: Offspring of 400: (purple, pink, white).
COUNTS = {"hidden": (300, 0, 100), "test": (200, 0, 200), "blend": (100, 200, 100), "pure": (400, 0, 0)}
#: Dividing cells: (division, what goes to each pole).
PARTINGS = {"homologs": ("meiosis I", "one whole chromosome of each pair"), "sisters": ("meiosis II", "one half of each chromosome of one set"), "body": ("mitosis", "one half of each chromosome of both sets"), "pairing": ("meiosis I", "nothing yet, pairs line up in the middle")}
#: Pea crosses: (genotype of one parent, genotype of the other, same plant).
CROSSES = {"first": ("PP", "pp", False), "second": ("Pp", "Pp", True), "test": ("Pp", "pp", False), "pure": ("pp", "pp", True)}
#: Coins: (sides of the two small coins, sides of the two big ones).
COINS = {"both": ("HT", "HT"), "small": ("HT", "TT"), "big": ("HH", "HT"), "heads": ("HH", "HH")}
#: Peas of 1600: (yellow round, yellow wrinkled, green round, green wrinkled).
TRAITS = {"free": (900, 300, 300, 100), "equal": (400, 400, 400, 400), "tied": (1200, 0, 0, 400), "half": (600, 200, 600, 200)}

COUNT_PANELS = balanced("four_cross_counts", tuple(COUNTS))
PARTING_PANELS = balanced("four_partings", tuple(PARTINGS))
CROSS_PANELS = balanced("four_pea_crosses", tuple(CROSSES))
COIN_PANELS = balanced("coins_in_pairs", tuple(COINS))
TRAIT_PANELS = balanced("two_trait_counts", tuple(TRAITS))
