"""What the glucose-fate, chromatid, sugar-chain, two-beaker and lipid plates show.

Drawn by ``otk.pictures.glycan_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: One glucose: (what is left, carbon dioxide, rough number of ATP).
FATES = {"air": ("water", 6, 30), "wine": ("ethanol", 2, 2), "sour": ("lactate", 0, 2), "boiled": ("glucose", 0, 0)}
#: Cells of a living thing with 2n = 4: (centromeres, chromatids).
CELLS = {"ready": (4, 8), "second": (2, 4), "parting": (8, 8), "gamete": (2, 2)}
#: Sugar chains: (unit, linkage, branches).
CHAINS = {"chitin": ("N-acetylglucosamine", "beta", 0), "cellulose": ("glucose", "beta", 0), "amylose": ("glucose", "alpha", 0), "glycogen": ("glucose", "alpha", 4)}
#: Cells in a beaker: (kind of cell, liquid).
BEAKERS = {"shrunk": ("red cell", "sucrose"), "burst": ("red cell", "water"), "pulled": ("plant", "sucrose"), "firm": ("plant", "water")}
#: Lipids: (fatty tails, what else is on them).
LIPIDS = {"fat": (3, "nothing"), "phospho": (2, "phosphate"), "sugary": (2, "sugar"), "sterol": (0, "four rings")}

FATE_PANELS = balanced("what_glucose_becomes", tuple(FATES))
CHROMATID_PANELS = balanced("count_the_chromatids", tuple(CELLS))
CHAIN_PANELS = balanced("four_sugar_chains", tuple(CHAINS))
BEAKER_PANELS = balanced("cells_in_two_beakers", tuple(BEAKERS))
LIPID_PANELS = balanced("four_lipid_shapes", tuple(LIPIDS))
