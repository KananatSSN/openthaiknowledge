"""What the four-pedigree, ear-length, patchy-skin and three-linked-gene plates show.

Drawn by ``otk.pictures.patchwork_pictures``. A question reads its answer from the same spec the
picture is drawn from.
"""

from __future__ import annotations

from .molecule_diagrams import balanced

#: The people who have the disease; the first woman is known to lack the allele.
FAMILIES = {"limited": (2, 5, 9, 11), "y": (2, 5, 11), "x": (2, 9), "both": (2, 4, 5, 8, 10)}
#: Dominant alleles held at each of five genes.
RABBITS = {"none": (0, 0, 0, 0, 0), "half": (1, 1, 1, 1, 1), "three": (2, 2, 2, 0, 0), "all": (2, 2, 2, 2, 2)}
#: Children of a woman with the skin disease and a healthy man: (sex chromosomes, disease alleles).
CHILDREN = {"girl": ("XX", 0), "marked": ("XX", 1), "boy": ("XY", 0), "lost": ("XY", 1)}
#: Gametes from a plant with ABC on one chromosome and abc on the other.
GAMETES = {"whole": "ABC", "near": "Abc", "far": "ABc", "twice": "AbC"}

FAMILY_PANELS = balanced("who_has_it_in_four_families", tuple(FAMILIES))
EAR_PANELS = balanced("five_genes_for_ears", tuple(RABBITS))
SKIN_PANELS = balanced("patchy_skin_children", tuple(CHILDREN))
SPOT_PANELS = balanced("spots_from_three_genes", tuple(GAMETES))
