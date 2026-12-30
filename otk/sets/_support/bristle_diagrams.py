"""What the sperm-section, broken-chain, large-molecule, cell-kind and endosperm plates show.

Drawn by ``otk.pictures.bristle_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

SECTIONS = {"head": "nucleus and acrosome", "midpiece": "9+2 tubules inside mitochondria", "principal": "9+2 tubules inside a fibrous sheath", "centriole": "9 triplets with none in the centre"}
CHAINS = {"carrier": "coenzyme Q stopped", "cytochrome": "cytochrome c stopped", "synthase": "ATP synthase stopped", "leak": "holes in the membrane"}
GIANTS = {"glycogen": "glucose in branched chains", "cellulose": "glucose in straight chains side by side", "dna": "two strands of nucleotides", "brush": "protein cores with sugar chains"}
#: Kinds: (is a cell, has a nucleus, has a wall).
KINDS = {"virus": (False, False, False), "bacterium": (True, False, True), "onion": (True, True, True), "cheek": (True, True, False)}
#: Alleles in the endosperm: two from the mother, one from the father.
ENDOSPERMS = {"three_big": "AAA", "two_big": "AAa", "one_big": "Aaa", "none_big": "aaa"}

SECTION_PANELS = balanced("sperm_cross_cuts", tuple(SECTIONS))
CHAIN_PANELS = balanced("chain_stoppers", tuple(CHAINS))
GIANT_PANELS = balanced("chains_and_brushes", tuple(GIANTS))
KIND_PANELS = balanced("cell_or_not", tuple(KINDS))
ENDOSPERM_PANELS = balanced("endosperm_alleles", tuple(ENDOSPERMS))
